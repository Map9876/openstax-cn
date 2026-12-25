// 全文搜索：一次加载预建倒排索引，本地 O(postings) 检索，多页命中片段与块锚点
import { bookTitle } from './data.js';

const escapeHtml = (s) => String(s || '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const escapeRegExp = (s) => String(s).replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
const cache = new Map();
const inflight = new Map();

function loadIndex(book) {
  if (cache.has(book)) return cache.get(book);
  if (!inflight.has(book)) {
    inflight.set(book, fetch(`data/search/${encodeURIComponent(book)}.json`)
      .then((r) => { if (!r.ok) throw new Error(`index ${r.status}`); return r.json(); })
      .then((idx) => { cache.set(book, idx); inflight.delete(book); return idx; })
      .catch((e) => { inflight.delete(book); throw e; }));
  }
  return inflight.get(book);
}

export function preloadIndex(book, registry) {
  if (!book || !registry?.books?.some((x) => x.slug === book)) return;
  loadIndex(book).catch(() => {});
}

// 查询切词：中文按二元组（支持任意中文子串），英文按完整词/前缀
function queryTokens(query) {
  const lower = String(query || '').trim().toLowerCase();
  const set = new Set();
  for (const run of lower.match(/[\u3400-\u9fff]+/g) || []) {
    for (let i = 0; i < run.length - 1; i++) set.add(run.slice(i, i + 2));
  }
  for (const w of lower.match(/[a-z0-9]+/g) || []) {
    if (w.length >= 2) set.add(w);
  }
  return [...set];
}

function parsePostings(encoded) {
  const out = [];
  for (const part of encoded.split(';')) {
    const m = /^([0-9a-z]+)(?::([0-9a-z]+)|\[([0-9a-z,]+)\])$/.exec(part);
    if (!m) continue;
    const pi = parseInt(m[1], 36);
    const bs = m[2] !== undefined ? [parseInt(m[2], 36)]
      : m[3].split(',').map((x) => parseInt(x, 36));
    out.push([pi, bs]);
  }
  return out;
}

function snippet(text, terms, radius = 42) {
  const lower = text.toLowerCase();
  let pos = -1;
  for (const t of terms) {
    const p = lower.indexOf(t);
    if (p >= 0 && (pos < 0 || p < pos)) pos = p;
  }
  if (pos < 0) return escapeHtml(text.slice(0, radius * 2));
  const start = Math.max(0, pos - radius);
  const end = Math.min(text.length, pos + radius * 2);
  return (start > 0 ? '…' : '') + escapeHtml(text.slice(start, end)) + (end < text.length ? '…' : '');
}

function highlight(text, terms) {
  if (!terms.length) return escapeHtml(text);
  const re = new RegExp(`(${terms.map(escapeRegExp).join('|')})`, 'gi');
  return escapeHtml(text).replace(re, '<mark class="cn-hit">$1</mark>');
}

function countHits(text, terms) {
  let n = 0;
  for (const t of terms) n += (text.toLowerCase().match(new RegExp(escapeRegExp(t), 'g')) || []).length;
  return n;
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
  const tokens = queryTokens(query);
  if (!book || !terms.length || !tokens.length) return [];
  let idx;
  try { idx = await loadIndex(book); } catch { return []; }
  onProgress?.(idx.pageIds.length, idx.pageIds.length);

  // 每个查询 token 求候选块集合，再做交集/并集打分
  const perTerm = tokens.map((t) => {
    const map = new Map();
    const raw = idx.common[t] || idx.inline[t] || '';
    if (raw) {
      for (const [pi, bs] of parsePostings(raw)) {
        for (const ci of bs) map.set(pi * 100000 + ci, [pi, ci]);
      }
    }
    return map;
  });
  // 中文二元组交集避免「脂质」被错配；负词（无匹配 token）时回退到最长二元组并集
  const cjkMaps = perTerm.filter((_, i) => /[\u3400-\u9fff]/.test(tokens[i]));
  let candidates = new Map();
  if (cjkMaps.length) {
    const inter = cjkMaps.reduce((a, b) => {
      const out = new Map();
      for (const [k, v] of a) if (b.has(k)) out.set(k, v);
      return out;
    });
    candidates = inter.size ? inter : cjkMaps[cjkMaps.length - 1];
  } else {
    for (const m of perTerm) for (const [k, v] of m) candidates.set(k, v);
  }

  const pageHits = new Map(); // pi -> Map(ci -> count)
  for (const [, [pi, ci]] of candidates) {
    const [id, zhText, enText] = idx.blocks[ci - 1] || [];
    if (!id) continue;
    const zhCount = countHits(zhText, terms);
    const enCount = countHits(enText, terms);
    if (!zhCount && !enCount) continue;
    let pm = pageHits.get(pi);
    if (!pm) { pm = new Map(); pageHits.set(pi, pm); }
    pm.set(ci, Math.max(zhCount, enCount));
  }

  const hits = [];
  for (const [pi, bm] of pageHits) {
    const [titleZh, titleEn, chapter, chapterZh] = idx.pageMeta[pi] || [];
    const titleHit = terms.some((t) => titleZh.toLowerCase().includes(t) || titleEn.toLowerCase().includes(t));
    const blockHits = [...bm.entries()].sort((a, b) => b[1] - a[1]).slice(0, 12).map(([ci, count]) => {
      const [id, zhText, enText] = idx.blocks[ci - 1];
      const source = countHits(zhText, terms) ? zhText : enText;
      return { id, text: snippet(source, terms), count };
    });
    if (!titleHit && !blockHits.length) continue;
    hits.push({
      slug: idx.pageIds[pi], titleZh, titleEn, chapter, chapterZh,
      blockHits, count: blockHits.reduce((n, b) => n + b.count, 0) + (titleHit ? 1 : 0)
    });
    if (hits.length >= limit) break;
  }
  hits.sort((a, b) => b.count - a.count);
  onProgress?.(idx.pageIds.length, idx.pageIds.length);
  return hits;
}

export function renderSearchResults({ book, query, hits, lang, registry }) {
  const zh = lang === 'zh';
  const terms = [...new Set(String(query || '').trim().toLowerCase().split(/\s+/).filter(Boolean))];
  const b = registry?.books?.find((x) => x.slug === book);
  const title = bookTitle(b, lang) || book;
  if (!hits.length) {
    return `<div class="cn-search-wrap"><div class="cn-search-head"><h2>${zh ? '搜索结果' : 'Search Results'}</h2><button type="button" class="cn-search-close" data-search-close>${zh ? '关闭' : 'Close'}</button></div>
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
  return `<div class="cn-search-wrap"><div class="cn-search-head"><h2>${zh ? '搜索结果' : 'Search Results'}</h2><button type="button" class="cn-search-close" data-search-close>${zh ? '关闭' : 'Close'}</button></div>
    <p class="cn-meta">${escapeHtml(title)} · “${escapeHtml(query)}” · ${hits.length} ${zh ? '页 / ' : 'pages / '}${total} ${zh ? '处匹配（蓝色高亮）' : 'matches (highlighted)'}</p>
    ${list}</div>`;
}
