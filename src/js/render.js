// 把段落级 JSON 渲染为 DOM；每个段落带稳定的 data-block-id，供中英切换锚定
const OPENSTAX_CDN = 'https://openstax.org';
const IMAGE_ARCHIVE = '20260604.144757';

export function renderBlocks(page, lang, { imageBase = OPENSTAX_CDN } = {}) {
  const blocks = page.blocks || [];
  return blocks.map((b, i) => {
    let html = (lang === 'zh' && b.zh) ? b.zh : b.en;
    const isZh = lang === 'zh' && !!b.zh;
    // 中文译文的图片 hash 多为占位值会 404；同段英文块带真实 OpenStax 图片地址，按顺序对齐修复
    if (isZh) {
      const en = b.en || blocks[i - 1]?.en;
      const enImgs = en ? [...en.matchAll(/<img\b[^>]*>/gi)].map((m) => m[0]) : [];
      const enSrcs = enImgs.map((tag) => (tag.match(/\ssrc="([^"]+)"/i) || [])[1]).filter(Boolean);
      if (enSrcs.length) {
        let k = 0;
        html = html.replace(/(<img\b[^>]*?\ssrc=")([^"]+)("[^>]*>)/gi, (m, a, src, c) =>
          enSrcs[k++] ? `${a}${enSrcs[k - 1]}${c}` : m);
        if (k === 0 && !/<img\b/i.test(html)) {
          if (/<span data-type="media"[^>]*><\/span>/i.test(html)) {
            html = html.replace(/<span data-type="media"[^>]*><\/span>/i, `<span data-type="media">${enImgs.join('')}</span>`);
          } else if (/<\/figure>/i.test(html)) {
            html = html.replace(/<\/figure>/i, `${enImgs.join('')}</figure>`);
          } else if (/<\/span>/i.test(html)) {
            html = html.replace(/<\/span>/i, `${enImgs.join('')}</span>`);
          } else {
            html += enImgs.join('');
          }
        }
      }
    }
    return `<div class="cn-block${isZh ? '' : ' cn-untranslated'}" data-block-id="${b.id}">${localizeImages(html, imageBase)}</div>`;
  }).join('');
}

// OpenStax REX 图片地址都是站内相对路径（/apps/... 或 ../resources/...），
// 直接放到 GitHub Pages 会 404；统一指向 openstax.org 当前归档 CDN。
export function localizeImages(html, base = OPENSTAX_CDN) {
  return String(html || '').replace(/(<img\b[^>]*?\ssrc=")([^"]+)(")/gi, (m, a, src, c) => {
    const fixed = normalizeImageSrc(src, base);
    return fixed === src ? m : `${a}${fixed}${c}`;
  });
}

export function normalizeImageSrc(src, base = OPENSTAX_CDN) {
  const s = String(src || '').trim();
  if (!s) return s;
  // 已带图片 CDN 的绝对地址（含旧归档版本）统一到当前归档
  const cdn = s.match(/\/apps\/image-cdn\/[^"']*?\/apps\/archive\/([^/]+)\/resources\/([a-f0-9]+)/i);
  if (cdn) return `${base}/apps/image-cdn/v1/f=webp/apps/archive/${IMAGE_ARCHIVE}/resources/${cdn[2]}`;
  // ../resources/<hash> 或 /apps/archive/<ver>/resources/<hash>
  const res = s.match(/(?:\.\.\/resources\/|apps\/archive\/[^/]+\/resources\/)([a-f0-9]+)/i);
  if (res) return `${base}/apps/image-cdn/v1/f=webp/apps/archive/${IMAGE_ARCHIVE}/resources/${res[1]}`;
  if (/^(?:https?:)?\/\//i.test(s)) return s;
  if (s.startsWith('/')) return `${base}${s}`;
  return `${base}/${s}`;
}
