// 把段落级 JSON 渲染为 DOM；每个段落带稳定的 data-block-id，供中英切换锚定
const OPENSTAX_CDN = 'https://openstax.org';

export function renderBlocks(page, lang, { imageBase = OPENSTAX_CDN } = {}) {
  const blocks = page.blocks || [];
  return blocks.map((b) => {
    const html = (lang === 'zh' && b.zh) ? b.zh : b.en;
    const isZh = lang === 'zh' && !!b.zh;
    return `<div class="cn-block${isZh ? '' : ' cn-untranslated'}" data-block-id="${b.id}">${localizeImages(html, imageBase)}</div>`;
  }).join('');
}

// OpenStax REX 图片地址都是站内相对路径（/apps/... 或 ../resources/...），
// 直接放到 GitHub Pages 会 404；统一指向 openstax.org 的 CDN，并保留原站 webp 优化。
export function localizeImages(html, base = OPENSTAX_CDN) {
  return String(html || '').replace(/<img\s+([^>]*?)src="([^"]+)"([^>]*)>/gi, (m, before, src, after) => {
    if (/^(?:https?:)?\/\//i.test(src) || /^data:/i.test(src)) return m;
    if (src.startsWith('/apps/image-cdn/')) return `<img ${before}src="${base}${src}"${after}>`;
    if (src.startsWith('../resources/')) {
      const hash = src.slice('../resources/'.length).replace(/\.[a-z0-9]+$/i, '');
      return `<img ${before}src="${base}/apps/image-cdn/v1/f=webp/apps/archive/20260604.144757/resources/${hash}"${after}>`;
    }
    return `<img ${before}src="${base}${src.startsWith('/') ? '' : '/'}${src}"${after}>`;
  });
}
