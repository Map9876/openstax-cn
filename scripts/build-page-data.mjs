// 从 OpenStax 页面 HTML 抽取段落级块结构，生成 data/books/<book>/pages/<slug>.json
// 用法: node scripts/build-page-data.mjs <book> <slug> <html-file>
import fs from 'node:fs';
import path from 'node:path';

const [book, slug, file] = process.argv.slice(2);
// B006 fetch enhancement: composite pages, footnotes & sub-book-tree nodes
if (!book || !slug || !file) { console.error('usage: build-page-data.mjs <book> <slug> <html-file>'); process.exit(1); }
const raw = fs.readFileSync(file, 'utf8');
const toc = JSON.parse(fs.readFileSync(path.join('data/books', book, 'toc.json'), 'utf8'));
const meta = toc.by_slug[slug];
if (!meta) { console.error(`slug ${slug} not in ${book} toc`); process.exit(1); }

const pageStart = raw.indexOf('<div data-type="page"');
if (pageStart < 0) { console.error('no [data-type=page] found'); process.exit(1); }
const body = raw.slice(raw.indexOf('>', pageStart) + 1, raw.indexOf('</main>', pageStart))
  .replace(/\s*<\/div>\s*$/, '');
const abstractMatch = raw.match(/<div data-type="abstract"[\s\S]*?<\/div>\s*<\/div>\s*<\/div>|<div data-type="abstract"[\s\S]*?(?=<p id=|<section )/);
const abstractFile = path.join('data/abstracts', book, `${slug}.json`);
const abstractBlocks = fs.existsSync(abstractFile) ? JSON.parse(fs.readFileSync(abstractFile, 'utf8')) : [];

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
  return out;
}

const clean = (h) => h.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
const blocks = [];
let seq = 0;
for (const ab of abstractBlocks) blocks.push({ id: ab.id, tag: ab.tag, en: ab.en, zh: ab.zh || '', text_en: ab.text_en, text_zh: '' });
function addBlock(html, tag) {
  const idm = html.match(/^\s*<[a-zA-Z0-9-]+[^>]*\sid="([^"]+)"/);
  const id = idm ? idm[1] : `blk-${String(++seq).padStart(5, '0')}`;
  const text = clean(html);
  if (!text) return;
  blocks.push({ id, tag, en: html.trim(), zh: '', text_en: text, text_zh: '' });
}
function walk(html, depth = 0) {
  const parts = splitTop(html);
  for (const part of parts) {
    const m = part.match(/^\s*<([a-zA-Z0-9-]+)([^>]*)>/);
    if (!m) continue;
    const tag = m[1];
    const isContainer = ['section','div','figure','article','aside'].includes(tag);
    const isLeaf = ['p','ul','ol','h2','h3','h4','table','dl'].includes(tag);
    const idm = m[2].match(/\sid="([^"]+)"/);
    if (isLeaf || (isContainer && idm)) {
      addBlock(part, tag);
      continue;
    }
    const inner = part.slice(part.indexOf('>') + 1).replace(/<\/[a-zA-Z0-9-]+>\s*$/, '');
    if (inner.trim()) walk(inner, depth + 1);
  }
}
walk(body);

const titleId = `title-${slug}`;
const titleHtml = `<h2 data-type="document-title"><span class="os-number">${meta.chapter}</span> <span class="os-text">${meta.title}</span></h2>`;
const out = {
  book: book,
  slug: slug,
  title: { en: meta.title, zh: '' },
  chapter: meta.chapter,
  chapter_title: meta.chapter_title,
  unit: meta.unit,
  source_url: `https://openstax.org/books/${book}/pages/${slug}`,
  status: 'draft',
  blocks: [{ id: titleId, tag: 'h2', en: titleHtml, zh: '', text_en: `${meta.chapter} ${meta.title}`, text_zh: '' }, ...blocks]
};
const dir = path.join('data/books', book, 'pages');
fs.mkdirSync(dir, { recursive: true });
fs.writeFileSync(path.join(dir, `${slug}.json`), JSON.stringify(out, null, 2));
console.log(`✓ ${book}/${slug}: ${out.blocks.length} blocks`);
