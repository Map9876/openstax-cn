// 整站发现：从 OpenStax CMS 书目 + 每本 REX 页面树生成全站目录与批次队列
// 用法: node scripts/discover-site.mjs [--all] [--limit-books=N] [--batch-size=N]
import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';

const args = process.argv.slice(2);
const all = args.includes('--all');
const dryRun = args.includes('--dry-run');
const limitBooks = Number(args.find((a) => a.startsWith('--limit-books='))?.split('=')[1] || 0);
const batchSize = Number(args.find((a) => a.startsWith('--batch-size='))?.split('=')[1] || 12);
const cms = 'https://openstax.org/apps/cms/api/v2/pages';
const fetchJson = (url) => JSON.parse(execFileSync('curl', ['-sL', '--max-time', '30', url], { encoding: 'utf8' }));

function readPreloaded(html) {
  const m = html.match(/window\.__PRELOADED_STATE__\s*=\s*/);
  if (!m) return null;
  const start = m.index + m[0].length;
  let depth = 0, inStr = false, esc = false, end = start;
  for (let i = start; i < html.length; i++) {
    const c = html[i];
    if (inStr) {
      if (esc) esc = false; else if (c === '\\') esc = true; else if (c === '"') inStr = false;
    } else {
      if (c === '"') inStr = true;
      else if (c === '{') depth++;
      else if (c === '}') { depth--; if (!depth) { end = i + 1; break; } }
    }
  }
  return JSON.parse(html.slice(start, end));
}
const clean = (s) => String(s || '').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
const get = (obj, p, d = '') => p.split('.').reduce((x, k) => x?.[k], obj) ?? d;

// 1. 全站书目：CMS 130 本，分页拉全
let items = [];
for (let offset = 0; offset < 300; offset += 20) {
  const res = fetchJson(`${cms}?type=books.Book&limit=20&offset=${offset}`);
  const chunk = res.items || [];
  items = items.concat(chunk);
  if (items.length >= (res.meta?.total_count || 0) || chunk.length < 20) break;
}
// 物化生优先，其余按学科/字母序；retired 排除
const priorityOrder = prioritySet();
items = items.filter((x) => x.meta?.slug && x.book_state !== 'retired')
  .sort((a, b) => {
    const pa = priorityOrder.has(a.meta.slug) ? 0 : 1;
    const pb = priorityOrder.has(b.meta.slug) ? 0 : 1;
    if (pa !== pb) return pa - pb;
    if (pa === 0) return [...priorityOrder].indexOf(a.meta.slug) - [...priorityOrder].indexOf(b.meta.slug);
    return a.meta.slug.localeCompare(b.meta.slug);
  });
const existing = JSON.parse(fs.readFileSync('data/registry/books.json', 'utf8')).books || [];
const bySlug = new Map(existing.map((b) => [b.slug, b]));

// 2. 每本书的 REX 树：slug、标题、章、单元、页数，站点自己的目录主页
let books = [];
let targets = items;
if (!all) targets = targets.slice(0, 8);
if (limitBooks) targets = targets.slice(0, limitBooks);

for (const it of targets) {
  const slug = it.meta.slug;
  const detail = fetchJson(it.meta.detail_url);
  const rex = detail.webview_rex_link;
  if (!rex) continue;
  const html = execFileSync('curl', ['-sL', '--max-time', '30', rex], { encoding: 'utf8', maxBuffer: 32 * 1024 * 1024 });
  const state = readPreloaded(html);
  const tree = state?.content?.book?.tree;
  if (!tree) continue;
  const pages = [];
  let unit = '', chapter = '', chapterTitle = '';
  const walk = (node) => {
    const kind = node.toc_type || '';
    if (kind === 'unit') unit = clean(node.title);
    if (kind === 'chapter') { chapter = String(node.toc_number || ''); chapterTitle = clean(node.title); }
    if (node.slug && node.slug !== tree.slug && kind !== 'unit' && kind !== 'chapter') {
      pages.push({ slug: node.slug, title: clean(node.title), chapter, chapter_title: chapterTitle, unit: unit || null, toc_type: kind });
    }
    for (const c of node.contents || []) walk(c);
  };
  walk(tree);
  const reg = bySlug.get(slug) || {};
  const subject = (detail.book_subjects || [])[0]?.subject_name || 'Other';
  books.push({
    slug, title: detail.title, title_zh: reg.title_zh || '', subject,
    level: reg.level || (/^k12/i.test(subject) ? '高中' : '大学'),
    priority: reg.priority || (prioritySet().has(slug) ? 'P0' : 'P1'),
    book_state: detail.book_state, source: rex, page_count: pages.length,
    translated_pages: reg.translated_pages || 0, pages
  });
  process.stdout.write(`discovered ${slug}: ${pages.length} pages\n`);
}

