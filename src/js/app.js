import { createI18n } from './i18n.js';
import { loadJson, parseRoute, getLayers, bookTitle, tocPath, pagePath, translationPath, mergePageTranslations } from '../modules/data.js';
import { renderHome, renderChapterOrBook, renderDrawer, renderSiteDirectory } from '../modules/catalog.js';
import { renderPage } from '../modules/reader.js';
import { updateToggle, bindUi } from '../modules/ui.js';

const state = { registry: null, catalog: null, book: null, slug: null, toc: null, page: null, ui: null };
const $ = (s) => document.querySelector(s);
const main = $('#cn-main');
const drawer = $('#cn-drawer');
const mask = $('#cn-drawer-mask');
const dom = { books: $('#cn-drawer-books'), toc: $('#cn-drawer-toc') };

const i18n = createI18n({
  getBlocks: () => [...document.querySelectorAll('.cn-block')],
  onLangChange: (lang) => {
    document.documentElement.lang = lang === 'zh' ? 'zh-CN' : 'en';
    render();
  }
});

async function loadRoute() {
  const { book, slug } = parseRoute();
  state.book = book;
  state.slug = slug;
  main.innerHTML = '<div class="cn-content-wrap">加载中…</div>';
  if (book === 'site') {
    main.innerHTML = renderSiteDirectory(state.catalog, state.registry, i18n.getLang());
    $('#cn-book-title').textContent = i18n.getLang() === 'zh' ? '全站目录' : 'Site Directory';
    renderDrawerView();
    return;
  }
  if (!book) return renderHomeView();
  const layers = getLayers(state.registry);
  try {
    state.toc = await loadJson(tocPath(layers, book));
    state.page = slug ? await loadJson(pagePath(layers, book, slug)) : null;
    if (state.page) {
      const translation = await loadJson(translationPath(layers, book, slug));
      mergePageTranslations(state.page, translation);
    }
  } catch (e) {
    main.innerHTML = `<div class="cn-content-wrap"><h2>未找到内容</h2><p>${e.message}</p></div>`;
    return;
  }
  render();
  renderDrawerView();
}

function renderHomeView() {
  main.innerHTML = renderHome(state.registry, state.ui, i18n.getLang(), state.catalog);
  $('#cn-book-title').textContent = 'OpenStax-cn';
  renderDrawerView();
}

function render() {
  const lang = i18n.getLang();
  document.documentElement.lang = lang === 'zh' ? 'zh-CN' : 'en';
  updateToggle(document, lang);
  if (!state.book) return renderHomeView();
  const b = state.registry.books.find((x) => x.slug === state.book);
  $('#cn-book-title').textContent = b ? bookTitle(b, lang) : state.book;
  if (!state.page) {
    main.innerHTML = renderChapterOrBook(state.toc, state.registry, state.book, state.ui, lang);
    return;
  }
  main.innerHTML = renderPage({
    page: state.page, toc: state.toc, slug: state.slug,
    registry: state.registry, book: state.book, ui: state.ui, lang
  });
}

function renderDrawerView() {
  renderDrawer(dom, {
    registry: state.registry, toc: state.toc, book: state.book, slug: state.slug,
    ui: state.ui, lang: i18n.getLang()
  });
}

bindUi({
  drawer, mask,
  langButtons: document.querySelectorAll('.cn-lang-toggle button'),
  onLangChange: (lang) => i18n.setLang(lang)
});
window.addEventListener('hashchange', () => { window.scrollTo(0, 0); loadRoute(); });

(async () => {
  state.registry = await loadJson('data/registry/books.json');
  try { state.catalog = await loadJson('data/registry/site-catalog.json'); } catch { state.catalog = null; }
  state.ui = await loadJson('data/i18n/ui.json');
  await loadRoute();
})();
