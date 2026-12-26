// 全量兼容层自动重建：覆盖所有已译教材的导航译名、轻量路由表、图索引与搜索索引
// 只读取 data/translations 与 data/books，不修改任何译文内容（不影响翻译 NPC 效率）
import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';

const run = (script, args = []) => execFileSync('node', [script, ...args], { encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'] });
const readJson = (p) => JSON.parse(fs.readFileSync(p, 'utf8'));
const writeJson = (p, v) => fs.writeFileSync(p, JSON.stringify(v) + '\n');

const registry = readJson('data/registry/books.json');
const translatedBooks = registry.books
  .filter((b) => b.translated_pages > 0 && fs.existsSync(`data/translations/${b.slug}`))
  .map((b) => b.slug);
console.log(`compat: ${translatedBooks.length} translated books`);

// 1) 轻量路由表：所有书页 slug 与章容器，供正文链接跨教材解析
const routes = {};
for (const b of registry.books) {
  const p = `data/books/${b.slug}/toc.json`;
  if (!fs.existsSync(p)) continue;
  const toc = readJson(p);
  routes[b.slug] = {
    slug: toc.slug,
    pages: (toc.pages || []).map((x) => x.slug),
    chapters: (toc.chapters || []).map((c) => ({ number: c.number, slug: c.slug, title: c.title }))
  };
}
writeJson('data/registry/routes.json', routes);
console.log(`compat: routes.json ${(JSON.stringify(routes).length / 1e6).toFixed(2)} MB`);

// 2) 导航译名：所有已译教材（不再只限物化生四本）
run('scripts/build-nav-i18n.mjs', ['--all']);

// 3) 静态图索引：所有已译教材（从 en/zh 块抽取 figure/table 锚点与图注）
run('tools/build-figure-index.mjs', ['--all']);

// 4) 搜索索引与进度报表：全量已译教材
run('scripts/build-search-index.mjs');
console.log('compat: rebuilt nav / routes / figures / search / progress');
