// N012 数据契约校验：registry / books / translations / i18n / src/modules 分层与段落级对齐
import fs from 'node:fs';
import path from 'node:path';

const root = process.cwd();
const readJson = (p) => JSON.parse(fs.readFileSync(path.join(root, p), 'utf8'));
const registry = readJson('data/registry/books.json');
const layers = registry.layers || {};
let errors = 0;
const fail = (m) => { errors++; console.error('✗ ' + m); };

const requiredLayers = {
  registry: 'data/registry',
  books: 'data/books',
  i18n: 'data/i18n',
  translations: 'data/translations',
  modules: 'src/modules'
};
for (const [k, dir] of Object.entries(requiredLayers)) {
  if (layers[k] && layers[k] !== dir) fail(`unexpected layer ${k}: ${layers[k]}`);
  if (!fs.existsSync(path.join(root, dir))) fail(`missing layer dir: ${dir}`);
}
if (!fs.existsSync(path.join(root, 'data/i18n/ui.json'))) fail('missing data/i18n/ui.json');
for (const m of ['data.js', 'catalog.js', 'reader.js', 'ui.js']) {
  if (!fs.existsSync(path.join(root, 'src/modules', m))) fail(`missing src/modules/${m}`);
}

for (const b of registry.books) {
  const tocPath = path.join(root, 'data/books', b.slug, 'toc.json');
  if (!fs.existsSync(tocPath)) { fail(`missing toc: ${b.slug}`); continue; }
  const toc = readJson(`data/books/${b.slug}/toc.json`);
  if (toc.pages.length !== b.page_count) fail(`${b.slug} page count mismatch`);
  if (toc.translated_pages !== undefined && toc.translated_pages !== b.translated_pages) {
    fail(`${b.slug} translated_pages mismatch (registry=${b.translated_pages}, toc=${toc.translated_pages})`);
  }
  const tocSlugs = new Set((toc.pages || []).map((p) => p.slug));
  const dir = path.join(root, 'data/books', b.slug, 'pages');
  if (!fs.existsSync(dir)) continue;
  const pageFiles = fs.readdirSync(dir).filter((f) => f.endsWith('.json')).sort();
  const trDir = path.join(root, 'data/translations', b.slug);
  const trFiles = fs.existsSync(trDir)
    ? fs.readdirSync(trDir).filter((f) => f.endsWith('.json')).sort()
    : [];
  if (pageFiles.length !== trFiles.length) fail(`${b.slug}: page/translation count mismatch`);
  let translated = 0;
  for (const f of pageFiles) {
    const slug = f.slice(0, -5);
    if (!tocSlugs.has(slug)) fail(`${b.slug}/${slug}: not in toc`);
    const page = readJson(`data/books/${b.slug}/pages/${f}`);
    if (!Array.isArray(page.blocks) || !page.blocks.length) fail(`${b.slug}/${f}: empty blocks`);
    if (!page.title || !page.title.en) fail(`${b.slug}/${f}: missing en title`);
    const ids = new Set();
    for (const blk of page.blocks) {
      if (!blk.id) fail(`${b.slug}/${f}: block without id`);
      if (ids.has(blk.id)) fail(`${b.slug}/${f}: duplicated id ${blk.id}`);
      ids.add(blk.id);
      if (!blk.en) fail(`${b.slug}/${f}/${blk.id}: missing en`);
    }
    const trPath = `data/translations/${b.slug}/${slug}.json`;
    if (!fs.existsSync(path.join(root, trPath))) { fail(`missing translation: ${trPath}`); continue; }
    const tr = readJson(trPath);
    if (!tr.title_zh) fail(`${trPath}: missing title_zh`);
    if (page.title.zh && page.title.zh !== tr.title_zh) fail(`${trPath}: title_zh differs from page`);
    const trBlocks = tr.blocks;
    if (!trBlocks || Array.isArray(trBlocks) || typeof trBlocks !== 'object') {
      fail(`${trPath}: blocks must be an id-keyed object`);
      continue;
    }
    const trIds = Object.keys(trBlocks);
    if (ids.size !== trIds.length || ids.size !== new Set(trIds).size) {
      fail(`${b.slug}/${slug}: block id count mismatch (page=${ids.size}, translation=${trIds.length})`);
    }
    for (const id of trIds) {
      if (!ids.has(id)) fail(`${b.slug}/${slug}: translation block id not in page: ${id}`);
      if (typeof trBlocks[id] !== 'string' || !trBlocks[id].trim()) fail(`${trPath}/${id}: empty translation`);
    }
    for (const blk of page.blocks) {
      if (!blk.zh) fail(`${b.slug}/${f}/${blk.id}: missing zh`);
      else if (blk.zh !== trBlocks[blk.id]) fail(`${b.slug}/${f}/${blk.id}: page zh differs from translation layer`);
    }
    if (page.status === 'translated') translated++;
  }
  if (b.translated_pages !== translated) {
    fail(`${b.slug}: translated_pages=${b.translated_pages} but ${translated} translated page(s) found`);
  }
}
if (errors) { console.error(`check-data: ${errors} error(s)`); process.exit(1); }
console.log('✓ check-data: 分层目录、registry/toc 计数与 books↔translations 段落级契约合法');
