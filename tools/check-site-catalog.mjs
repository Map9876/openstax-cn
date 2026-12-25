// 整站目录契约：目录主页数据、发现脚本与批次衔接
import fs from 'node:fs';
let bad = 0;
const ok = (n, v) => { console.log((v ? '✓ ' : '✗ ') + n); if (!v) bad++; };
const cat = JSON.parse(fs.readFileSync('data/registry/site-catalog.json', 'utf8'));
const reg = JSON.parse(fs.readFileSync('data/registry/books.json', 'utf8'));
const batches = JSON.parse(fs.readFileSync('docs/ops/batches.json', 'utf8'));
const app = fs.readFileSync('src/js/app.js', 'utf8');
const catalog = fs.readFileSync('src/modules/catalog.js', 'utf8');
const script = fs.readFileSync('scripts/discover-site.mjs', 'utf8');
const queue = JSON.parse(fs.readFileSync('docs/ops/queue.json', 'utf8'));
const cfg = JSON.parse(fs.readFileSync('docs/ops/config.json', 'utf8'));

ok('site-catalog 有书目与页码', cat.books.length >= 4 && cat.books.every((b) => b.slug && b.page_count > 0 && Array.isArray(b.pages)));
ok('catalog 与 registry 同步', cat.books.every((b) => reg.books.some((r) => r.slug === b.slug && r.page_count === b.page_count)));
ok('每本新书有 toc', cat.books.every((b) => fs.existsSync(`data/books/${b.slug}/toc.json`)));
ok('发现脚本走 CMS + REX 树', script.includes("apps/cms/api/v2/pages") && script.includes("type=books.Book") && /__PRELOADED_STATE__/.test(script) && script.includes("content?.book?.tree"));
ok('目录主页 #site 路由', /book === 'site'/.test(app) && /renderSiteDirectory/.test(app));
ok('目录页按学科/教材/章节展开', /cn-dir-subject/.test(catalog) && /cn-dir-book/.test(catalog) && /cn-dir-chapter/.test(catalog));
ok('整站批次齐全且大小一致', (batches.pending || []).every((b) => b.book && b.slugs.length === cfg.batch_size && (b.state === 'pending' || b.state === 'dispatched'))
  && ((batches.pending || []).length > 0 || /crontab: 0 4 /.test(fs.readFileSync('.cnb.yml', 'utf8'))));
const covered = new Set([...(batches.completed || []), ...(batches.pending || [])].flatMap((b) => b.slugs.map((s) => b.book + '/' + s)));
const missing = cat.books.flatMap((b) => b.pages.map((p) => b.slug + '/' + p.slug).filter((s) => !covered.has(s)));
ok('目录页全部进入调度队列', missing.length === 0);
if (bad) process.exit(1);
console.log(`✓ check-site-catalog: ${cat.books.length} 本 / ${cat.books.reduce((n, b) => n + b.page_count, 0)} 页已编目入队`);
