import { createI18n } from './i18n.js';
import { loadJson, parseRoute, getLayers, bookTitle, tocPath, pagePath, translationPath, mergePageTranslations, cleanText, resolvePageHref, resolveChapterRoute } from '../modules/data.js';
import { renderHome, renderChapterOrBook, renderDrawer, renderSiteDirectory } from '../modules/catalog.js';
import { renderPage } from '../modules/reader.js';
import { updateToggle, bindUi } from '../modules/ui.js';
import { searchBook, renderSearchResults, highlightBlock, preloadIndex } from '../modules/search.js';
import { iconSearch, iconBook, iconStar, iconNote } from '../modules/icons.js';
import { saveNote, getNote, toggleFavorite, isFavorite } from '../modules/userdata.js';
import { prepareFigureSync, prepareFigure, showFigureLightbox, resolveImageCaption, figureEntryById } from '../modules/figures.js';
import { bindScrollbar } from '../modules/scrollbar.js';
import { typesetMath } from '../modules/math.js';

const state = { registry: null, catalog: null, nav: null, book: null, slug: null, query: '', block: '', fig: '', toc: null, page: null, ui: null, view: null, search: null, routes: null };
const $ = (s) => document.querySelector(s);
const main = $('#cn-main');
const drawer = $('#cn-drawer');
const mask = $('#cn-drawer-mask');
const dom = { books: $('#cn-drawer-books'), toc: $('#cn-drawer-toc'), notes: $('#cn-drawer-notes'), favorites: $('#cn-drawer-favorites') };
const searchInput = $('#cn-search-input');
const overlay = $('#cn-search-overlay');
const hint = $('#cn-search-hint');
const searchForm = $('#cn-search-form');
const notePanel = $('#cn-note-panel');
const noteText = $('#cn-note-text');
const lightbox = $('#cn-lightbox');
const lightboxImg = $('#cn-lightbox-img');
const lightboxCaption = $('#cn-lightbox-caption');
// 抽屉以布局视口为基准；搜索浮窗固定在顶栏下方，不随输入法上下移动
function syncViewport() {
  const vv = window.visualViewport;
  const top = vv ? vv.offsetTop : 0;
  for (const el of [drawer, mask]) {
    if (el) el.style.top = `${top}px`;
  }
}
// 长按提示：仅需要解释的操作按钮，气泡固定出现在顶栏正下方，不挡原按钮与圆按钮
const TIP_SELECTOR = '[data-tip-allow]';
const tipEl = document.createElement('div');
tipEl.className = 'cn-tip';
tipEl.setAttribute('role', 'tooltip');
document.body.appendChild(tipEl);
let tipTimer = 0;
let tipTarget = null;
let tipStartX = 0;
let tipStartY = 0;
function clearTip() {
  clearTimeout(tipTimer);
  tipTimer = 0;
  tipTarget = null;
  tipEl.classList.remove('show');
}
function showTip(target) {
  const label = target.dataset.tip || target.getAttribute('aria-label') || target.title;
  if (!label) return;
  const r = target.getBoundingClientRect();
  tipEl.textContent = label;
  tipEl.classList.remove('show');
  // 先显示再取真实宽度，转为多行气泡，避免超长文案被裁切
  tipEl.style.left = '0px';
  tipEl.style.top = '0px';
  tipEl.classList.add('show');
  const vv = window.visualViewport;
  const vw = vv ? vv.width : window.innerWidth;
  const leftLimit = vv ? vv.offsetLeft + vw : window.innerWidth;
  const w = tipEl.offsetWidth || 80;
  const h = tipEl.offsetHeight || 30;
  const header = document.querySelector('.cn-header');
  const top = (header ? header.getBoundingClientRect().bottom : 56) + 4;
  const left = Math.max(8, Math.min(leftLimit - w - 8, r.left + r.width / 2 - w / 2));
  tipEl.style.left = `${left}px`;
  tipEl.style.top = `${Math.min(top, (vv ? vv.offsetTop + vv.height : window.innerHeight) - h - 8)}px`;
}
document.addEventListener('pointerdown', (e) => {
  const target = e.target.closest(TIP_SELECTOR);
  if (!target) { clearTip(); return; }
  tipStartX = e.clientX;
  tipStartY = e.clientY;
  // 不 preventDefault，避免吞掉 click、滚动与键盘焦点
  clearTip();
  tipTarget = target;
  tipTimer = setTimeout(() => { if (tipTarget === target) showTip(target); }, 320);
}, { passive: true });
document.addEventListener('pointerup', clearTip);
document.addEventListener('pointercancel', clearTip);
document.addEventListener('pointermove', (e) => {
  if (tipTarget && Math.hypot(e.clientX - tipStartX, e.clientY - tipStartY) > 12) clearTip();
}, { passive: true });
document.addEventListener('pointerleave', clearTip);
window.addEventListener('blur', clearTip);
document.addEventListener('scroll', clearTip, { passive: true });
document.addEventListener('scroll', (e) => {
  const pages = e.target?.classList?.contains('cn-subject-pages') ? e.target : null;
  if (!pages) return;
  const idx = Math.round(pages.scrollLeft / Math.max(1, pages.clientWidth));
  const dots = pages.parentElement.querySelectorAll('.cn-subject-dot');
  dots.forEach((d, i) => d.classList.toggle('active', i === idx));
}, { passive: true, capture: true });

