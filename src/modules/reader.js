// 阅读层：正文区块渲染、面包屑与上下页导航
import { renderBlocks } from '../js/render.js';
import { bookTitle, uiText } from './data.js';

export function renderPage({ page, toc, slug, registry, book, ui, lang }) {
  const b = registry.books.find((x) => x.slug === book);
  const title = lang === 'zh' && page.title?.zh ? page.title.zh : page.title.en;
  const crumb = `${bookTitle(b, lang)} › ${page.chapter_title || ''}`;
  const html = renderBlocks(page, lang);
  const pages = toc?.pages || [];
  const idx = pages.findIndex((x) => x.slug === slug);
  const prev = idx > 0 ? pages[idx - 1] : null;
  const next = idx >= 0 && idx < pages.length - 1 ? pages[idx + 1] : null;
  const prevText = uiText(ui, lang, 'previous', '上一页');
  const nextText = uiText(ui, lang, 'next', '下一页');
  const label = (p) => lang === 'zh' ? (p.title_zh || p.title) : p.title;
  return `<div class="cn-content-wrap">
    <div class="cn-breadcrumb">${crumb} · <a href="${page.source_url}" target="_blank" rel="noopener">${uiText(ui, lang, 'source', '查看原版')}</a></div>
    <article class="cn-content" aria-label="${title}">${html}</article>
    <nav class="cn-pager">
      ${prev ? `<a href="#${book}/${prev.slug}">← ${prevText}: ${label(prev)}</a>` : '<span></span>'}
      ${next ? `<a href="#${book}/${next.slug}">${nextText}: ${label(next)} →</a>` : '<span></span>'}
    </nav></div>`;
}
