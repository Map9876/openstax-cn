// 阅读层：折叠面包屑、正文区块渲染、上下页导航（全部跟随中英文）
import { renderBlocks } from '../js/render.js';
import { bookTitle, uiText, cleanText, pageTitle, chapterTitle, unitTitle, navZh } from './data.js';
import { iconSearch } from './icons.js';

function escapeHtml(s) {
  return String(s || '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
}
function escapeAttr(s) {
  return escapeHtml(s).replace(/"/g, '&quot;');
}

export function renderPage({ page, toc, slug, registry, book, ui, lang, nav }) {
  const b = registry.books.find((x) => x.slug === book);
  const zh = lang === 'zh';
  const title = pageTitle(page, lang, nav, book, slug);
  const bTitle = bookTitle(b, lang);
  const chTitle = chapterTitle({ number: page.chapter, title: page.chapter_title }, lang, nav, book);
  const uTitle = page.unit ? unitTitle(page.unit, lang, nav, book) : '';
  const bookLabel = `<a href="#">${escapeHtml(bTitle)}</a>`;
  const chapterLabel = page.chapter
    ? `<a href="#${book}/${toc?.chapters?.find((c) => c.number === page.chapter)?.slug || ''}">${escapeHtml(chTitle)}</a>`
    : '';
  const unitLabel = uTitle ? `<span class="cn-crumb-unit">${escapeHtml(uTitle)}</span>` : '';
  const crumb = [bookLabel, unitLabel, chapterLabel].filter(Boolean).join('<span class="cn-crumb-sep">›</span>');
  const html = renderBlocks(page, lang);
  const pages = toc?.pages || [];
  const idx = pages.findIndex((x) => x.slug === slug);
  const prev = idx > 0 ? pages[idx - 1] : null;
  const next = idx >= 0 && idx < pages.length - 1 ? pages[idx + 1] : null;
  const prevText = uiText(ui, lang, 'previous', '上一页');
  const nextText = uiText(ui, lang, 'next', '下一页');
  const label = (p) => pageTitle({ title: { en: p.title, zh: navZh(nav, book, 'pages', p.slug) } }, lang, nav, book, p.slug);
  return `<div class="cn-content-wrap">
    <details class="cn-breadcrumb-fold" aria-label="${zh ? '路径导航' : 'Breadcrumb'}">
      <summary>${crumb}<span class="cn-crumb-sep">›</span><strong>${escapeHtml(title)}</strong></summary>
      <div class="cn-crumb-menu">
        <a href="#">${escapeHtml(bTitle)}</a>
        ${uTitle ? `<a href="#${book}">${escapeHtml(uTitle)}</a>` : ''}
        ${chTitle ? `<a href="#${book}/${toc?.chapters?.find((c) => c.number === page.chapter)?.slug || ''}">${escapeHtml(chTitle)}</a>` : ''}
        <a href="#${book}/${slug}">${escapeHtml(title)}</a>
      </div>
    </details>
    <div class="cn-breadcrumb-line"><a href="${page.source_url}" target="_blank" rel="noopener">${uiText(ui, lang, 'source', '查看原版')}</a><button type="button" class="cn-search-book-btn" data-search-book="${escapeAttr(book)}" aria-label="${zh ? '在此科目搜索' : 'Search in this book'}">${iconSearch()}<span>${zh ? '在此科目搜索' : 'Search in this book'}</span></button></div>
    <article class="cn-content" aria-label="${escapeAttr(title)}">${html}</article>
    <nav class="cn-pager">
      ${prev ? `<a href="#${book}/${prev.slug}">← ${prevText}: ${escapeHtml(label(prev))}</a>` : '<span></span>'}
      ${next ? `<a href="#${book}/${next.slug}">${nextText}: ${escapeHtml(label(next))} →</a>` : '<span></span>'}
    </nav></div>`;
}
