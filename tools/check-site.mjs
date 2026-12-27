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
const scrollbarJs = read('src/modules/scrollbar.js');
const css = read('src/css/app.css');
const reg = JSON.parse(read('data/registry/books.json'));

ok('顶栏内嵌语言切换', /cn-header-actions/.test(html) && /<div class="cn-lang-toggle"/.test(html) && /\.cn-lang-toggle\s*\{[^}]*flex:\s*none/.test(css));
ok('顶栏不溢出且语言按钮常驻可见', /\.cn-header\s*\{[^}]*max-width:\s*100vw/.test(css) && /\.cn-header\s*\{[^}]*overflow:\s*hidden/.test(css) && /\.cn-header-actions\s*\{[^}]*flex:\s*none/.test(css));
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
ok('导航首页读取 site-catalog 以展开章节', /renderHome\(state\.registry, state\.ui, i18n\.getLang\(\), state\.catalog, state\.nav\)/.test(app)
  && catalog.includes('"physics"'));

// 目录/上下页中文化、搜索、中英高亮、图片 CDN 兜底
const catalogJs = read('src/modules/catalog.js');
const readerJs = read('src/modules/reader.js');
const searchJs = read('src/modules/search.js');
const dataJs = read('src/modules/data.js');
const renderJs = read('src/js/render.js');
const nav = JSON.parse(read('data/i18n/nav.zh.json'));
ok('目录与上下页译文索引覆盖物化生四本', ['physics', 'chemistry-2e', 'biology-2e', 'concepts-biology']
  .every((b) => nav.books[b] && Object.keys(nav.books[b].pages).length > 200
    && Object.keys(nav.books[b].chapters).length >= 20));