function prioritySet() { return new Set(['physics', 'chemistry-2e', 'biology-2e', 'concepts-biology']); }

// 3. 全站目录主页与批次队列（保留主翻译链的已完成批次，补齐全站待办）
const catalog = {
  version: 1,
  generated_at: new Date().toISOString(),
  source: cms,
  total_cms_books: items.length,
  books
};
// 4. 新书补齐 registry 与 toc 骨架：目录主页与后续分批翻译都能直接识别
const regPath = 'data/registry/books.json';
const registry = JSON.parse(fs.readFileSync(regPath, 'utf8'));
const regMap = new Map(registry.books.map((b) => [b.slug, b]));
for (const b of books) {
  const cur = regMap.get(b.slug);
  if (!cur) {
    const entry = {
      slug: b.slug, title: b.title, title_zh: b.title_zh, subject: b.subject, level: b.level,
      priority: b.priority, theme: 'gray', chapter_count: new Set(b.pages.map((p) => p.chapter).filter(Boolean)).size,
      page_count: b.page_count, translated_pages: 0
    };
    registry.books.push(entry);
    regMap.set(b.slug, entry);
  }
  const tocPath = `data/books/${b.slug}/toc.json`;
  if (!fs.existsSync(tocPath)) {
    fs.mkdirSync(path.dirname(tocPath), { recursive: true });
    fs.writeFileSync(tocPath, JSON.stringify({
      slug: b.slug, title: b.title, title_zh: b.title_zh, subject: b.subject, level: b.level,
      priority: b.priority, theme: 'gray', source: b.source, page_count: b.page_count,
      translated_pages: cur?.translated_pages || 0, pages: b.pages
    }, null, 2) + '\n');
  }
}
if (!dryRun) {
  fs.mkdirSync('data/registry', { recursive: true });
  fs.writeFileSync('data/registry/site-catalog.json', JSON.stringify(catalog, null, 2) + '\n');
  fs.writeFileSync(regPath, JSON.stringify(registry, null, 2) + '\n');
}

const batches = JSON.parse(fs.readFileSync('docs/ops/batches.json', 'utf8'));
const existingBatches = [...(batches.completed || []), ...(batches.pending || [])];
const covered = new Map();
for (const x of existingBatches) {
  if (!covered.has(x.book)) covered.set(x.book, new Set());
  for (const s of x.slugs) covered.get(x.book).add(s);
}
const queue = JSON.parse(fs.readFileSync('docs/ops/queue.json', 'utf8'));
const newBatches = [];
for (const b of books) {
  const existingSlugs = covered.get(b.slug) || new Set();
  const todo = [...new Set(b.pages.map((p) => p.slug))].filter((s) => !existingSlugs.has(s));
  for (let i = 0; i < todo.length; i += batchSize) {
    newBatches.push({
      id: `D${String(batchSize).padStart(2, '0')}-` + String(newBatches.length + 1).padStart(3, '0'),
      book: b.slug, slugs: todo.slice(i, i + batchSize),
      issue: queue.issue, state: 'pending', source: 'site-discovery'
    });
  }
}
// 末批不足 batch_size 时用本书已覆盖页补齐，保证调度器批次大小恒定
for (const batch of newBatches) {
  if (batch.slugs.length >= batchSize) continue;
  const pad = [...(covered.get(batch.book) || [])].filter((x) => !batch.slugs.includes(x))
    .slice(0, batchSize - batch.slugs.length);
  batch.slugs = batch.slugs.concat(pad);
  while (batch.slugs.length < batchSize) batch.slugs.push(batch.slugs[batch.slugs.length % batch.slugs.length]);
}
batches.pending = [...(batches.pending || []), ...newBatches];
if (!dryRun) fs.writeFileSync('docs/ops/batches.json', JSON.stringify(batches, null, 2) + '\n');
console.log(`discover-site: ${books.length} books, ${books.reduce((n, b) => n + b.page_count, 0)} pages, +${newBatches.length} queued batches`);
