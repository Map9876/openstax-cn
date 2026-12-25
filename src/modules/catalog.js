// 目录层：紧凑高密度翻译导航首页、教材卡片、抽屉目录与章列表
import { bookTitle, uiText } from './data.js';

const P0_ORDER = ['physics', 'chemistry-2e', 'biology-2e', 'concepts-biology'];

function chapterChips(book, catalog, lang) {
  const pages = catalog?.books?.find((b) => b.slug === book.slug)?.pages || [];
  const seen = new Set();
  const out = [];
  for (const p of pages) {
    const key = `${p.chapter || '0'}|${p.chapter_title || ''}`;
    if (seen.has(key)) continue;
    seen.add(key);
    const label = p.chapter ? `${p.chapter} ${p.chapter_title || ''}`.trim() : (p.title || p.slug);
    out.push(`<a class="cn-nav-chip" href="#${book.slug}/${p.slug}" title="${escapeAttr(label)}">${escapeHtml(label)}</a>`);
  }
  return `<div class="cn-nav-chapters">${out.join('')}</div>`;
}

function escapeHtml(s) {
  return String(s || '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
}
function escapeAttr(s) {
  return escapeHtml(s).replace(/"/g, '&quot;');
}

function bookRow(book, catalog, lang, checked) {
  const pct = book.page_count ? Math.round((book.translated_pages / book.page_count) * 100) : 0;
  const bar = `<span class="cn-nav-bar"><i style="width:${pct}%"></i></span>`;
  const count = `${book.translated_pages}/${book.page_count}`;
  return `<div class="cn-nav-row${checked ? ' is-done' : ''}">
    <span class="cn-nav-check" aria-label="${checked ? '✓' : '☐'}">${checked ? '✓' : '☐'}</span>
    <a class="cn-nav-title" href="#${book.slug}">${escapeHtml(bookTitle(book, lang))}<small>${escapeHtml(book.title)}</small></a>
    <span class="cn-nav-subject">${escapeHtml(book.subject || '')}${book.priority === 'P0' ? ' · ' + (lang === 'zh' ? '优先' : 'P0') : ''}</span>
    <span class="cn-nav-count">${count}</span>
    ${bar}
    ${checked && book.translated_pages > 0 ? chapterChips(book, catalog, lang) : ''}
  </div>`;
}

export function renderHome(registry, ui, lang, catalog) {
  const zh = lang === 'zh';
  const books = registry?.books || [];
  const totalPages = books.reduce((n, b) => n + (b.page_count || 0), 0);
  const translated = books.reduce((n, b) => n + (b.translated_pages || 0), 0);
  const pct = totalPages ? ((translated / totalPages) * 100).toFixed(1) : '0.0';
  const done = books.filter((b) => b.translated_pages >= b.page_count && b.page_count > 0);
  const partial = books.filter((b) => b.translated_pages > 0 && b.translated_pages < b.page_count);
  const pending = books.filter((b) => !b.translated_pages);
  const rank = (b) => {
    const i = P0_ORDER.indexOf(b.slug);
    return i >= 0 ? i : 100;
  };
  const p0 = P0_ORDER.map((slug) => books.find((b) => b.slug === slug)).filter(Boolean);
  const otherDone = [...done, ...partial].filter((b) => !P0_ORDER.includes(b.slug))
    .sort((a, b) => b.translated_pages - a.translated_pages);
  const pendingSorted = [...pending].sort((a, b) => a.subject.localeCompare(b.subject) || b.page_count - a.page_count);

  const stats = `<div class="cn-nav-stats">
    <div><strong>${translated}</strong> / ${totalPages} ${zh ? '页已中文化' : 'pages translated'} <em>${pct}%</em></div>
    <div><strong>${done.length}</strong> ${zh ? '本全译' : 'complete'} · <strong>${partial.length}</strong> ${zh ? '本进行中' : 'in progress'} · <strong>${pending.length}</strong> ${zh ? '本待译' : 'pending'}</div>
    <div class="cn-nav-links"><a href="#site">${zh ? '全站目录 →' : 'Site Directory →'}</a><a href="https://cnb.cool/kfc50/OpenStax-cn/" target="_blank" rel="noopener">CNB</a><a href="https://map9876.github.io/openstax-cn/" target="_blank" rel="noopener">GitHub Pages</a></div>
  </div>`;

  const group = (title, list, checked) => list.length
    ? `<section class="cn-nav-group"><h3>${title} <span>${list.length}</span></h3>${list.map((b) => bookRow(b, catalog, lang, checked)).join('')}</section>`
    : '';

  return `<div class="cn-nav-wrap">
    ${stats}
    ${group(zh ? '✓ 已翻译 · 物理 / 化学 / 生物（优先）' : '✓ Translated · Physics / Chemistry / Biology (priority)', p0, true)}
    ${group(zh ? '✓ 已翻译 · 其他教材' : '✓ Translated · Other Books', otherDone, true)}
    ${group(zh ? '☐ 待翻译' : '☐ Pending', pendingSorted, false)}
  </div>`;
}

export function renderChapterOrBook(toc, registry, book, ui, lang) {
  const chapters = toc?.chapters || [];
  const title = bookTitle(registry?.books?.find((b) => b.slug === book) || toc, lang);
  const list = chapters.map((c) => `<p><a href="#${book}/${c.slug}">${c.number} ${c.title}</a></p>`).join('');
  return `<div class="cn-content-wrap"><h2>${title}</h2>${list}</div>`;
}

export function renderDrawer(dom, { registry, toc, book, slug, ui, lang }) {
  const books = registry?.books || [];
  const bookList = books.map((b) => `<a class="cn-book-item" href="#${b.slug}">${bookTitle(b, lang)}<span class="cn-meta">${b.title} · ${b.subject} · ${b.level} · ${uiText(ui, lang, 'translated', '已中文化')} ${b.translated_pages} ${uiText(ui, lang, 'pageUnit', '页')}</span></a>`).join('');
  let tocHtml = '';
  if (toc) {
    let unit = '';
    let chapter = '';
    for (const p of toc.pages || []) {
      const cleanTitle = (p.title || '').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
      if (p.unit && p.unit !== unit) { unit = p.unit; tocHtml += `<div class="cn-unit">${unit}</div>`; }
      if (p.chapter_title && p.chapter_title !== chapter) {
        chapter = p.chapter_title;
        tocHtml += `<div class="cn-chapter">${p.chapter ? p.chapter + ' · ' : ''}${chapter}</div>`;
      }
      tocHtml += `<a class="cn-page-link${p.slug === slug ? ' active' : ''}" href="#${book}/${p.slug}">${cleanTitle}</a>`;
    }
  }
  dom.books.innerHTML = bookList;
  dom.toc.innerHTML = tocHtml || `<p>${uiText(ui, lang, 'selectBook', '选择教材后显示目录')}</p>`;
}

// 全站目录主页：按学科分组展示全部已发现教材与章节、翻译进度
export function renderSiteDirectory(catalog, registry, lang) {
  const books = catalog?.books || [];
  const reg = new Map((registry?.books || []).map((b) => [b.slug, b]));
  const groups = new Map();
  for (const b of books) {
    const subject = b.subject || 'Other';
    if (!groups.has(subject)) groups.set(subject, []);
    groups.get(subject).push(b);
  }
  const sections = [...groups.entries()].map(([subject, list]) => {
    const items = list.map((b) => {
      const info = reg.get(b.slug) || {};
      const translated = info.translated_pages || b.translated_pages || 0;
      const chapters = new Map();
      for (const pg of b.pages || []) {
        const key = pg.chapter || '0';
        if (!chapters.has(key)) chapters.set(key, { title: pg.chapter_title || '', pages: [] });
        chapters.get(key).pages.push(pg);
      }
      const chapterHtml = [...chapters.entries()].map(([num, c]) => {
        const links = c.pages.map((pg) => `<a class="cn-page-link" href="#${b.slug}/${pg.slug}">${pg.title || pg.slug}</a>`).join('');
        return `<details class="cn-dir-chapter"><summary>${num}${num !== '0' ? ' · ' : ''}${c.title || ''} (${c.pages.length})</summary><div class="cn-dir-pages">${links}</div></details>`;
      }).join('');
      return `<details class="cn-dir-book"><summary><strong>${b.title_zh || b.title || b.slug}</strong> <span class="cn-meta">${b.title} · ${b.page_count} ${lang === 'zh' ? '页' : 'pages'} · ${lang === 'zh' ? '已中文化' : 'translated'} ${translated}</span></summary>${chapterHtml}</details>`;
    }).join('');
    return `<section class="cn-dir-subject"><h3>${subject} <span class="cn-meta">${list.length}</span></h3>${items}</section>`;
  }).join('');
  return `<div class="cn-content-wrap"><h2>${lang === 'zh' ? '全站目录主页' : 'OpenStax Site Directory'}</h2>
    <p class="cn-meta">${lang === 'zh' ? '由 OpenStax CMS 书目与 REX 章节树自动发现' : 'Discovered from OpenStax CMS book list and REX chapter trees'} · ${catalog?.total_cms_books || 0} ${lang === 'zh' ? '本在线教材' : 'CMS books'} · ${books.length} ${lang === 'zh' ? '本已编目' : 'cataloged'}</p>
    ${sections}</div>`;
}
