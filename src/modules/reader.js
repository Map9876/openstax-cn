// 阅读层：简洁两段式面包屑（首页 / 当前学科）、正文区块、工具条与上下页导航
import { renderBlocks } from '../js/render.js';
import { bookTitle, uiText, cleanText, pageTitle, chapterTitle, navZh } from './data.js';
import { iconSearch, iconNote, iconBookmark } from './icons.js';
import { isFavorite } from './userdata.js';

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
  const chNo = page.chapter || (page.chapter_title || '').match(/^(\d+)/)?.[1] || '';
  const chTitle = chapterTitle({ number: chNo, title: page.chapter_title }, lang, nav, book);
  const fav = isFavorite(book, slug);
  // 不采用多级文件夹式面包屑：首页 → 学科，章节名作为页面副标题
  const chNum = chNo ? `${escapeHtml(chNo)} · ` : '';
  const crumb = `<a href="#">${zh ? '首页' : 'Home'}</a><span class="cn-crumb-sep">›</span><a href="#${book}">${escapeHtml(bTitle)}</a>${chTitle ? `<span class="cn-crumb-sep">›</span><span class="cn-crumb-chapter">${chNum}${escapeHtml(chTitle)}</span>` : ''}`;
  const html = renderBlocks(page, lang);
  // routes.json 的 pages 是 slug 字符串数组；toc.json 的 pages 是对象数组
  const pages = (toc?.pages || []).map((p) => typeof p === 'string' ? { slug: p } : p);
  const slugs = pages.map((p) => p.slug);
  const idx = slugs.indexOf(slug);
  const prev = idx > 0 ? pages[idx - 1] : null;
  const next = idx >= 0 && idx < pages.length - 1 ? pages[idx + 1] : null;
  const prevText = uiText(ui, lang, 'previous', '上一页');
  const nextText = uiText(ui, lang, 'next', '下一页');
  const label = (p) => pageTitle({ title: { en: p.title, zh: navZh(nav, book, 'pages', p.slug) } }, lang, nav, book, p.slug);
  return `<div class="cn-content-wrap">
    <div class="cn-breadcrumb-line">${crumb}</div>
    <div class="cn-page-head">
      <div class="cn-page-titles"><h2>${escapeHtml(title)}</h2></div>
      <div class="cn-page-tools">
        <button type="button" class="cn-tool-btn" data-note-open="${escapeAttr(book)}/${escapeAttr(slug)}" title="${zh ? '笔记' : 'Notes'}" aria-label="${zh ? '笔记' : 'Notes'}">${iconNote()}<span>${zh ? '笔记' : 'Note'}</span></button>
        <button type="button" class="cn-tool-btn${fav ? ' active' : ''}" data-fav-toggle="${escapeAttr(book)}/${escapeAttr(slug)}" title="${zh ? '收藏此页' : 'Bookmark'}" data-tip-allow aria-label="${zh ? '收藏此页' : 'Bookmark'}">${iconBookmark(fav)}<span>${fav ? (zh ? '已收藏' : 'Saved') : (zh ? '收藏' : 'Save')}</span></button>
      </div>
    </div>
    <div class="cn-page-links"><a href="${page.source_url}" target="_blank" rel="noopener">${uiText(ui, lang, 'source', '查看原版')} ↗</a><button type="button" class="cn-search-book-btn" data-search-book="${escapeAttr(book)}" title="${zh ? '在此科目搜索' : 'Search in this book'}" aria-label="${zh ? '在此科目搜索' : 'Search in this book'}">${iconSearch()}<span>${zh ? '在此科目搜索' : 'Search in this book'}</span></button></div>
    <article class="cn-content" aria-label="${escapeAttr(title)}">${html}</article>
    <nav class="cn-pager">
      ${prev ? `<a href="#${book}/${prev.slug}">← ${prevText}: ${escapeHtml(label(prev))}</a>` : '<span></span>'}
      ${next ? `<a href="#${book}/${next.slug}">${nextText}: ${escapeHtml(label(next))} →</a>` : '<span></span>'}
    </nav></div>`;
}
