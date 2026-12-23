// 把 translations.json 的中文写入页面数据，保证中英逐块 id 对齐
// 用法: node scripts/translate-page.mjs <book> <slug>
import fs from 'node:fs';
import path from 'node:path';

const [book, slug] = process.argv.slice(2);
const dir = path.join('data/books', book, 'pages');
const pagePath = path.join(dir, `${slug}.json`);
const trPath = path.join(dir, `${slug}.translations.json`);
const page = JSON.parse(fs.readFileSync(pagePath, 'utf8'));
const tr = JSON.parse(fs.readFileSync(trPath, 'utf8'));
if (tr.title_zh) page.title.zh = tr.title_zh;
for (const b of page.blocks) {
  const t = tr.blocks[b.id];
  if (t) { b.zh = t; b.text_zh = t.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim(); }
}
page.blocks = page.blocks.filter((b) => b.zh);
page.status = 'translated';
fs.writeFileSync(pagePath, JSON.stringify(page, null, 2));
console.log(`✓ ${book}/${slug}: ${page.blocks.length} 个对齐段落已中文化`);
