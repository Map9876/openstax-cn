// 按 id 把译文写入页面块与 data/translations/<book>/<slug>.json
// 译文文件为 JSON 对象：{ "title_zh": "...", "blocks": { "<id>": "<html>", ... } }
// 用法: node tools/translate-text.mjs <book> <slug> <zh.json>
import fs from 'node:fs';
import path from 'node:path';

const [book, slug, zhFile] = process.argv.slice(2);
if (!book || !slug || !zhFile) { console.error('usage: translate-text.mjs <book> <slug> <zh.json>'); process.exit(1); }
const pagePath = path.join('data/books', book, 'pages', `${slug}.json`);
const page = JSON.parse(fs.readFileSync(pagePath, 'utf8'));
const zh = JSON.parse(fs.readFileSync(zhFile, 'utf8'));
const clean = (h) => h.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
const trPath = path.join('data/translations', book, `${slug}.json`);
const tr = fs.existsSync(trPath) ? JSON.parse(fs.readFileSync(trPath, 'utf8')) : { title_zh: '', blocks: {} };
if (zh.title_zh) { page.title.zh = zh.title_zh; tr.title_zh = zh.title_zh; }
for (const [id, html] of Object.entries(zh.blocks || {})) {
  if (!page.blocks.some((b) => b.id === id)) throw new Error(`unknown block id ${id}`);
  tr.blocks[id] = html;
}
for (const b of page.blocks) {
  if (tr.blocks[b.id]) { b.zh = tr.blocks[b.id]; b.text_zh = clean(b.zh); }
}
const missing = page.blocks.filter((b) => !b.zh).map((b) => b.id);
if (missing.length) { console.error('missing translations: ' + missing.join(', ')); process.exit(1); }
page.status = 'translated';
fs.mkdirSync(path.join('data/translations', book), { recursive: true });
fs.writeFileSync(trPath, JSON.stringify(tr, null, 2));
fs.writeFileSync(pagePath, JSON.stringify(page, null, 2));
console.log(`✓ ${book}/${slug}: ${page.blocks.length} blocks 全部中英对齐`);
