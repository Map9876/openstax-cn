// 从 OpenStax 页面 HTML 抽取段落/标题/图表级块，生成 data/books/<book>/pages/<slug>.json
// 用法: node scripts/extract-page-blocks.mjs <book> <slug> <html-file>
import fs from 'node:fs';
import path from 'node:path';

const [book, slug, file] = process.argv.slice(2);
if (!book || !slug || !file) { console.error('usage: extract-page-blocks.mjs <book> <slug> <html-file>'); process.exit(1); }
const raw = fs.readFileSync(file, 'utf8');
const toc = JSON.parse(fs.readFileSync(path.join('data/books', book, 'toc.json'), 'utf8'));
const meta = toc.by_slug[slug];
if (!meta) { console.error(`slug ${slug} not in ${book} toc`); process.exit(1); }

const pageStart = raw.indexOf('<div data-type="page"');
if (pageStart < 0) { console.error('no [data-type=page] found'); process.exit(1); }
const body = raw.slice(raw.indexOf('>', pageStart) + 1, raw.indexOf('</main>', pageStart));

const voidTags = new Set(['img','br','hr','meta','link','input','source','area','base','col','embed','param','track','wbr']);
function splitTop(html) {
  let depth = 0, i = 0, start = 0, out = [];
  while (i < html.length) {
    if (html[i] === '<') {
      if (html.startsWith('<!--', i)) { i = html.indexOf('-->', i) + 3; continue; }
      if (html.startsWith('</', i)) {
        depth--;
        if (depth === 0) { out.push(html.slice(start, i)); start = html.indexOf('>', i) + 1; i = start; continue; }
        i = html.indexOf('>', i) + 1; continue;
      }
      const m = html.slice(i).match(/^<([a-zA-Z0-9-]+)([^>]*?)(\/?)>/);
      if (m) { if (!m[3] && !voidTags.has(m[1])) depth++; i += m[0].length; continue; }
    }
    i++;
  }
  if (start < html.length) out.push(html.slice(start));
  return out;
}
const clean = (h) => h.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();

const blocks = [];
const used = new Set();
let seq = 0;
function addBlock(html, tag, id) {
  const text = clean(html);
  if (!text) return;
  let bid = id || `blk-${String(++seq).padStart(5, '0')}`;
  while (used.has(bid)) bid = `blk-${String(++seq).padStart(5, '0')}`;
  used.add(bid);
  blocks.push({ id: bid, tag, en: html.trim(), zh: '', text_en: text, text_zh: '' });
}
function walk(html) {
  for (const part of splitTop(html)) {
    const m = part.match(/^\s*<([a-zA-Z0-9-]+)([^>]*)>/);
    if (!m) continue;
    const tag = m[1].toLowerCase();
    const idm = m[2].match(/\sid="([^"]+)"/);
    const id = idm ? idm[1] : null;
    const isLeaf = ['p','ul','ol','h2','h3','h4','table','dl'].includes(tag);
    const isFigure = tag === 'div' && /class="[^"]*\bos-figure\b/.test(m[2]);
    const isNote = tag === 'div' && /\sdata-type="note"/.test(m[2]);
    if (isLeaf || isFigure || isNote) {
      // 注释框按内部段落 / 标题 / 图分别抽取，保证学习交互块可逐段对齐
      if (isNote) {
        const inner = part.slice(part.indexOf('>') + 1).replace(/<\/[a-zA-Z0-9-]+>\s*$/, '');
        walk(inner);
      } else {
        addBlock(part, tag, id);
      }
      continue;
    }
    const inner = part.slice(part.indexOf('>') + 1).replace(/<\/[a-zA-Z0-9-]+>\s*$/, '');
    if (inner.trim()) walk(inner);
  }
}
walk(body);

const titleId = `title-${slug}`;
const titleHtml = `<h2 data-type="document-title"><span class="os-number">${meta.chapter}</span> <span class="os-text">${meta.title}</span></h2>`;
const out = {
  book, slug,
  title: { en: meta.title, zh: '' },
  chapter: meta.chapter,
  chapter_title: meta.chapter_title,
  unit: meta.unit,
  source_url: `https://openstax.org/books/${book}/pages/${slug}`,
  status: 'draft',
  blocks: [{ id: titleId, tag: 'h2', en: titleHtml, zh: '', text_en: `${meta.chapter} ${meta.title}`, text_zh: '' }, ...blocks]
};
fs.mkdirSync(path.join('data/books', book, 'pages'), { recursive: true });
fs.writeFileSync(path.join('data/books', book, 'pages', `${slug}.json`), JSON.stringify(out, null, 2));
console.log(`✓ ${book}/${slug}: ${out.blocks.length} blocks`);
