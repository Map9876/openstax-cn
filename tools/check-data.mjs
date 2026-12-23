import fs from 'node:fs';
import path from 'node:path';

const root = process.cwd();
const registry = JSON.parse(fs.readFileSync(path.join(root, 'data/registry/books.json'), 'utf8'));
let errors = 0;
const fail = (m) => { errors++; console.error('✗ ' + m); };

for (const b of registry.books) {
  const tocPath = path.join(root, 'data/books', b.slug, 'toc.json');
  if (!fs.existsSync(tocPath)) { fail(`missing toc: ${b.slug}`); continue; }
  const toc = JSON.parse(fs.readFileSync(tocPath, 'utf8'));
  if (toc.pages.length !== b.page_count) fail(`${b.slug} page count mismatch`);
  const dir = path.join(root, 'data/books', b.slug, 'pages');
  if (!fs.existsSync(dir)) continue;
  for (const f of fs.readdirSync(dir)) {
    if (!f.endsWith('.json')) continue;
    const page = JSON.parse(fs.readFileSync(path.join(dir, f), 'utf8'));
    if (!Array.isArray(page.blocks) || !page.blocks.length) fail(`${b.slug}/${f}: empty blocks`);
    if (!page.title || !page.title.en) fail(`${b.slug}/${f}: missing en title`);
    const ids = new Set();
    for (const blk of page.blocks) {
      if (!blk.id) fail(`${b.slug}/${f}: block without id`);
      if (ids.has(blk.id)) fail(`${b.slug}/${f}: duplicated id ${blk.id}`);
      ids.add(blk.id);
      if (!blk.en) fail(`${b.slug}/${f}/${blk.id}: missing en`);
    }
  }
}
if (errors) { console.error(`check-data: ${errors} error(s)`); process.exit(1); }
console.log('✓ check-data: 数据与段落对齐结构合法');
