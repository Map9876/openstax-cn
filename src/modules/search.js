// 全文搜索：按科目检索已译正文（含目录标题），返回多页命中片段、位置与块锚点
import { cleanText, navZh, bookTitle } from './data.js';

const escapeHtml = (s) => String(s || '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

function escapeRegExp(s) {
  return String(s).replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
}

function snippet(text, terms, radius = 48) {
  const clean = cleanText(text);
  const lower = clean.toLowerCase();
  let pos = -1;
  for (const t of terms) {
    const p = lower.indexOf(t);
    if (p >= 0 && (pos < 0 || p < pos)) pos = p;
  }
  if (pos < 0) return escapeHtml(clean.slice(0, radius * 2));
  const start = Math.max(0, pos - radius);
  const end = Math.min(clean.length, pos + radius * 2);
  return (start > 0 ? '…' : '') + escapeHtml(clean.slice(start, end)) + (end < clean.length ? '…' : '');
}

function highlight(text, terms) {
  if (!terms.length) return escapeHtml(text);
  const re = new RegExp(`(${terms.map(escapeRegExp).join('|')})`, 'gi');
  return escapeHtml(text).replace(re, '<mark class="cn-hit">$1</mark>');
}

export function highlightBlock(el, terms) {
  if (!terms.length || !el) return;
  const re = new RegExp(`(${terms.map(escapeRegExp).join('|')})`, 'gi');
  const walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
  const nodes = [];
  while (walker.nextNode()) {
    const n = walker.currentNode;
    if (n.parentElement?.closest('script,style,mark')) continue;
    if (re.test(n.nodeValue)) nodes.push(n);
    re.lastIndex = 0;
  }
  for (const n of nodes) {
    const span = document.createElement('span');
    span.innerHTML = n.nodeValue.replace(re, '<mark class="cn-hit">$1</mark>');
    n.replaceWith(...span.childNodes);
  }
}

export async function searchBook(book, query, { onProgress, limit = 120 } = {}) {
  const terms = [...new Set(String(query || '').trim().toLowerCase().split(/\s+/).filter(Boolean))];
  if (!terms.length) return [];
  const toc = await (await fetch(`data/books/${book}/toc.json`)).json();
  const nav = await (await fetch('data/i18n/nav.zh.json')).json().catch(() => null);
  const hits = [];
  for (const p of toc.pages || []) {
    const [pageRes, trRes] = await Promise.all([
      fetch(`data/books/${book}/pages/${p.slug}.json`).catch(() => null),
      fetch(`data/translations/${book}/${p.slug}.json`).catch(() => null)
    ]);
    const page = pageRes?.ok ? await pageRes.json() : null;
    const translation = trRes?.ok ? await trRes.json() : null;
    if (!page && !translation) continue;
    const titleZh = navZh(nav, book, 'pages', p.slug) || translation?.title_zh || p.title || p.slug;
    const titleEn = p.title || page?.title?.en || p.slug;
    const titleHit = terms.some((t) => titleZh.toLowerCase().includes(t) || titleEn.toLowerCase().includes(t));
    const zhBlocks = translation?.blocks || {};
    const zhMap = Array.isArray(zhBlocks)
      ? Object.fromEntries(zhBlocks.map((b) => [b.id, typeof b === 'string' ? b : b.zh]))
      : zhBlocks;
    const blocks = page?.blocks || Object.entries(zhMap).map(([id, zh]) => ({ id, zh }));
    const blockHits = [];
    for (const b of blocks) {
      const zh = typeof zhMap[b.id] === 'string' ? zhMap[b.id] : b.zh;
      const en = b.en;
      if (!zh && !en) continue;
      const zhText = cleanText(zh);
      const enText = cleanText(en);
      if (!terms.some((t) => zhText.toLowerCase().includes(t) || enText.toLowerCase().includes(t))) continue;
      const source = terms.some((t) => zhText.toLowerCase().includes(t)) ? zhText : enText;
      blockHits.push({
        id: b.id,
        text: snippet(source, terms),
        count: terms.reduce((n, t) => n + (source.toLowerCase().match(new RegExp(escapeRegExp(t), 'g')) || []).length, 0)
      });
    }
    if (titleHit || blockHits.length) {
      hits.push({
        slug: p.slug,
        titleZh,
        titleEn,
        chapter: p.chapter || '',
        chapterZh: p.chapter ? (navZh(nav, book, 'chapters', p.chapter) || p.chapter_title || '') : '',
        blockHits: blockHits.slice(0, 8),
        count: blockHits.reduce((n, b) => n + b.count, 0) + (titleHit ? 1 : 0)
      });
      onProgress?.(hits.length, (toc.pages || []).length);
      if (hits.length >= limit) break;
    }
  }
  return hits;
}

export function renderSearchResults({ book, query, hits, lang, registry }) {
  const zh = lang === 'zh';
  const terms = [...new Set(String(query || '').trim().toLowerCase().split(/\s+/).filter(Boolean))];
  const b = registry?.books?.find((x) => x.slug === book);
  const title = bookTitle(b, lang) || book;
  if (!hits.length) {
    return `<div class="cn-search-wrap"><div class="cn-search-head"><h2>${zh ? '搜索结果' : 'Search Results'}</h2><button type="button" class="cn-search-close" data-search-close>✕ ${zh ? '关闭' : 'Close'}</button></div>
      <p class="cn-meta">${escapeHtml(title)} · “${escapeHtml(query)}” · ${zh ? '未找到匹配内容' : 'No matches'}</p></div>`;
  }
  const total = hits.reduce((n, h) => n + h.count, 0);
  const list = hits.map((h) => {
    const label = lang === 'zh' ? (h.chapterZh ? `${h.chapter} · ${h.chapterZh} › ` : '') + h.titleZh : (h.chapter ? `${h.chapter} › ` : '') + h.titleEn;
    const blocks = h.blockHits.length
      ? h.blockHits.map((bh) => `<a class="cn-search-frag" href="#${book}/${h.slug}?q=${encodeURIComponent(query)}&block=${encodeURIComponent(bh.id)}"><span class="cn-search-frag-text">${highlight(snippet(bh.text, terms, 38), terms)}</span><span class="cn-search-frag-pos">${zh ? '定位' : 'Jump'} ↓</span></a>`).join('')
      : `<a class="cn-search-frag" href="#${book}/${h.slug}?q=${encodeURIComponent(query)}">${highlight(escapeHtml(label), terms)}</a>`;
    return `<section class="cn-search-result"><h3><a href="#${book}/${h.slug}?q=${encodeURIComponent(query)}">${highlight(label, terms)}</a> <span class="cn-meta">${h.count} ${zh ? '处' : 'hits'}</span></h3>${blocks}</section>`;
  }).join('');
  return `<div class="cn-search-wrap"><div class="cn-search-head"><h2>${zh ? '搜索结果' : 'Search Results'}</h2><button type="button" class="cn-search-close" data-search-close>✕ ${zh ? '关闭' : 'Close'}</button></div>
    <p class="cn-meta">${escapeHtml(title)} · “${escapeHtml(query)}” · ${hits.length} ${zh ? '页 / ' : 'pages / '}${total} ${zh ? '处匹配（蓝色高亮）' : 'matches (highlighted)'}</p>
    ${list}</div>`;
}