document.addEventListener('click', (e) => {
  const dot = e.target.closest('.cn-subject-dot');
  if (dot) {
    const pages = dot.closest('.cn-subject-strip')?.querySelector('.cn-subject-pages');
    if (pages) pages.scrollTo({ left: Number(dot.dataset.subjectPage || 0) * pages.clientWidth, behavior: 'smooth' });
    return;
  }
  const jump = e.target.closest('[data-subject-jump]');
  if (jump) {
    const target = document.getElementById(jump.getAttribute('href')?.slice(1) || '');
    if (target) {
      e.preventDefault();
      target.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
    return;
  }
  const toggle = e.target.closest('[data-progress-toggle]');
  if (!toggle) return;
  const panel = document.getElementById('cn-progress-panel');
  if (!panel) return;
  const open = panel.hasAttribute('hidden');
  if (open) panel.removeAttribute('hidden'); else panel.setAttribute('hidden', '');
  toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
  document.dispatchEvent(new Event('cn:content-change'));
});

document.addEventListener('contextmenu', (e) => {
  if (e.target.closest('button, a, [role="button"]')) e.preventDefault();
});

window.addEventListener('resize', syncViewport);
window.visualViewport?.addEventListener('resize', syncViewport);
window.visualViewport?.addEventListener('scroll', syncViewport);
syncViewport();
let scopeBook = '';
let noteKey = null;
let uiApi = null;

$('#cn-search-icon').innerHTML = iconSearch('搜索');
$('#cn-search-open').innerHTML = iconSearch('搜索');
$('#cn-books-btn').innerHTML = iconBook('教材列表');
$('#cn-fab-menu').textContent = '☰';
$('#cn-fab-note').innerHTML = iconNote('笔记');
$('#cn-fab-fav').innerHTML = iconStar(false, '收藏');

const i18n = createI18n({
  getBlocks: () => [...document.querySelectorAll('.cn-block')],
  onLangChange: (lang) => {
    document.documentElement.lang = lang === 'zh' ? 'zh-CN' : 'en';
    updateSearchText(lang);
    updateButtonTips(lang);
    state.langSwitch = true;
    render();
    state.langSwitch = false;
  }
});

function defaultScope() {
  const saved = sessionStorage.getItem('cn-search-scope');
  const books = state.registry?.books || [];
  if (saved && books.some((x) => x.slug === saved && x.translated_pages)) return saved;
  return books.find((x) => x.slug === 'biology-2e' && x.translated_pages)?.slug
    || books.find((x) => x.translated_pages)?.slug || '';
}

function currentScope() {
  const books = state.registry?.books || [];
  const target = scopeBook || state.book || defaultScope();
  return books.find((x) => x.slug === target)?.slug || defaultScope();
}

function updateButtonTips(lang) {
  const zh = lang === 'zh';
  // 只有带 data-tip-allow 的操作按钮才解释；logo、中/EN、目录、搜索等一眼可见的入口不加长按解释
  const tips = {
    '#cn-fab-fav': zh ? (isFavorite(state.book, state.slug) ? '取消收藏' : '收藏此页') : (isFavorite(state.book, state.slug) ? 'Remove bookmark' : 'Bookmark'),
    '#cn-fab-note': zh ? '笔记' : 'Notes',
    '#cn-note-save': zh ? '保存笔记' : 'Save note',
    '[data-fav-toggle]': zh ? '收藏此页' : 'Bookmark',
    '[data-note-open]': zh ? '写笔记' : 'Take notes'
  };
  for (const [sel, tip] of Object.entries(tips)) {
    for (const el of document.querySelectorAll(sel)) {
      el.dataset.tip = tip;
      el.setAttribute('data-tip-allow', '');
      if (el.tagName === 'BUTTON') el.title = tip;
    }
  }
}

function updateSearchText(lang) {
  const zh = lang === 'zh';
  const scope = currentScope();
  searchInput.placeholder = zh ? '在此科目搜索关键词' : 'Search in this book';
  searchForm.querySelector('.cn-search-float-submit').textContent = zh ? '搜索' : 'Search';
  hint.textContent = zh ? `搜索范围：${bookTitle(state.registry?.books?.find((x) => x.slug === scope), lang) || scope}` : `Scope: ${scope}`;
}

function openSearchOverlay(book = '', query = '') {
  // 每次打开都重置搜索状态，避免残留上一次关键词/结果
  scopeBook = book || state.book || defaultScope();
  searchInput.value = query || '';
  updateSearchText(i18n.getLang());
  overlay.classList.add('open');
  overlay.setAttribute('aria-hidden', 'false');
  setTimeout(() => { searchInput.focus(); searchInput.select(); }, 30);
}

function closeSearchOverlay() {
  overlay.classList.remove('open');
  overlay.setAttribute('aria-hidden', 'true');
}

function renderDrawerView() {
  renderDrawer(dom, {
    registry: state.registry, toc: state.toc, book: state.book, slug: state.slug,
    ui: state.ui, lang: i18n.getLang(), nav: state.nav
  });
}

function updateFloatingButtons() {
  const fav = state.book && state.slug && isFavorite(state.book, state.slug);
  const favBtn = $('#cn-fab-fav');
  favBtn.innerHTML = iconStar(!!fav, '收藏');
  favBtn.classList.toggle('active', !!fav);
  const noteBtn = $('#cn-fab-note');
  noteBtn.innerHTML = iconNote('笔记');
  noteBtn.classList.toggle('active', !!(state.book && state.slug && getNote(state.book, state.slug)));
}

async function loadRoute() {
  const route = parseRoute();
  state.book = route.book;
  state.slug = route.slug;
  state.query = route.query;
  state.block = route.block;
  state.fig = route.fig;
  main.innerHTML = '<div class="cn-content-wrap">加载中…</div>';
  if (state.query && !state.block && state.view !== 'search') return renderSearchView();
  if (state.view === 'search') {
    if (state.query && !state.block) return renderSearchView();
    state.view = null;
    state.search = null;
  }
  if (state.book === 'site') {
    state.toc = null; state.page = null; state.view = 'site';
    main.innerHTML = renderSiteDirectory(state.catalog, state.registry, i18n.getLang(), state.nav);
    document.dispatchEvent(new Event('cn:content-change'));
    renderDrawerView();
    updateFloatingButtons();
    return;
  }
  if (!state.book) return renderHomeView();
  const layers = getLayers(state.registry);
  try {
    state.routes ||= await loadJson('data/registry/routes.json');
    state.toc = state.routes[state.book] || await loadJson(tocPath(layers, state.book));
  }
  catch (e) {
    state.toc = null; state.page = null;
    main.innerHTML = `<div class="cn-content-wrap"><h2>未找到内容</h2><p>${cleanText(e.message)}</p></div>`;
    document.dispatchEvent(new Event('cn:content-change'));
    return;
  }
  // 章节锚点（如 #physics/1-what-is-physics）是 TOC 的章容器，不是页面 JSON；
  // 自动定位到该章导言页，避免 404 与空上下页按钮。
  if (state.slug) {
    const intro = resolveChapterRoute(state.book, state.slug, state.routes);
    if (intro && intro !== state.slug) {
      state.slug = intro;
      location.hash = `#${state.book}/${intro}${state.query ? '?' + state.query : ''}`;
      return;
    }
  }
  if (state.slug) {
    try {
      state.page = await loadJson(pagePath(layers, state.book, state.slug));
      const translation = await loadJson(translationPath(layers, state.book, state.slug));
      mergePageTranslations(state.page, translation);
    } catch (e) {
      state.page = null;
      main.innerHTML = `<div class="cn-content-wrap"><h2>未找到内容</h2><p>${cleanText(e.message)}</p></div>`;
      return;
    }
  } else state.page = null;
  render();
  renderDrawerView();
  preloadAdjacentPages();
}

// 当前页渲染后后台静默预取下一页 + 下两页，翻页时直接命中浏览器缓存
function preloadAdjacentPages() {
  if (!state.book || !state.page || !state.toc) return;
  const layers = getLayers(state.registry);
  const pages = (state.toc.pages || []).map((p) => typeof p === 'string' ? p : p.slug);
  const idx = pages.indexOf(state.slug);
  if (idx < 0) return;
  for (const nextSlug of pages.slice(idx + 1, idx + 4)) {
    fetch(pagePath(layers, state.book, nextSlug), { priority: 'low' }).catch(() => {});
    fetch(translationPath(layers, state.book, nextSlug), { priority: 'low' }).catch(() => {});
  }
}

function renderHomeView() {
  state.view = 'home'; state.toc = null; state.page = null;
  main.innerHTML = renderHome(state.registry, state.ui, i18n.getLang(), state.catalog, state.nav);
  document.dispatchEvent(new Event('cn:content-change'));
  renderDrawerView();
  updateFloatingButtons();
}

function render() {
  const lang = i18n.getLang();
  const scrollY = window.scrollY;
  const noteOpen = notePanel.classList.contains('open');
  const scrollSemantic = state.langSwitch ? 'lang'
    : (state.view === 'search' || state.block) ? 'anchor'
    : (state.view || 'route');
  document.documentElement.lang = lang === 'zh' ? 'zh-CN' : 'en';
  updateToggle(document, lang);
  updateSearchText(lang);
  updateButtonTips(lang);
  document.title = state.view === 'search'
    ? (lang === 'zh' ? '搜索 · OpenStax-cn' : 'Search · OpenStax-cn')
    : 'OpenStax-cn · 开放教材中文化';
  if (state.view === 'search') {
    main.innerHTML = renderSearchResults(state.search || { book: state.book || '', query: state.query, hits: [], lang, registry: state.registry });
    document.dispatchEvent(new Event('cn:content-change'));
    window.scrollTo({ top: scrollY, behavior: 'instant' });
    return;
  }
  state.search = null;
  if (!state.book) return renderHomeView();
  const b = state.registry.books.find((x) => x.slug === state.book);
  if (!state.page) {
    main.innerHTML = renderChapterOrBook(state.toc, state.registry, state.book, state.ui, lang, state.nav);
    document.dispatchEvent(new Event('cn:content-change'));
    updateFloatingButtons();
    if (scrollSemantic === 'route') window.scrollTo({ top: scrollY, behavior: 'instant' });
    return;
  }
  main.innerHTML = renderPage({
    page: state.page, toc: state.toc, slug: state.slug,
    registry: state.registry, book: state.book, ui: state.ui, lang, nav: state.nav
  });
  typesetMath(main);
  document.dispatchEvent(new Event('cn:content-change'));
  updateFloatingButtons();
  if (state.fig && scrollSemantic === 'route') {
    const entry = figureEntryById(state.book, state.fig, state.slug);
    if (entry) showFigureLightbox(lightbox, entry, lang);
  }
  if (state.block && scrollSemantic === 'anchor' && !noteOpen) applySearchHighlight(state.query, state.block);
  else window.scrollTo({ top: scrollY, behavior: 'instant' });
}

function applySearchHighlight(query, blockId) {
  const terms = [...new Set(String(query || '').trim().toLowerCase().split(/\s+/).filter(Boolean))];
  const el = document.querySelector(`[data-block-id="${CSS.escape(blockId)}"]`);
  if (!el) return;
  highlightBlock(el, terms);
  el.classList.add('cn-search-target');
  const top = el.getBoundingClientRect().top + window.scrollY - window.innerHeight * 0.25;
  window.scrollTo({ top: Math.max(0, top), behavior: 'instant' });
  setTimeout(() => el.classList.remove('cn-search-target'), 2200);
}

async function renderSearchView() {
  state.view = 'search';
  const lang = i18n.getLang();
  const book = state.book || defaultScope();
  main.innerHTML = `<div class="cn-search-wrap"><div class="cn-search-head"><h2>${lang === 'zh' ? '正在搜索' : 'Searching'}…</h2></div><p class="cn-meta">${bookTitle(state.registry.books.find((x) => x.slug === book), lang)} · “${cleanText(state.query)}”</p></div>`;
  document.dispatchEvent(new Event('cn:content-change'));
  renderDrawerView();
  try {
    const hits = await searchBook(book, state.query);
    if (state.view !== 'search' || state.query !== parseRoute().query) return;
    state.search = { book, query: state.query, hits, lang, registry: state.registry };
    render();
  } catch {
    state.search = { book, query: state.query, hits: [], lang, registry: state.registry };
    render();
  }
}

function openSearch(book, query) {
  const scope = book || currentScope();
  sessionStorage.setItem('cn-search-scope', scope);
  const q = String(query || '').trim();
  if (!q) {
    searchInput.value = '';
    searchInput.focus();
    return;
  }
  scopeBook = scope;
  closeSearchOverlay();
  searchInput.value = q;
  location.hash = `#${scope}?q=${encodeURIComponent(q)}`;
}

function openNoteDialog(key) {
  if (!key) return;
  noteKey = key;
  const [book, slug] = key.split('/');
  const title = state.nav?.books?.[book]?.pages?.[slug] || slug;
  $('#cn-note-title').textContent = `${title} · ${i18n.getLang() === 'zh' ? '笔记' : 'Note'}`;
  noteText.value = getNote(book, slug);
  $('#cn-note-status').textContent = '';
  notePanel.classList.add('open');
  notePanel.setAttribute('aria-hidden', 'false');
  document.body.classList.add('cn-note-open');
  setTimeout(() => noteText.focus({ preventScroll: true }), 30);
}
function closeNoteDialog() {
  notePanel.classList.remove('open');
  notePanel.setAttribute('aria-hidden', 'true');
  document.body.classList.remove('cn-note-open');
  noteKey = null;
  updateFloatingButtons();
}
function saveCurrentNote() {
  if (!noteKey) return;
  const [book, slug] = noteKey.split('/');
  saveNote(book, slug, noteText.value);
  $('#cn-note-status').textContent = i18n.getLang() === 'zh' ? '已自动保存' : 'Saved';
  renderDrawerView();
}

const scrollbar = bindScrollbar();

uiApi = bindUi({
  drawer, mask,
  langButtons: document.querySelectorAll('.cn-lang-toggle button'),
  onLangChange: (lang) => i18n.setLang(lang)
});

$('#cn-search-open').addEventListener('click', () => openSearchOverlay(state.book || ''));
searchForm.addEventListener('submit', (e) => {
  e.preventDefault();
  openSearch(currentScope(), searchInput.value);
});
overlay.addEventListener('click', (e) => { if (e.target === overlay) closeSearchOverlay(); });
$('#cn-fab-menu').addEventListener('click', () => uiApi.openDrawer('toc'));
$('#cn-fab-note').addEventListener('click', () => {
  if (state.book && state.slug) openNoteDialog(`${state.book}/${state.slug}`);
  else uiApi.openDrawer('notes');
});
$('#cn-fab-fav').addEventListener('click', () => {
  if (state.book && state.slug) {
    toggleFavorite(state.book, state.slug);
    render();
  } else uiApi.openDrawer('favorites');
});
function openLightbox(img) {
  if (!img) return;
  const fig = img.closest('figure, .os-figure, .cn-block');
  const lang = i18n.getLang();
  lightboxCaption.textContent = resolveImageCaption(fig, lang)
    || (lang === 'zh' ? '该图片暂无图注' : 'No caption available');
  const src = img.currentSrc || img.src;
  lightboxImg.alt = img.alt || '';
  lightbox.classList.add('open', 'loading');
  lightbox.setAttribute('aria-hidden', 'false');
  if (lightboxImg.src === src && lightboxImg.complete && lightboxImg.naturalWidth) {
    lightbox.classList.remove('loading');
    return;
  }
  let done = false;
  const finish = () => {
    if (done) return;
    done = true;
    lightboxImg.removeEventListener('load', finish);
    lightboxImg.removeEventListener('error', finish);
    lightbox.classList.remove('loading');
  };
  lightboxImg.addEventListener('load', finish);
  lightboxImg.addEventListener('error', finish);
  lightboxImg.src = src;
  if (lightboxImg.complete) finish();
}
function closeLightbox() {
  lightbox.classList.remove('open', 'loading');
  lightbox.setAttribute('aria-hidden', 'true');
  lightboxImg.removeAttribute('src');
  lightboxCaption.textContent = '';
}
$('#cn-lightbox-close').addEventListener('click', closeLightbox);
lightbox.addEventListener('click', (e) => { if (e.target === lightbox || e.target === lightboxImg || e.target === lightboxCaption) closeLightbox(); });
document.addEventListener('click', (e) => {
  if (lightbox.classList.contains('open')) return;
  const link = e.target.closest('.cn-content a[href]');
  if (link) {
    const href = link.getAttribute('href') || '';
    const pageHref = resolvePageHref(href, state.book, state.slug, state.toc, state.routes);
    if (pageHref) {
      e.preventDefault();
      e.stopImmediatePropagation();
      if (pageHref.startsWith('?')) {
        const local = prepareFigureSync(state.book, link, state.slug);
        if (local) {
          const cap = local.captionEn || resolveImageCaption(link.closest('figure, .os-figure, .cn-block'), i18n.getLang());
          showFigureLightbox(lightbox, { ...local, captionZh: cap, captionEn: cap }, i18n.getLang());
        } else {
          prepareFigure(state.book, link, state.slug)
            .then((res) => { if (res) showFigureLightbox(lightbox, res, i18n.getLang()); })
            .catch(() => {});
        }
        return;
      }
      location.hash = pageHref;
      return;
    }
    if (href.includes('#')) {
      const isFigure = /autogenerated-content|figure|table|data-fig-ref/i.test(link.className + ' ' + (link.getAttribute('aria-label') || '') + ' ' + (link.hasAttribute('data-fig-ref') ? 'data-fig-ref' : ''));
      e.preventDefault();
      e.stopImmediatePropagation();
      if (isFigure) {
        // 当前页的 figure 已在 DOM 中，直接复用已加载图片，零请求零等待
        const local = prepareFigureSync(state.book, link, state.slug);
        if (local) {
          const cap = local.captionEn || resolveImageCaption(link.closest('figure, .os-figure, .cn-block'), i18n.getLang());
          showFigureLightbox(lightbox, { ...local, captionZh: cap, captionEn: cap }, i18n.getLang());
        } else {
          prepareFigure(state.book, link, state.slug)
            .then((res) => { if (res) showFigureLightbox(lightbox, res, i18n.getLang()); })
            .catch(() => {});
        }
      }
      return;
    }
  }
  const img = e.target.closest('.cn-content img, .image-button-wrapper img');
  if (img) { e.preventDefault(); openLightbox(img); }
});

$('#cn-note-close').addEventListener('click', closeNoteDialog);
$('#cn-note-save').addEventListener('click', closeNoteDialog);
noteText.addEventListener('input', saveCurrentNote);

document.addEventListener('click', (e) => {
  const searchBtn = e.target.closest('[data-search-book]');
  if (searchBtn) {
    const scope = searchBtn.dataset.searchBook;
    const q = currentScope() === scope ? searchInput.value : '';
    if (q) openSearch(scope, q);
    else {
      drawer.classList.remove('open');
      mask.classList.remove('open');
      openSearchOverlay(scope, '');
    }
    return;
  }
  const noteBtn = e.target.closest('[data-note-open]');
  if (noteBtn) { openNoteDialog(noteBtn.dataset.noteOpen); return; }
  const favBtn = e.target.closest('[data-fav-toggle]');
  if (favBtn) { toggleFavorite(...favBtn.dataset.favToggle.split('/')); render(); return; }
  const delNote = e.target.closest('[data-del-note]');
  if (delNote) {
    const [b, s] = delNote.dataset.delNote.split('/');
    saveNote(b, s, '');
    renderDrawerView();
    return;
  }
  const delFav = e.target.closest('[data-del-fav]');
  if (delFav) {
    toggleFavorite(...delFav.dataset.delFav.split('/'));
    renderDrawerView();
    updateFloatingButtons();
  }
});

document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape') {
    if (lightbox.classList.contains('open')) closeLightbox();
    if (notePanel.classList.contains('open')) closeNoteDialog();
    if (overlay.classList.contains('open')) closeSearchOverlay();
  }
  if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') {
    e.preventDefault();
    openSearchOverlay(state.book || '');
  }
});

window.addEventListener('hashchange', () => {
  window.scrollTo(0, 0);
  loadRoute();
});

(async () => {
  state.registry = await loadJson('data/registry/books.json');
  try { state.routes = await loadJson('data/registry/routes.json'); } catch { state.routes = null; }
  document.body.dataset.routesReady = state.routes ? '1' : '0';
  try { state.catalog = await loadJson('data/registry/site-catalog.json'); } catch { state.catalog = null; }
  try { state.nav = await loadJson('data/i18n/nav.zh.json'); } catch { state.nav = null; }
  state.ui = await loadJson('data/i18n/ui.json');
  await loadRoute();
  scrollbar.refresh();
  typesetMath(main);
  preloadIndex(state.book || 'biology-2e', state.registry);
})();