ok('两段式面包屑 + 上下页使用中文导航', /cn-breadcrumb-line/.test(readerJs)
  && /pageTitle\(/.test(readerJs) && /chapterTitle\(/.test(readerJs) && /data-search-book/.test(readerJs));
ok('抽屉目录与首页章节使用中文导航', /navZh\(nav, book/.test(catalogJs) && /chapterChips/.test(catalogJs));
ok('搜索按钮使用手写 SVG 且界面无 emoji', /iconSearch/.test(read('src/modules/icons.js'))
  && /<svg[^>]*viewBox="0 0 24 24"/.test(read('src/modules/icons.js'))
  && !/[\u{1F300}-\u{1FAFF}]/u.test(html + app + render + catalogJs + readerJs + searchJs + css));
ok('学科搜索入口 + 多页高亮 + 块跳转', /data-search-book/.test(catalogJs)
  && /<mark class="cn-hit">/.test(searchJs) && /data-block-id|block=/.test(searchJs)
  && /cn-search-form/.test(html));
ok('悬浮中央搜索框仅输入关键词且不占顶栏', /cn-search-overlay/.test(html) && /cn-search-float/.test(html)
  && !/cn-search-scope/.test(html) && /position:\s*fixed/.test(css) && /justify-content:\s*center/.test(css)
  && !/\.cn-header \.cn-search-form/.test(css));
ok('搜索结果清晰分隔线', /\.cn-search-result\s*\{[^}]*border-bottom:\s*var\(--cn-line\)/.test(css));
ok('倒排索引与单请求检索', /data\/search\//.test(searchJs) && /parsePostings/.test(searchJs)
  && !/for \(const p of toc\.pages/.test(searchJs)
  && fs.existsSync('scripts/build-search-index.mjs')
  && fs.existsSync('data/search/manifest.json'));
ok('中英切换段落蓝色高亮', /cn-lang-flash/.test(i18n) && /@keyframes cn-lang-flash-key/.test(css));
ok('OpenStax 图片 CDN 兜底', /https:\/\/openstax\.org/.test(renderJs)
  && /image-cdn\/v1\/f=webp/.test(renderJs));
ok('导航译文生成脚本可复现', fs.existsSync('scripts/build-nav-i18n.mjs') && /CHAPTER_ZH/.test(read('scripts/build-nav-i18n.mjs')));

// v9 UI 修复与交互
ok('悬浮搜索框仅保留搜索按钮', /cn-search-float-submit/.test(html) && !/cn-search-float-close/.test(html));
ok('搜索结果仅高亮关键词，不整段刷蓝', /highlightSnippet/.test(searchJs) && !/\.cn-search-frag\s*\{[^}]*background:\s*#d6ecff/.test(css));
ok('关闭搜索浮窗不残留上一轮结果状态', /state\.view = null/.test(app) && /state\.search = null/.test(app));
ok('目录译文无 undefined 且章节页补齐中文名', !/undefined/.test(read('data/i18n/nav.zh.json'))
  && /pageTitleZh\[c\.slug\] = zh/.test(read('scripts/build-nav-i18n.mjs')));
ok('两级面包屑 + 并列章节列表', !/cn-breadcrumb-fold/.test(readerJs + catalogJs) && /cn-book-head/.test(catalogJs)
  && /cn-page-head/.test(readerJs));
ok('笔记与收藏功能', /cn-drawer-notes/.test(html) && /cn-drawer-favorites/.test(html)
  && /saveNote/.test(app) && /toggleFavorite/.test(app) && /cn-fab/.test(html));
ok('细线加深以减轻视觉疲劳', /--cn-line:\s*2px solid/.test(css));

// v10 移动端收屏与输入法防抖
ok('viewport 固定可视区防输入法顶起', /interactive-widget=overlays-content/.test(html)
  && /visualViewport/.test(app) && /syncViewport/.test(app)
  && /el\.style\.top = `\$\{top\}px`/.test(app));
ok('根容器禁止横向撑开', /html, body \{[^}]*overflow-x:\s*hidden/.test(css));
ok('左上角品牌抬头可回主页且右上单手可达', /cn-brand/.test(html) && /href="#"[^>]*aria-label=/.test(html)
  && /cn-header-actions/.test(html) && /cn-lang-toggle/.test(html));
ok('顶栏与常用入口不做长按解释，碳基气泡自适应换行且落在顶栏下方', !/cn-header[^>]*data-tip-allow/.test(html)
  && !/data-tip-allow/.test(html.split('<div class="cn-header-actions"')[0])
  && /TIP_SELECTOR/.test(app) && /header\.getBoundingClientRect\(\)\.bottom/.test(app)
  && /\.cn-tip[^}]*white-space:\s*normal/.test(css)
  && /\.cn-tip[^}]*width:\s*max-content/.test(css)
  && !/for \(const el of \[overlay, drawer, mask\]\)/.test(app));
ok('首页书行标题独占一行、元数据第二行，正文与笔记宽度均衡', /\.cn-nav-row\s*\{[^}]*grid-template-columns:\s*22px minmax\(0, 1fr\) auto/.test(css)
  && /\.cn-nav-title\s*\{[^}]*grid-column:\s*2 \/ -1;\s*grid-row:\s*1/.test(css)
  && /\.cn-nav-title\s*\{[^}]*white-space:\s*normal/.test(css)
  && /\.cn-nav-meta\s*\{[^}]*grid-column:\s*2 \/ -1;\s*grid-row:\s*2/.test(css)
  && /\.cn-nav-chapters\s*\{[^}]*grid-row:\s*3/.test(css)
  && /class="cn-nav-meta"/.test(catalogJs)
  && /\.cn-content-wrap\s*\{[^}]*max-width:\s*92rem/.test(css)
  && /\.cn-note-panel\s*\{[^}]*width:\s*min\(32vw, 38rem\)/.test(css));
ok('首页统计与书行恢复可读间距', /\.cn-nav-stats\s*\{[^}]*padding:\s*10px/.test(css)
  && /\.cn-nav-row\s*\{[^}]*padding:\s*8px/.test(css)
  && /\.cn-nav-group\s*\{[^}]*margin-top:\s*16px/.test(css));
ok('按钮配色与 OpenStax REX 原版一致（无边框灰底对比 + 浅蓝工具按钮）', /\.cn-icon-btn\s*\{[^}]*border:\s*0/.test(css)
  && /\.cn-icon-btn\s*\{[^}]*background:\s*rgba\(255,255,255,\.22\)/.test(css)
  && /\.cn-lang-toggle\s*\{[^}]*border:\s*0/.test(css)
  && /\.cn-fab-btn\s*\{[^}]*background:\s*var\(--color-primary-gray-base/.test(css)
  && /\.cn-tool-btn\s*\{[^}]*background:\s*#f2f8fc/.test(css)
  && /\.cn-search-book-btn\s*\{[^}]*background:\s*#eaf5fc/.test(css));
ok('图片按容器自适应不撑破页面', /\.cn-content figure img[^}]*max-width:\s*100%[^}]*width:\s*auto/.test(css)
  && /\.cn-content\s+\.os-figure\s*,\s*\.cn-content figure\s*\{[^}]*display:\s*block/.test(css)
  && /\.cn-content \[data-type=\"media\"\] img/.test(css));
ok('所有按钮禁用浏览器默认选中，仅必要按钮支持长按提示', /user-select:\s*none/.test(css)
  && /-webkit-touch-callout:\s*none/.test(css)
  && /-webkit-tap-highlight-color:\s*transparent/.test(css)
  && /\.cn-tip/.test(css) && /data-tip-allow/.test(html) && /data-tip-allow/.test(readerJs)
  && /pointerdown/.test(app) && /showTip/.test(app));
ok('笔记为侧边停靠面板，正文与笔记同时可见', /cn-note-panel/.test(html)
  && /\.cn-note-panel\s*\{[^}]*position:\s*fixed/.test(css)
  && /\.cn-note-panel\.open\s*\{[^}]*transform:\s*translateX\(0\)/.test(css)
  && /body\.cn-note-open \.cn-main/.test(css)
  && /\.cn-note-head\s*\{[^}]*height:\s*3\.2rem/.test(css)
  && /\.cn-note-foot\s*\{[^}]*height:\s*3\.2rem/.test(css)
  && /\.cn-note-text\s*\{[^}]*flex:\s*1/.test(css)
  && !/cn-note-dialog|cn-modal/.test(html + css));
ok('笔记读取过滤 [object Object] 异常落盘', /normalizeNoteText/.test(read('src/modules/userdata.js'))
  && /normalizeNoteText\(v\)/.test(catalogJs)
  && !/escapeHtml\(cleanText\(v\.text\)/.test(catalogJs));
ok('收藏/重渲染不跳回搜索结果或段落', /scrollSemantic/.test(app)
  && /state\.langSwitch/.test(app) && /noteOpen/.test(app));

// 图片真实地址修复与悬浮放大
ok('图片地址统一到 OpenStax 当前归档 CDN', /IMAGE_ARCHIVE = '20260604\.144757'/.test(renderJs)
  && /normalizeImageSrc/.test(renderJs) && /enSrcs\[k\+\+\]/.test(renderJs));
ok('点击图片悬浮放大且不加灰度', /cn-lightbox/.test(html) && /\.cn-lightbox\s*\{[^}]*background:\s*transparent/.test(css) && /\.cn-lightbox-frame\s*\{[^}]*background:\s*rgba\(255,255,255,\.42\)/.test(css) && /\.cn-lightbox-caption\s*\{[^}]*background:\s*rgba\(255,255,255,\.78\)/.test(css)
  && /\.cn-lightbox-img\s*\{[^}]*background:\s*#fff/.test(css)
  && /\.cn-content img\s*\{\s*filter:\s*none/.test(css)
  && /openLightbox/.test(app) && /closeLightbox/.test(app)
  && /prepareFigure/.test(app) && /showFigureLightbox/.test(app)
  && /\.cn-lightbox\s*\{[^}]*justify-content:\s*center/.test(css));
ok('图片浮窗无背景高斯模糊，仅图框局部半透明', !/backdrop-filter:\s*blur/.test(css)
  && /\.cn-lightbox\s*\{[^}]*backdrop-filter:\s*none/.test(css)
  && /\.cn-lightbox\s*\{[^}]*background:\s*transparent/.test(css));
ok('figure 点击直接复用当前页已加载图片，慢图仅显示加载提示', /prepareFigureSync/.test(app)
  && /const local = prepareFigureSync\(/.test(app)
  && /cn-lightbox.loading/.test(css) && /cn-lightbox-loading/.test(html)
  && /classList\.add\('open', 'loading'\)/.test(app)
  && /classList\.remove\('loading'\)/.test(app));
ok('顶栏使用 OpenStax 官方 logo 且右下角按钮无描边', /cn-brand-logo/.test(html)
  && /\.cn-fab-btn\s*\{[^}]*border:\s*0/.test(css));
ok('页面工具条单行紧凑', /\.cn-page-head\s*\{[^}]*align-items:\s*center/.test(css)
  && /\.cn-page-links/.test(css) && /cn-page-links/.test(readerJs));

ok('figure 静态索引与章节页防 404', fs.existsSync('tools/build-figure-index.mjs')
  && fs.existsSync('data/i18n/figures/physics.json')
  && /resolveChapterRoute\(state\.book, state\.slug, state\.routes\)/.test(app)
  && /cn-crumb-chapter/.test(readerJs) && /chapterSlug/.test(catalogJs));

// 正文链接路由归一与图注回退
ok('正文链接归一为站内路由，章节与跨教材不 404', /resolvePageHref/.test(dataJs)
  && /resolvePageHref\(href, state\.book, state\.slug, state\.toc, state\.routes\)/.test(app)
  && /state\.routes/.test(app)
  && /\.xhtml/.test(dataJs)
  && /location\.hash = pageHref/.test(app));
ok('所有已译教材兼容层自动生成（导航/图索引/路由/搜索）',
  fs.existsSync('scripts/rebuild-compat.mjs')
  && /--all/.test(read('scripts/build-nav-i18n.mjs'))
  && /--all/.test(read('tools/build-figure-index.mjs'))
  && fs.existsSync('data/registry/routes.json')
  && Object.keys(nav.books).length >= 17
  && fs.existsSync('data/i18n/figures/introduction-behavioral-neuroscience.json')
  && fs.existsSync('data/search/introduction-behavioral-neuroscience.json')
  && Object.keys(nav.books).length >= JSON.parse(read('data/registry/books.json')).books.filter((b) => b.translated_pages > 0).length
  && JSON.parse(read('data/registry/routes.json'))['introduction-behavioral-neuroscience'].pages.includes('1-introduction'));
ok('译文 HTML 兼容层防溢出与破损标签', /localizeHtml/.test(renderJs)
  && /<\/p>|<\/li>/.test(renderJs)
  && /overflow-wrap:\s*anywhere/.test(css)
  && /\.cn-content img\[width\]/.test(css));
ok('图片浮窗图注优先当前语言且无图注时回退', /resolveImageCaption/.test(read('src/modules/figures.js'))
  && /resolveImageCaption\(fig, lang\)/.test(app)
  && /该图片暂无图注/.test(app));

ok('图片白色图层不透明，正文与浮窗内均不透出背景', /\.cn-content figure img[^}]*background:\s*#fff/.test(css)
  && /\.cn-lightbox-img\s*\{[^}]*background:\s*#fff/.test(css)
  && !/\.cn-lightbox-img\s*\{[^}]*background:\s*transparent/.test(css));

// 轻量 routes.json / 章容器 / 上下页兼容门禁
ok('routes.json 的 pages 为 slug 字符串数组且上下页兼容', (() => {
  const routes = JSON.parse(read('data/registry/routes.json'));
  return Array.isArray(routes.physics?.pages)
    && routes.physics.pages.every((p) => typeof p === 'string')
    && routes.physics.pages.includes('1-introduction')
    && /typeof p === 'string' \? \{ slug: p \} : p/.test(readerJs);
})());
ok('章容器路由与正文 href 兼容层不抛错', (() => {
  const d = read('src/modules/data.js');
  return /export function resolveChapterRoute/.test(d)
    && /typeof p === 'string' \? p : \(p\?\.slug \|\| ''\)/.test(d)
    && /resolveChapterRoute\(state\.book, state\.slug, state\.routes\)/.test(app)
    && /pages\.find\(\(p\) => p\.startsWith\(prefix \+ '-'\)\)/.test(d);
})());

// 右侧拖动滚条 + 首页科目快捷跳转 / 隐藏进度
ok('右侧半透明宽矩形拖动滚条', /cn-scrollbar/.test(html + scrollbarJs)
  && /cn-scrollbar-thumb/.test(html + scrollbarJs)
  && /setPointerCapture/.test(scrollbarJs)
  && /window\.scrollTo/.test(scrollbarJs)
  && /\.cn-scrollbar-thumb\s*\{[^}]*width:\s*22px/.test(css)
  && /\.cn-scrollbar-thumb\s*\{[^}]*background:\s*rgba\(/.test(css)
  && /bindScrollbar\(\)/.test(app));
ok('首页隐藏已翻译进度，点 ? 才显示', /cn-progress-panel/.test(catalogJs)
  && /hidden/.test(catalogJs)
  && /data-progress-toggle/.test(catalogJs)
  && /aria-label="\$\{zh \? '查看已翻译进度'/.test(catalogJs)
  && /data-progress-toggle/.test(app)
  && /removeAttribute\('hidden'\)/.test(app)
  && /\.cn-progress-panel\[hidden\]\s*\{[^}]*display:\s*none/.test(css));
ok('首页交错胶囊三行全宽自由横滑且点击滚到主页下方分组', /cn-subject-strip/.test(catalogJs)
  && /SUBJECT_ORDER/.test(catalogJs)
  && /SUBJECT_ANCHOR/.test(catalogJs)
  && /cn-subject-lane/.test(catalogJs)
  && /data-subject-jump/.test(catalogJs)
  && /cn-group-p0/.test(catalogJs) && /cn-group-other/.test(catalogJs) && /cn-group-pending/.test(catalogJs)
  && /\.cn-subject-pill\s*\{[^}]*border-radius:\s*999px/.test(css)
  && /\.cn-subject-pill\s*\{[^}]*font-size:\s*1\.4rem/.test(css)
  && /\.cn-subject-pages\s*\{[^}]*overflow-x:\s*auto/.test(css)
  && /scroll-snap-type:\s*none/.test(css)
  && /\.cn-subject-lane:nth-child\(2\)/.test(css)
  && /data-subject-jump/.test(app) && /scrollIntoView/.test(app)
  && /\.cn-nav-group\s*\{[^}]*scroll-margin-top/.test(css)
  && /\.cn-subject-pill\s*\{[^}]*font-size:\s*1\.2rem/.test(css));
ok('表格按 OpenStax REX 原站全宽网格与边框渲染', /\.cn-content \.cn-block table\s*\{[^}]*width:\s*100%/.test(css)
  && /border-collapse:\s*collapse/.test(css)
  && /table thead > tr > th[^}]*border:\s*\.2rem solid #ddd/.test(css)
  && /table tbody > tr > td[^}]*border:\s*\.1rem solid #ddd/.test(css)
  && /\.os-table-title/.test(css));
ok('MathML/LaTeX 公式由 MathJax 排版且中文缺式自动补齐', /MathJax/.test(html) && /typesetMath/.test(app)
  && fs.existsSync('src/vendor/mathjax/tex-mml-chtml.js')
  && /<math\\b/.test(renderJs) && /enMath/.test(renderJs));
