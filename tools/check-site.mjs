// L3 可达与 L4 交互口径静态检查
import fs from 'node:fs';
import path from 'node:path';
const read = (p) => fs.readFileSync(p, 'utf8');
let bad = 0;
const ok = (n, v) => { console.log((v ? '✓ ' : '✗ ') + n); if (!v) bad++; };
const html = read('index.html');
const app = read('src/js/app.js');
const render = read('src/js/render.js');
const i18n = read('src/js/i18n.js');
const css = read('src/css/app.css');
const reg = JSON.parse(read('data/registry/books.json'));

ok('右上角固定语言切换', /\.cn-lang-toggle\s*\{[^}]*position:\s*fixed[^}]*right:/.test(css));
ok('抽屉宽度 ≤80vw', /--cn-drawer-w:\s*min\(80vw/.test(css));
ok('按段落锚定', /data-block-id/.test(i18n) && /data-block-id/.test(render));
ok('切换捕获与还原', /captureAnchor/.test(i18n) && /restoreAnchor/.test(i18n));
ok('中英文按钮入口', /data-lang="zh"/.test(html) && /data-lang="en"/.test(html));
ok('ES module 入口', /type="module" src="src\/js\/app.js"/.test(html));
for (const b of reg.books) {
  ok(`toc ${b.slug}`, fs.existsSync(path.join('data/books', b.slug, 'toc.json')));
}
const dir = 'data/books/biology-2e/pages';
const page = JSON.parse(read(path.join(dir, '3-3-lipids.json')));
ok('3.3 Lipids 全段中文化', page.blocks.length > 0 && page.blocks.every((x) => x.zh && x.text_zh));
if (bad) process.exit(1);

const catalog = read('data/registry/site-catalog.json');
ok('翻译导航高密度布局', /\.cn-nav-wrap/.test(css) && /\.cn-nav-chapters/.test(css) && /\.cn-nav-check/.test(css));
ok('导航首页已翻译优先且分勾选态', /P0_ORDER/.test(read('src/modules/catalog.js'))
  && /is-done/.test(read('src/modules/catalog.js')) && /☐/.test(read('src/modules/catalog.js'))
  && /✓/.test(read('src/modules/catalog.js')));
ok('导航首页读取 site-catalog 以展开章节', /renderHome\(state\.registry, state\.ui, i18n\.getLang\(\), state\.catalog\)/.test(app)
  && catalog.includes('"physics"'));
