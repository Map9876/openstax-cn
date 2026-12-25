import { createI18n } from './i18n.js';
import { loadJson, parseRoute, getLayers, bookTitle, tocPath, pagePath, translationPath, mergePageTranslations, cleanText } from '../modules/data.js';
import { renderHome, renderChapterOrBook, renderDrawer, renderSiteDirectory } from '../modules/catalog.js';
import { renderPage } from '../modules/reader.js';
import { updateToggle, bindUi } from '../modules/ui.js';
import { searchBook, renderSearchResults, highlightBlock } from '../modules/search.js';
import { iconSearch } from '../modules/icons.js';

const submitBtn = document.querySelector('.cn-search-submit');
if (submitBtn) submitBtn.innerHTML = iconSearch('搜索');

const state = { registry: null, catalog: null, nav: null, book: null, slug: null, query: '', block: '', toc: null, page: null, ui: null, view: null, search: null };
const $ = (s) => document.querySelector(s);
const main = $('#cn-main');
const drawer = $('#cn-drawer');
const mask = $('#cn-drawer-mask');
const dom = { books: $('#cn-drawer-books'), toc: $('#cn-drawer-toc') };
const searchInput = $('#cn-search-input');

const i18n = createI18n({
  getBlocks: () => [...document.querySelectorAll('.cn-block')],
  onLangChange: (lang) => {
    document.documentElement.lang = lang === 'zh' ? 'zh-CN' : 'en';
    render();
  }
});

async function loadRoute() {
  const route = parseRoute();
  state.book = route.book;
  state.slug = route.slug;
  state.query = route.query;
  state.block = route.block;
  main.innerHTML = '<div class="cn-content-wrap">加载中…</div>';
  // 带 block 参数的是搜索结果中的定位跳转；其它带 q 的路由进入搜索结果页
  // 搜索页内部 hash 变化不重新触发搜索，避免搜索结果被覆盖
  if (state.query && !state.block && state.view !== 'search') return renderSearchView();
  if (state.view === 'search') {
    if (state.query && !state.block) return renderSearchView();
    state.view = null;
    state.search = null;
  }
  if (state.book === 'site') {
    state.toc = null; state.page = null; state.view = 'site';
    main.innerHTML = renderSiteDirectory(state.catalog, state.registry, i18n.getLang(), state.nav);
    $('#cn-book-title').textContent = i18n.getLang() === 'zh' ? '全站目录' : 'Site Directory';
    renderDrawerView();
    return;
  }
  if (!state.book) return renderHomeView();
  const layers = getLayers(state.registry);
  try {
    state.toc = await loadJson(tocPath(layers, state.book));
    state.page = state.slug ? await loadJson(pagePath(layers, state.book, state.slug)) : null;
    if (state.page) {
      const translation = await loadJson(translationPath(layers, state.book, state.slug));
      mergePageTranslations(state.page, translation);
    }
  } catch (e) {
    state.toc = null; state.page = null;
    main.innerHTML = `<div class="cn-content-wrap"><h2>未找到内容</h2><p>${e.message}</p></div>`;
    return;
  }
  render();
  renderDrawerView();
}

function renderHomeView() {
  state.view = 'home'; state.toc = null; state.page = null;
  main.innerHTML = renderHome(state.registry, state.ui, i18n.getLang(), state.catalog, state.nav);
  $('#cn-book-title').textContent = 'OpenStax-cn';
  renderDrawerView();
}

function render() {
  const lang = i18n.getLang();
  document.documentElement.lang = lang === 'zh' ? 'zh-CN' : 'en';
  updateToggle(document, lang);
  document.title = state.view === 'search'
    ? (lang === 'zh' ? '搜索 · OpenStax-cn' : 'Search · OpenStax-cn')
    : 'OpenStax-cn · 开放教材中文化';
  searchInput.placeholder = lang === 'zh' ? (state.book ? '在此科目搜索关键词' : '搜索关键词') : (state.book ? 'Search in this book' : 'Search');
  if (state.view === 'search') {
    main.innerHTML = renderSearchResults(state.search || { book: state.book || '', query: state.query, hits: [], lang, registry: state.registry });
    return;
  }
  state.search = null;
  if (!state.book) return renderHomeView();
  const b = state.registry.books.find((x) => x.slug === state.book);
  $('#cn-book-title').textContent = b ? bookTitle(b, lang) : state.book;
  if (!state.page) {
    main.innerHTML = renderChapterOrBook(state.toc, state.registry, state.book, state.ui, lang, state.nav);
    return;
  }
  main.innerHTML = renderPage({
    page: state.page, toc: state.toc, slug: state.slug,
    registry: state.registry, book: state.book, ui: state.ui, lang, nav: state.nav
  });
  if (state.block) applySearchHighlight(state.query, state.block);
}

