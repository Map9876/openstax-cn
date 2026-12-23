// 把段落级 JSON 渲染为 DOM；每个段落带稳定的 data-block-id，供中英切换锚定
export function renderBlocks(page, lang, { imageBase = 'https://openstax.org' } = {}) {
  const blocks = page.blocks || [];
  return blocks.map((b) => {
    const html = (lang === 'zh' && b.zh) ? b.zh : b.en;
    const isZh = lang === 'zh' && !!b.zh;
    return `<div class="cn-block${isZh ? '' : ' cn-untranslated'}" data-block-id="${b.id}">${localizeImages(html, imageBase)}</div>`;
  }).join('');
}

function localizeImages(html, base) {
  return html.replace(/<img\s+src="([^"]+)"/g, (m, src) => {
    if (/^https?:\/\//.test(src)) return m;
    return `<img src="${base}${src}"`;
  });
}
