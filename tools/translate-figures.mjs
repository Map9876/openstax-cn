// 按 id 把图注、图片 alt、aria-label 的中文写入页面块，并生成 data/translations/<book>/<slug>.json
// 用法: node tools/translate-figures.mjs <book> <slug> <fig-zh.json>
import fs from 'node:fs';
import path from 'node:path';

const [book, slug, figFile] = process.argv.slice(2);
if (!book || !slug || !figFile) { console.error('usage: translate-figures.mjs <book> <slug> <fig-zh.json>'); process.exit(1); }
const pagePath = path.join('data/books', book, 'pages', `${slug}.json`);
const page = JSON.parse(fs.readFileSync(pagePath, 'utf8'));
const figZh = JSON.parse(fs.readFileSync(figFile, 'utf8'));
const clean = (h) => h.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
const unescape = (s) => s.replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#39;/g, "'");
const resolve = (h, map, key) => h.replace(new RegExp(`\\b${key}="([^"]*)"`, 'g'), (m, val) => {
  const zh = map[unescape(val)];
  return zh ? `${key}="${zh.replace(/"/g, '&quot;')}"` : m;
});

for (const b of page.blocks) {
  const f = figZh[b.id];
  if (!f) continue;
  let zh = b.en;
  if (f.caption) {
    zh = zh.replace(/(<figcaption\b[^>]*>[\s\S]*?<span class="os-caption">)([\s\S]*?)(<\/span>)/,
      (m, a, cap, c) => a + f.caption + c);
    zh = zh.replace(/<span class="os-title-label">Figure <\/span>/, '<span class="os-title-label">图 </span>');
  }
  if (f.alt) {
    zh = resolve(zh, f.alt, 'data-alt');
    zh = resolve(zh, f.alt, 'alt');
    zh = resolve(zh, f.alt, 'aria-label');
  }
  b.zh = zh;
  b.text_zh = clean(zh);
}

fs.mkdirSync(path.join('data/translations', book), { recursive: true });
fs.writeFileSync(path.join('data/translations', book, `${slug}.json`), JSON.stringify({ title_zh: '', blocks: {} }, null, 2));
fs.writeFileSync(pagePath, JSON.stringify(page, null, 2));
console.log(`✓ ${book}/${slug}: ${Object.keys(figZh).length} 图块已本地化`);
