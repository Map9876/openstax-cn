// 生成每科倒排索引：把数百个页面 JSON 合并成一份紧凑索引，
// 搜索时只需 1 次网络请求 + 本地 O(postings) 检索，不再逐页 fetch。
import fs from 'node:fs';
import path from 'node:path';

const OUT = 'data/search';
const STOP = new Set(['的', '了', '和', '与', '在', '是', '为', '及', '或', '对', '等', '一个', '可以', '通过']);

function cleanText(html) {
  return String(html || '').replace(/<[^>]+>/g, ' ').replace(/&amp;/g, '&').replace(/&nbsp;/g, ' ').replace(/\s+/g, ' ').trim();
}

// 中文按二元语法切分；英文/数字按前缀切分（支持前缀输入）
function tokens(text) {
  const lower = text.toLowerCase();
  const set = new Set();
  for (const run of lower.match(/[\u3400-\u9fff]+/g) || []) {
    for (let i = 0; i < run.length - 1; i++) set.add(run.slice(i, i + 2));
  }
  for (const w of lower.match(/[a-z0-9]+/g) || []) {
    if (w.length < 2) continue;
    set.add(w);
    for (let i = 2; i <= Math.min(w.length, 12); i++) set.add(w.slice(0, i));
  }
  for (const t of STOP) set.delete(t);
  return set;
}

function collect(postings, term, pi, ci) {
  let pm = postings.get(term);
  if (!pm) { pm = new Map(); postings.set(term, pm); }
  let bs = pm.get(pi);
  if (!bs) { bs = new Set(); pm.set(pi, bs); }
  bs.add(ci);
}

function buildBook(book, nav, outDir) {
  const tocPath = `data/books/${book}/toc.json`;
  if (!fs.existsSync(tocPath)) return null;
  const toc = JSON.parse(fs.readFileSync(tocPath, 'utf8'));
  const pages = toc.pages || [];
  if (!pages.length) return null;
  const navBook = nav?.books?.[book] || {};
  const pageIds = [];
  const pageMeta = [];
  const postings = new Map();
  const blocks = [];
  let indexed = 0;

  for (const p of pages) {
    const trPath = `data/translations/${book}/${p.slug}.json`;
    const pgPath = `data/books/${book}/pages/${p.slug}.json`;
    const tr = fs.existsSync(trPath) ? JSON.parse(fs.readFileSync(trPath, 'utf8')) : null;
    const pg = fs.existsSync(pgPath) ? JSON.parse(fs.readFileSync(pgPath, 'utf8')) : null;
    if (!tr && !pg) continue;
    const pi = pageIds.length;
    pageIds.push(p.slug);
    const titleZh = navBook.pages?.[p.slug] || tr?.title_zh || p.title_zh || p.title || p.slug;
    const titleEn = p.title || pg?.title?.en || p.slug;
    const chapterZh = p.chapter ? (navBook.chapters?.[p.chapter] || p.chapter_title || '') : '';
    pageMeta.push([titleZh, titleEn, p.chapter || '', chapterZh]);
    for (const term of tokens(titleZh + ' ' + titleEn)) collect(postings, term, pi, 0);

    const zhBlocks = tr?.blocks || {};
    const zhMap = Array.isArray(zhBlocks)
      ? Object.fromEntries(zhBlocks.map((b) => [b.id, typeof b === 'string' ? b : b.zh]))
      : zhBlocks;
    const enBlocks = pg?.blocks || Object.keys(zhMap).map((id) => ({ id }));
    for (const b of enBlocks) {
      const zh = typeof zhMap[b.id] === 'string' ? zhMap[b.id] : (typeof zhMap[b.id]?.zh === 'string' ? zhMap[b.id].zh : (typeof b.zh === 'string' ? b.zh : ''));
      const en = b.en || '';
      const zhText = cleanText(zh);
      const enText = cleanText(en);
      if (!zhText && !enText) continue;
      blocks.push([b.id, zhText, enText]);
      const ci = blocks.length; // 全局 1-based 块位，0 保留给页面标题
      for (const term of tokens(zhText + ' ' + enText)) collect(postings, term, pi, ci);
    }
    indexed++;
  }
  if (!indexed) return null;

  // 块位采用 36 进制压缩：单块 "pi:ci"，多块 "pi[ci,ci...]"，多页用 ";" 分隔
  const B36 = (n) => n.toString(36);
  function encode(pm) {
    const parts = [];
    for (const [pi, bs] of pm) {
      const arr = [...bs].sort((a, b) => a - b).map(B36);
      parts.push(arr.length === 1 ? `${B36(pi)}:${arr[0]}` : `${B36(pi)}[${arr.join(',')}]`);
    }
    return parts.join(';');
  }
  const inline = {};
  const common = {};
  for (const [term, pm] of postings) {
    const out = pm.size <= 3 ? inline : common;
    out[term] = encode(pm);
  }
  const idx = { book, count: indexed, pageIds, pageMeta, blocks, inline, common };
  const file = path.join(outDir, `${book}.json`);
  fs.writeFileSync(file, JSON.stringify(idx));
  return { book, indexed, pages: pageIds.length, blocks: blocks.length,
    inline: Object.keys(inline).length, common: Object.keys(common).length,
    bytes: fs.statSync(file).size };
}

const nav = JSON.parse(fs.readFileSync('data/i18n/nav.zh.json', 'utf8'));
const reg = JSON.parse(fs.readFileSync('data/registry/books.json', 'utf8'));
fs.mkdirSync(OUT, { recursive: true });
const stats = [];
for (const b of reg.books) {
  if (!b.translated_pages) continue;
  const r = buildBook(b.slug, nav, OUT);
  if (r) stats.push(r);
}
fs.writeFileSync(path.join(OUT, 'manifest.json'), JSON.stringify({
  generated: new Date().toISOString(),
  index_version: 1,
  books: stats.map(({ book, indexed, bytes }) => ({ book, pages: indexed, bytes }))
}, null, 2));
let total = 0;
for (const s of stats) {
  total += s.bytes;
  console.log(`${s.book}: ${s.indexed} pages, ${s.blocks} blocks, inline=${s.inline}, common=${s.common}, ${(s.bytes / 1e6).toFixed(2)} MB`);
}
console.log(`total ${stats.length} books, ${(total / 1e6).toFixed(2)} MB`);
