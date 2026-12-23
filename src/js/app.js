import { createI18n } from './i18n.js';
import { renderBlocks } from './render.js';

const state = { registry: null, book: null, slug: null, toc: null, page: null, ui: null };
const $ = (s) => document.querySelector(s);
const main = $('#cn-main');
const drawer = $('#cn-drawer');
const mask = $('#cn-drawer-mask');

const i18n = createI18n({
  getBlocks: () => [...document.querySelectorAll('.cn-block')],
  onLangChange: (lang) => {
    document.documentElement.lang = lang === 'zh' ? 'zh-CN' : 'en';
    updateToggle(lang);
    render();
  }
});

function updateToggle(lang) {
  for (const b of document.querySelectorAll('.cn-lang-toggle button')) {
    b.classList.toggle('active', b.dataset.lang === lang);
  }
}

function parseRoute() {
  const parts = location.hash.replace(/^#/, '').split('/').filter(Boolean);
  return { book: parts[0] || null, slug: parts[1] || null };
}

async function loadJson(url) {
  const r = await fetch(url);
  if (!r.ok) throw new Error(`404 ${url}`);
  return r.json();
}

async function loadRoute() {
  const { book, slug } = parseRoute();
  state.book = book;
  state.slug = slug;
  main.innerHTML = '<div class="cn-content-wrap">加载中…</div>';
  if (!book) return renderHome();
  try {
    state.toc = await loadJson(`data/books/${book}/toc.json`);
    state.page = slug ? await loadJson(`data/books/${book}/pages/${slug}.json`) : null;
  } catch (e) {
    main.innerHTML = `<div class="cn-content-wrap"><h2>未找到内容</h2><p>${e.message}</p></div>`;
    return;
  }
  render();
  renderDrawer();
}

function bookTitle(b) {
  const lang = i18n.getLang();
  return (lang === 'zh' && b.title_zh) ? b.title_zh : b.title;
}

function renderHome() {
  const lang = i18n.getLang();
  const books = state.registry?.books || [];
  const cards = books.map((b) => `<a class="cn-book-card" href="#${b.slug}">
    <h3>${bookTitle(b)}<span class="cn-tag">${b.subject} · ${b.level}</span></h3>
    <div class="cn-meta">${b.title} · ${b.chapter_count} 章 · ${b.page_count} 页 · 已中文化 ${b.translated_pages} 页</div>
  </a>`).join('');
  main.innerHTML = `<div class="cn-content-wrap"><h2>${lang === 'zh' ? 'OpenStax 教材中文化' : 'OpenStax Chinese Localization'}</h2>
    <p>${lang === 'zh' ? '优先物化生，按段落对齐中英切换，静态直达正文。' : 'Physics, Chemistry, Biology first. Paragraph-aligned bilingual toggle.'}</p>
    <div class="cn-home-grid">${cards}</div></div>`;
  $('#cn-book-title').textContent = 'OpenStax-cn';
  renderDrawer();
}

function render() {
  const lang = i18n.getLang();
  document.documentElement.lang = lang === 'zh' ? 'zh-CN' : 'en';
  updateToggle(lang);
  if (!state.book) return renderHome();
  const b = state.registry.books.find((x) => x.slug === state.book);
  $('#cn-book-title').textContent = b ? bookTitle(b) : state.book;
  if (!state.page) return renderChapterOrBook();
  const p = state.page;
  const title = lang === 'zh' && p.title.zh ? p.title.zh : p.title.en;
  const crumb = `${bookTitle(b)} › ${p.chapter_title || ''}`;
  const html = renderBlocks(p, lang);
  const pages = state.toc.pages || [];
  const idx = pages.findIndex((x) => x.slug === state.slug);
  const prev = idx > 0 ? pages[idx - 1] : null;
  const next = idx >= 0 && idx < pages.length - 1 ? pages[idx + 1] : null;
  const prevText = lang === 'zh' ? '上一页' : 'Previous';
  const nextText = lang === 'zh' ? '下一页' : 'Next';
  main.innerHTML = `<div class="cn-content-wrap">
    <div class="cn-breadcrumb">${crumb} · <a href="${p.source_url}" target="_blank" rel="noopener">${lang === 'zh' ? '查看原版' : 'Original'}</a></div>
    <article class="cn-content">${html}</article>
    <nav class="cn-pager">
      ${prev ? `<a href="#${state.book}/${prev.slug}">← ${prevText}: ${lang === 'zh' ? (prev.title_zh || prev.title) : prev.title}</a>` : '<span></span>'}
      ${next ? `<a href="#${state.book}/${next.slug}">${nextText}: ${lang === 'zh' ? (next.title_zh || next.title) : next.title} →</a>` : '<span></span>'}
    </nav></div>`;
}

function renderChapterOrBook() {
  const lang = i18n.getLang();
  const chapters = state.toc.chapters || [];
  const list = chapters.map((c) => `<p><a href="#${state.book}/${c.slug}">${c.number} ${c.title}</a></p>`).join('');
  main.innerHTML = `<div class="cn-content-wrap"><h2>${bookTitle(state.toc)}</h2>${list}</div>`;
}

function renderDrawer() {
  const lang = i18n.getLang();
  const books = state.registry?.books || [];
  const bookList = books.map((b) => `<a class="cn-book-item" href="#${b.slug}">${bookTitle(b)}<span class="cn-meta">${b.title} · ${b.subject} · ${b.level} · 已中文化 ${b.translated_pages} 页</span></a>`).join('');
  let tocHtml = '';
  if (state.toc) {
    let unit = '';
    let chapter = '';
    for (const p of state.toc.pages || []) {
      const cleanTitle = (p.title || '').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
      if (p.unit && p.unit !== unit) { unit = p.unit; tocHtml += `<div class="cn-unit">${unit}</div>`; }
      if (p.chapter_title && p.chapter_title !== chapter) {
        chapter = p.chapter_title;
        tocHtml += `<div class="cn-chapter">${p.chapter ? p.chapter + ' · ' : ''}${chapter}</div>`;
      }
      tocHtml += `<a class="cn-page-link${p.slug === state.slug ? ' active' : ''}" href="#${state.book}/${p.slug}">${cleanTitle}</a>`;
    }
  }
  $('#cn-drawer-books').innerHTML = bookList;
  $('#cn-drawer-toc').innerHTML = tocHtml || '<p>选择教材后显示目录</p>';
}

function openDrawer(tab = 'toc') {
  drawer.classList.add('open');
  mask.classList.add('open');
  switchTab(tab);
}
function closeDrawer() { drawer.classList.remove('open'); mask.classList.remove('open'); }
function switchTab(tab) {
  for (const b of drawer.querySelectorAll('.cn-drawer-tabs button')) b.classList.toggle('active', b.dataset.tab === tab);
  $('#cn-drawer-books').style.display = tab === 'books' ? 'block' : 'none';
  $('#cn-drawer-toc').style.display = tab === 'toc' ? 'block' : 'none';
}

document.querySelectorAll('.cn-lang-toggle button').forEach((b) => b.addEventListener('click', () => i18n.setLang(b.dataset.lang)));
$('#cn-menu-btn').addEventListener('click', () => openDrawer('toc'));
$('#cn-books-btn').addEventListener('click', () => openDrawer('books'));
mask.addEventListener('click', closeDrawer);
drawer.querySelectorAll('.cn-drawer-tabs button').forEach((b) => b.addEventListener('click', () => switchTab(b.dataset.tab)));
drawer.addEventListener('click', (e) => { if (e.target.tagName === 'A') closeDrawer(); });
window.addEventListener('hashchange', () => { window.scrollTo(0, 0); loadRoute(); });

(async () => {
  state.registry = await loadJson('data/registry/books.json');
  state.ui = await loadJson('data/i18n/ui.json');
  await loadRoute();
})();
