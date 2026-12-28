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

const pageStart = raw.indexOf('<main class="page-content"');
if (pageStart < 0) { console.error('no [data-type=page] found'); process.exit(1); }
let body = raw.slice(raw.indexOf('>', pageStart) + 1, raw.indexOf('</main>', pageStart)).trim();
// Mask quoted attribute values so stray '<' inside alt text cannot corrupt tag splitting.
const attrMask = new Map();
body = body.replace(/="([^"]*)"/g, (_, v) => `="${v.trim().replace(/"/g, '&quot;').replace(/</g, '&lt;').replace(/>/g, '&gt;')}"`);
while ((body.match(/<div\b/g) || []).length > (body.match(/<\/div>/g) || []).length) body += '</div>';
body = (body.match(/<\/?div\b/g) || []).length ? body.slice(body.indexOf('<div')) : body;
if (body.startsWith('<div data-dynamic-style=')) {
  const inner = body.indexOf('<div ', body.indexOf('>') + 1);
  if (inner > 0) body = body.slice(inner);
}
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

const clean = (h) => h.replace(/<!--[\s\S]*?-->/g, ' ').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
const blocks = [];
let seq = 0;
for (const ab of abstractBlocks) blocks.push({ id: ab.id, tag: ab.tag, en: ab.en, zh: ab.zh || '', text_en: ab.text_en, text_zh: '' });
function addBlock(html, tag, forcedId) {
  const idm = html.match(/^\s*<[a-zA-Z0-9-]+[^>]*\sid="([^"]+)"/);
  const id = forcedId || (idm ? idm[1] : `blk-${String(++seq).padStart(5, '0')}`);
  if (!forcedId && !idm) seq++;
  const text = clean(html);
  if (!text) return;
  blocks.push({ id, tag, en: html.trim(), zh: '', text_en: text, text_zh: '' });
}
function closeTags(html) {
  let s = html.trim();
  for (const tag of ['div','section','ol','ul','li','figure','aside','header','dl','h2','h3','h4','p']) {
    const o = (s.match(new RegExp('<' + tag + '\\b', 'g')) || []).length;
    const c = (s.match(new RegExp('</' + tag + '>', 'g')) || []).length;
    if (o > c) s += `</${tag}>`.repeat(o - c);
  }
  return s;
}
function walk(html, depth = 0) {
  if (depth > 12) return;
  const parts = splitTop(html);
  for (const part of parts) {
    const m = part.match(/^\s*<([a-zA-Z0-9-]+)([^>]*)>/);
    if (!m) continue;
    const tag = m[1];
    const isContainer = ['section','div','figure','article','aside'].includes(tag);
    const isLeaf = ['p','ul','ol','h2','h3','h4','table','dl','li'].includes(tag);
    const isQuestionStem = tag === 'div' && /data-type="question-stem"/.test(m[2]);
    const isExercise = tag === 'div' && /data-type="(injected-exercise|exercise)"/.test(m[2]);
    if (isExercise) {
      const inner = part.slice(part.indexOf('>') + 1).replace(/<\/[a-zA-Z0-9-]+>\s*$/, '');
      const d = (inner.match(/<div\b/g)||[]).length - (inner.match(/<\/div>/g)||[]).length;
      walk(balanced(d > 0 ? inner + '</div>'.repeat(d) : inner), depth + 1);
      continue;
    }
    const idm = m[2].match(/\sid="([^"]+)"/);
    if (isLeaf || isQuestionStem || (tag === 'div' && /\bos-figure\b/.test(m[2]))) {
      addBlock(closeTags(part), tag);
      continue;
    }
    const inner = part.slice(part.indexOf('>') + 1);
    if (inner.trim()) walk(balanced(inner), depth + 1);
  }
}
// balance tags in each container before descending so splitTop sees complete siblings
function balanced(html) {
  let s = html;
  for (const tag of ['div','section','ol','ul','li','figure','aside','header','dl']) {
    const o = (s.match(new RegExp('<' + tag + '\\b', 'g')) || []).length;
    const c = (s.match(new RegExp('</' + tag + '>', 'g')) || []).length;
    if (o > c) s += `</${tag}>`.repeat(o - c);
  }
  return s;
}
walk(balanced(body));
const seenIds = new Set();
for (const b of blocks) { if (seenIds.has(b.id)) b.id = `blk-${String(++seq).padStart(5, '0')}`; seenIds.add(b.id); }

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
