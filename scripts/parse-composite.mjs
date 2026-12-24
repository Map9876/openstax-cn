// 独立解析 composite-page（章末复合页）为段落级块
import fs from 'node:fs';
import path from 'node:path';

const [book, slug, file] = process.argv.slice(2);
const raw = fs.readFileSync(file, 'utf8');
const toc = JSON.parse(fs.readFileSync(path.join('data/books', book, 'toc.json'), 'utf8'));
const meta = toc.by_slug[slug];
const s = raw.indexOf('<main class="page-content"');
const e = raw.indexOf('</main>', s);
const c = raw.match(/<div[^>]*data-type="composite-page"[^>]*>/);
if (s < 0 || e < 0 || !c) { console.error('composite not found'); process.exit(1); }
// strip the outer composite-page opening <div> and its matching closing </div> from the shell
const inner = raw.slice(c.index + c[0].length, e).trim();
const tail = inner.lastIndexOf('</div>');
let body = inner.slice(0, tail).replace(/<\/[a-zA-Z0-9-]+>\s*$/, '');

const voidTags = new Set(['img','br','hr','meta','link','input','source','area','base','col','embed','param','track','wbr']);
function stripComments(html) { return html.replace(/<!--[\s\S]*?-->/g, ' '); }
function splitTop(html) {
  html = stripComments(html);
  let depth = 0, i = 0, start = 0, out = [];
  while (i < html.length) {
    if (html[i] === '<') {
      if (html.startsWith('</', i)) {
        if (depth === 0) { start = html.indexOf('>', i) + 1; i = start; continue; }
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
const isLeafTag = (tag) => ['p','ul','ol','h2','h3','h4','table','dl','li'].includes(tag);
const blocks = [];
let seq = 0;
function addBlock(html, tag) {
  const idm = html.match(/^\s*<[a-zA-Z0-9-]+[^>]*\sid="([^"]+)"/);
  const id = idm ? idm[1] : `blk-${String(++seq).padStart(5, '0')}`;
  if (!idm) seq++;
  const text = clean(html);
  if (!text) return;
  blocks.push({ id, tag, en: html.trim(), zh: '', text_en: text, text_zh: '' });
}
function balanced(html) {
  let s = html;
  for (const tag of ['div','section','ol','ul','li','figure','aside','header','dl','table','tbody','tr','td']) {
    const o = (s.match(new RegExp('<' + tag + '\\b', 'g')) || []).length;
    const c = (s.match(new RegExp('</' + tag + '>', 'g')) || []).length;
    if (o > c) s += `</${tag}>`.repeat(o - c);
  }
  return s;
}
function closeTags(html) {
  let s = html.trim();
  for (const tag of ['div','section','ol','ul','li','figure','aside','header','dl','h2','h3','h4','p','table']) {
    const o = (s.match(new RegExp('<' + tag + '\\b', 'g')) || []).length;
    const c = (s.match(new RegExp('</' + tag + '>', 'g')) || []).length;
    if (o > c) s += `</${tag}>`.repeat(o - c);
  }
  return s;
}
function walk(html, depth = 0, isRoot = false) {
  if (depth > 12) return;
  for (const part of splitTop(html)) {
    const m = part.match(/^\s*<([a-zA-Z0-9-]+)([^>]*)>/);
    if (!m) continue;
    const tag = m[1];
    const isLeaf = isLeafTag(tag) || tag === 'div' && /data-type="(problem|solution|question-stem)"/.test(m[2]);
    const isQuestionStem = tag === 'div' && /data-type="question-stem"/.test(m[2]);
    const isExercise = tag === 'div' && /data-type="(injected-exercise|exercise)"/.test(m[2]);
    if (isExercise) {
      const inner = part.slice(part.indexOf('>') + 1).replace(/<\/[a-zA-Z0-9-]+>\s*$/, '');
      const d = (inner.match(/<div\b/g)||[]).length - (inner.match(/<\/div>/g)||[]).length;
      walk(balanced(d > 0 ? inner + '</div>'.repeat(d) : inner), depth + 1);
      continue;
    }
    if (isLeaf || isQuestionStem || (tag === 'div' && /\bos-figure\b/.test(m[2]))) {
      addBlock(closeTags(part), tag);
      continue;
    }
    let inner = part.slice(part.indexOf('>') + 1).replace(/<\/[a-zA-Z0-9-]+>\s*$/, '').trim();
    const closes = (inner.match(new RegExp('</' + tag + '>', 'g')) || []).length;
    if (tag === 'section' && closes === 0) inner += '</section>';
    if (inner.trim()) walk(balanced(inner), depth + 1);
  }
}
// Drop the outer composite-page <div> and its closing tag
const container = body;
walk(balanced(container), 0, true);
const seen = new Set();
for (const b of blocks) { if (seen.has(b.id)) b.id = `blk-${String(++seq).padStart(5, '0')}`; seen.add(b.id); }
const titleId = `title-${slug}`;
const titleHtml = `<h2 data-type="document-title"><span class="os-number">${meta.chapter}</span> <span class="os-text">${meta.title}</span></h2>`;
const out = { book, slug, title: { en: meta.title, zh: '' }, chapter: meta.chapter, chapter_title: meta.chapter_title, unit: meta.unit, source_url: `https://openstax.org/books/${book}/pages/${slug}`, status: 'draft', blocks: [{ id: titleId, tag: 'h2', en: titleHtml, zh: '', text_en: `${meta.chapter} ${meta.title}`, text_zh: '' }, ...blocks] };
fs.mkdirSync(path.join('data/books', book, 'pages'), { recursive: true });
fs.writeFileSync(path.join('data/books', book, 'pages', `${slug}.json`), JSON.stringify(out, null, 2));
console.log(`✓ ${book}/${slug}: ${out.blocks.length} blocks`);