function applySearchHighlight(query, blockId) {
  const terms = [...new Set(String(query || '').trim().toLowerCase().split(/\s+/).filter(Boolean))];
  const el = document.querySelector(`[data-block-id="${CSS.escape(blockId)}"]`);
  if (!el) return;
  highlightBlock(el, terms);
  el.classList.add('cn-search-target');
  el.scrollIntoView({ block: 'center', behavior: 'instant' });
  setTimeout(() => el.classList.remove('cn-search-target'), 2200);
}

async function renderSearchView() {
  state.view = 'search';
  const lang = i18n.getLang();
  const book = state.book || '';
  main.innerHTML = `<div class="cn-search-wrap"><div class="cn-search-head"><h2>${lang === 'zh' ? '正在搜索' : 'Searching'}…</h2><button type="button" class="cn-search-close" data-search-close>${lang === 'zh' ? '关闭' : 'Close'}</button></div><p class="cn-meta">${bookTitle(state.registry.books.find((x) => x.slug === book), lang)} · “${cleanText(state.query)}”</p></div>`;
  renderDrawerView();
  try {
    const hits = await searchBook(book, state.query, {
      onProgress: (n, total) => {
        if (state.view !== 'search') return;
        const p = main.querySelector('.cn-meta');
        if (p) p.textContent = `${lang === 'zh' ? '已扫描' : 'Scanned'} ${n} / ${total} ${lang === 'zh' ? '页' : 'pages'}…`;
      }
    });
    if (state.view !== 'search' || state.query !== parseRoute().query) return;
    state.search = { book, query: state.query, hits, lang, registry: state.registry };
    render();
  } catch (e) {
    state.search = { book, query: state.query, hits: [], lang, registry: state.registry };
    render();
  }
}

function renderDrawerView() {
  renderDrawer(dom, {
    registry: state.registry, toc: state.toc, book: state.book, slug: state.slug,
    ui: state.ui, lang: i18n.getLang(), nav: state.nav
  });
}

function openSearch(book, query) {
  const scope = book || state.book || '';
  const q = String(query || '').trim();
  if (!q) {
    searchInput.value = '';
    searchInput.focus();
    return;
  }
  searchInput.value = q;
  location.hash = `#${scope}?q=${encodeURIComponent(q)}`;
}

bindUi({
  drawer, mask,
  langButtons: document.querySelectorAll('.cn-lang-toggle button'),
  onLangChange: (lang) => i18n.setLang(lang)
});

document.getElementById('cn-search-form').addEventListener('submit', (e) => {
  e.preventDefault();
  openSearch(state.book || '', searchInput.value);
});

document.addEventListener('click', (e) => {
  const btn = e.target.closest('[data-search-book]');
  if (btn) {
    const scope = btn.dataset.searchBook;
    const q = state.book === scope ? searchInput.value : '';
    if (q) openSearch(scope, q);
    else {
      drawer.classList.remove('open');
      mask.classList.remove('open');
      searchInput.value = '';
      searchInput.placeholder = i18n.getLang() === 'zh' ? '在此科目搜索关键词' : 'Search in this book';
      searchInput.focus();
    }
    return;
  }
  if (e.target.closest('[data-search-close]')) {
    searchInput.value = '';
    location.hash = state.book ? `#${state.book}` : '#';
  }
});

window.addEventListener('hashchange', () => {
  window.scrollTo(0, 0);
  loadRoute();
});

(async () => {
  state.registry = await loadJson('data/registry/books.json');
  try { state.catalog = await loadJson('data/registry/site-catalog.json'); } catch { state.catalog = null; }
  try { state.nav = await loadJson('data/i18n/nav.zh.json'); } catch { state.nav = null; }
  state.ui = await loadJson('data/i18n/ui.json');
  await loadRoute();
})();
