// 目录层：紧凑高密度翻译导航首页、教材卡片、抽屉目录（TOC/教材/笔记/收藏）与章列表
import { bookTitle, uiText, cleanText, navZh, chapterTitle, unitTitle, tocItemTitle } from './data.js';
import { iconSearch, iconBook, iconNote } from './icons.js';
import { getNotes, getFavorites, normalizeNoteText } from './userdata.js';

const P0_ORDER = ['physics', 'chemistry-2e', 'biology-2e', 'concepts-biology'];

function escapeHtml(s) {
  return String(s || '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
}
function escapeAttr(s) {
  return escapeHtml(s).replace(/"/g, '&quot;');
}

// 首页只列「章」直达入口，不把全部 374 页铺成 chips 撑爆屏幕。
// 章节 URL 用 nav 里已登记的章首 slug；缺失时回退到该教材首章，避免 #physics/1 404。
function chapterSlug(nav, book, num) {
  const pages = nav?.books?.[book]?.pages || {};
  const slug = Object.keys(pages).find((s) => s.startsWith(`${num}-`)) || '';
  return slug ? encodeURIComponent(slug) : '';
}

function chapterChips(book, catalog, lang, nav) {
  const chapters = (nav?.books?.[book.slug]?.chapters) || {};
  const out = Object.entries(chapters).map(([num, title]) => {
    const label = `${num} · ${title}`.trim();
    const target = chapterSlug(nav, book.slug, num);
    const href = target ? `#${book.slug}/${target}` : `#${book.slug}`;
    return `<a class="cn-nav-chip" href="${href}" title="${escapeAttr(label)}">${escapeHtml(label)}</a>`;
  });
  return `<div class="cn-nav-chapters">${out.join('')}</div>`;
}

function bookRow(book, catalog, lang, checked, nav) {
  const pct = book.page_count ? Math.round((book.translated_pages / book.page_count) * 100) : 0;
  const bar = `<span class="cn-nav-bar"><i style="width:${pct}%"></i></span>`;
  const count = `${book.translated_pages}/${book.page_count}`;
  const zh = lang === 'zh';
  const searchBtn = `<button type="button" class="cn-search-book-btn" data-search-book="${escapeAttr(book.slug)}" title="${zh ? '在此科目搜索' : 'Search in this book'}" aria-label="${zh ? '在此科目搜索' : 'Search in this book'}">${iconSearch()}<span>${zh ? '搜本科目' : 'Search'}</span></button>`;
  return `<div class="cn-nav-row${checked ? ' is-done' : ''}">
    <span class="cn-nav-check" aria-label="${checked ? '✓' : '☐'}">${checked ? '✓' : '☐'}</span>
    <a class="cn-nav-title" href="#${book.slug}">${escapeHtml(bookTitle(book, lang))}<small>${escapeHtml(book.title)}</small></a>
    <div class="cn-nav-meta"><span class="cn-nav-count">${count}</span>${bar}${searchBtn}</div>
    ${checked && book.translated_pages > 0 ? chapterChips(book, catalog, lang, nav) : ''}
  </div>`;
}

// 学科中文名：首页胶囊入口按学科归类，物化生优先展示
const SUBJECT_ZH = {
  '生物': '生物', '化学': '化学', '物理': '物理',
  'Math': '数学', 'Science': '科学', 'Computer Science': '计算机科学',
  'Social Sciences': '社会科学', 'Business': '商科', 'Nursing': '护理',
  'College Success': '大学适应', 'Humanities': '人文', 'Other': '其他',
  'Matemáticas': '数学（西语）', 'Ciencia': '科学（西语）'
};
const SUBJECT_ORDER = ['物理', '化学', '生物', '数学', '科学', '计算机科学', '社会科学', '商科', '护理', '大学适应', '人文', '其他', '数学（西语）', '科学（西语）'];
const SUBJECT_ANCHOR = {
  '物理': 'cn-group-p0', '化学': 'cn-group-p0', '生物': 'cn-group-p0',
  '数学': 'cn-group-other', '科学': 'cn-group-other', '计算机科学': 'cn-group-other',
  '社会科学': 'cn-group-other', '商科': 'cn-group-other', '护理': 'cn-group-other',
  '大学适应': 'cn-group-other', '人文': 'cn-group-other', '其他': 'cn-group-other',
  '数学（西语）': 'cn-group-pending', '科学（西语）': 'cn-group-pending'
};

function subjectName(subject, lang) {
  if (lang !== 'zh') return subject || 'Other';
  return SUBJECT_ZH[subject] || subject || '其他';
}

// 首页胶囊式学科快捷跳转：三行可左右滑，点击滚到主页下方对应教材分组，不离开首页
function subjectCapsules(books, lang) {
  const zh = lang === 'zh';
  const groups = new Map();
  for (const b of books) {
    const name = subjectName(b.subject, lang);
    if (!groups.has(name)) groups.set(name, []);
    groups.get(name).push(b);
  }
  const order = zh
    ? [...SUBJECT_ORDER.filter((s) => groups.has(s)), ...[...groups.keys()].filter((s) => !SUBJECT_ORDER.includes(s))]
    : [...groups.keys()].sort((a, b) => a.localeCompare(b));
  const all = order.map((name) => {
    const anchor = SUBJECT_ANCHOR[name] || 'cn-group-p0';
    const count = groups.get(name).length;
    const label = `${name} · ${count}`;
    return `<a class="cn-subject-pill" href="#${anchor}" data-subject-jump title="${escapeAttr(label)}">${escapeHtml(label)}</a>`;
  });
  const pages = [];
  for (let i = 0; i < all.length; i += 9) pages.push(all.slice(i, i + 9));
  const tracks = pages.map((p, i) => `<div class="cn-subject-page${i === 0 ? ' active' : ''}">${p.join('')}</div>`).join('');
  return `<div class="cn-subject-strip" role="navigation" aria-label="${zh ? '科目快捷跳转' : 'Subject quick jump'}">
    <div class="cn-subject-pages">${tracks}</div>
    <div class="cn-subject-dots">${pages.map((_, i) => `<span class="cn-subject-dot${i === 0 ? ' active' : ''}" data-subject-page="${i}"></span>`).join('')}</div>
  </div>`;
}

// 已翻译进度为隐藏信息：默认收起，点旁边 ? 才展开
function statsPanel(registry, lang) {
  const zh = lang === 'zh';
  const books = registry?.books || [];
  const totalPages = books.reduce((n, b) => n + (b.page_count || 0), 0);
  const translated = books.reduce((n, b) => n + (b.translated_pages || 0), 0);
  const pct = totalPages ? ((translated / totalPages) * 100).toFixed(1) : '0.0';
  const done = books.filter((b) => b.translated_pages >= b.page_count && b.page_count > 0);
  const partial = books.filter((b) => b.translated_pages > 0 && b.translated_pages < b.page_count);
  const pending = books.filter((b) => !b.translated_pages);
  return `<section class="cn-progress-panel" hidden>
    <div class="cn-nav-stats">
      <div><strong>${translated}</strong> / ${totalPages} ${zh ? '页已中文化' : 'pages translated'} <em>${pct}%</em></div>
      <div><strong>${done.length}</strong> ${zh ? '本全译' : 'complete'} · <strong>${partial.length}</strong> ${zh ? '本进行中' : 'in progress'} · <strong>${pending.length}</strong> ${zh ? '本待译' : 'pending'}</div>
      <div class="cn-nav-links"><a href="#site">${zh ? '全站目录 →' : 'Site Directory →'}</a><a href="https://cnb.cool/kfc50/OpenStax-cn/" target="_blank" rel="noopener">CNB</a><a href="https://map9876.github.io/openstax-cn/" target="_blank" rel="noopener">GitHub Pages</a></div>
    </div>
  </section>`;
}

export function renderHome(registry, ui, lang, catalog, nav) {
  const zh = lang === 'zh';
  const books = registry?.books || [];
  const done = books.filter((b) => b.translated_pages >= b.page_count && b.page_count > 0);
  const partial = books.filter((b) => b.translated_pages > 0 && b.translated_pages < b.page_count);
  const pending = books.filter((b) => !b.translated_pages);
  const p0 = P0_ORDER.map((slug) => books.find((b) => b.slug === slug)).filter(Boolean);
  const p0Slugs = new Set(p0.map((b) => b.slug));
  const otherDone = [...done, ...partial].filter((b) => !p0Slugs.has(b.slug))
    .sort((a, b) => b.translated_pages - a.translated_pages);
  const pendingSorted = [...pending].sort((a, b) => a.subject.localeCompare(b.subject) || b.page_count - a.page_count);

  const group = (id, title, list, checked) => list.length
    ? `<section id="${id}" class="cn-nav-group"><h3>${title} <span>${list.length}</span></h3>${list.map((b) => bookRow(b, catalog, lang, checked, nav)).join('')}</section>`
    : '';

  const question = `<button type="button" class="cn-progress-toggle" data-progress-toggle aria-expanded="false" aria-controls="cn-progress-panel" title="${zh ? '查看已翻译进度' : 'Show translation progress'}" aria-label="${zh ? '查看已翻译进度' : 'Show translation progress'}">?</button>`;

  return `<div class="cn-nav-wrap">
    <div class="cn-subject-bar">${subjectCapsules(books, lang)}${question}</div>
    ${statsPanel(registry, lang).replace('class="cn-progress-panel"', 'id="cn-progress-panel" class="cn-progress-panel"')}
    ${group('cn-group-p0', zh ? '✓ 已翻译 · 物理 / 化学 / 生物（优先）' : '✓ Translated · Physics / Chemistry / Biology (priority)', p0, true)}
    ${group('cn-group-other', zh ? '✓ 已翻译 · 其他教材' : '✓ Translated · Other Books', otherDone, true)}
    ${group('cn-group-pending', zh ? '☐ 待翻译' : '☐ Pending', pendingSorted, false)}
  </div>`;
}

export function renderChapterOrBook(toc, registry, book, ui, lang, nav) {
  const zh = lang === 'zh';
  const b = registry?.books?.find((x) => x.slug === book) || toc;
  const title = bookTitle(b, lang);
  const chapters = toc?.chapters || [];
  // 教材首页直接列出章节，章节是并列结构，不做多层嵌套
  const list = chapters.map((c) => {
    const label = chapterTitle(c, lang, nav, book);
    const list = (toc?.pages || []).map((p) => typeof p === 'string' ? { slug: p } : p);
    const first = list.find((p) => String(p.chapter) === String(c.number) && /-introduction$/.test(p.slug))?.slug
      || list.find((p) => String(p.chapter) === String(c.number)
        || String(p.slug).match(/^(\d+)/)?.[1] === String(c.number))?.slug || c.slug || '';
    return `<p><a href="#${book}/${first || ''}">${escapeHtml(c.number)} · ${escapeHtml(label)}</a></p>`;
  }).join('');
  const searchBtn = `<button type="button" class="cn-search-book-btn" data-search-book="${escapeAttr(book)}" title="${zh ? '在此科目搜索' : 'Search in this book'}" aria-label="${zh ? '在此科目搜索' : 'Search in this book'}">${iconSearch()}<span>${zh ? '在此科目搜索' : 'Search in this book'}</span></button>`;
  return `<div class="cn-content-wrap"><div class="cn-book-head"><h2>${escapeHtml(title)}</h2>${searchBtn}</div><div class="cn-chapter-list">${list}</div></div>`;
}

// 收藏与笔记列表；页面标题从 nav.zh.json / toc 推断
function pageLabel(book, slug, registry, nav) {
  const zh = navZh(nav, book, 'pages', slug);
  const toc = registry?.books?.find((x) => x.slug === book);
  return zh || (toc ? cleanText(toc.title) : '') || slug;
}

export function renderDrawer(dom, { registry, toc, book, slug, ui, lang, nav }) {
  const books = registry?.books || [];
  const zh = lang === 'zh';
  const bookList = books.map((b) => `<div class="cn-book-row"><a class="cn-book-item" href="#${b.slug}">${escapeHtml(bookTitle(b, lang))}<span class="cn-meta">${escapeHtml(b.title)} · ${escapeHtml(b.subject || '')} · ${uiText(ui, lang, 'translated', '已中文化')} ${b.translated_pages} ${uiText(ui, lang, 'pageUnit', '页')}</span></a><button type="button" class="cn-search-book-btn" data-search-book="${escapeAttr(b.slug)}" title="${zh ? '在此科目搜索' : 'Search'}" aria-label="${zh ? '在此科目搜索' : 'Search'}">${iconSearch()}</button></div>`).join('');
  let tocHtml = '';
  if (toc) {
    let unit = '';
    let chapter = '';
    for (const item of toc.pages || []) {
      const p = typeof item === 'string' ? { slug: item } : item;
      if (p.slug === slug) continue; // 当前页已在正文渲染，抽屉从下一页开始显示
      if (p.unit && p.unit !== unit) {
        unit = p.unit;
        tocHtml += `<div class="cn-unit">${escapeHtml(unitTitle(unit, lang, nav, book))}</div>`;
      }
      const chKey = p.chapter || (p.chapter_title || '').match(/^(\d+)/)?.[1] || '';
      const chTitle = lang === 'zh' && navZh(nav, book, 'chapters', chKey)
        || (p.chapter_title || '');
      if (chTitle && chTitle !== chapter) {
        chapter = chTitle;
        tocHtml += `<div class="cn-chapter">${chKey ? escapeHtml(chKey) + ' · ' : ''}${escapeHtml(chTitle)}</div>`;
      }
      const label = tocItemTitle(p, lang, nav, book);
      tocHtml += `<a class="cn-page-link${p.slug === slug ? ' active' : ''}" href="#${book}/${p.slug}">${escapeHtml(label)}</a>`;
    }
  }
  const notes = Object.entries(getNotes()).sort((a, b) => b[1].updated - a[1].updated);
  const notesHtml = notes.length
    ? notes.map(([k, v]) => {
      const [bk, sl] = k.split('/');
      return `<div class="cn-saved-item"><a href="#${bk}/${sl}">${escapeHtml(pageLabel(bk, sl, registry, nav))}</a><p>${escapeHtml(cleanText(normalizeNoteText(v)).slice(0, 120))}</p><button type="button" class="cn-saved-del" data-del-note="${escapeAttr(k)}" data-tip-allow>${zh ? '删除' : 'Delete'}</button></div>`;
    }).join('')
    : `<p class="cn-meta">${zh ? '还没有笔记。在页面点 ✎ 记录。' : 'No notes yet. Tap ✎ on a page.'}</p>`;
  const favs = getFavorites();
  const favsHtml = favs.length
    ? favs.slice().reverse().map((k) => {
      const [bk, sl] = k.split('/');
      return `<div class="cn-saved-item"><a href="#${bk}/${sl}">${escapeHtml(pageLabel(bk, sl, registry, nav))}</a><button type="button" class="cn-saved-del" data-del-fav="${escapeAttr(k)}" data-tip-allow>${zh ? '取消收藏' : 'Remove'}</button></div>`;
    }).join('')
    : `<p class="cn-meta">${zh ? '还没有收藏页面。在页面点 ☆ 收藏。' : 'No favorites yet. Tap ☆ on a page.'}</p>`;

  dom.books.innerHTML = bookList;
  dom.toc.innerHTML = tocHtml || `<p>${uiText(ui, lang, 'selectBook', '选择教材后显示目录')}</p>`;
  dom.notes.innerHTML = notesHtml;
  dom.favorites.innerHTML = favsHtml;
}

export function renderSiteDirectory(catalog, registry, lang, nav) {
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
        const links = c.pages.map((pg) => `<a class="cn-page-link" href="#${b.slug}/${pg.slug}">${escapeHtml(tocItemTitle(pg, lang, nav, b.slug))}</a>`).join('');
        return `<details class="cn-dir-chapter"><summary>${escapeHtml(num)}${num !== '0' ? ' · ' : ''}${escapeHtml(chapterTitle({ number: num, title: c.title }, lang, nav, b.slug))} (${c.pages.length})</summary><div class="cn-dir-pages">${links}</div></details>`;
      }).join('');
      const bookName = lang === 'zh' ? (bookTitle(info, 'zh') || b.title_zh || b.title || b.slug) : (b.title || b.slug);
      return `<details class="cn-dir-book"><summary><strong>${escapeHtml(bookName)}</strong> <span class="cn-meta">${escapeHtml(b.title)} · ${b.page_count} ${lang === 'zh' ? '页' : 'pages'} · ${lang === 'zh' ? '已中文化' : 'translated'} ${translated}</span></summary>${chapterHtml}</details>`;
    }).join('');
    return `<section class="cn-dir-subject"><h3>${escapeHtml(subject)} <span class="cn-meta">${list.length}</span></h3>${items}</section>`;
  }).join('');
  return `<div class="cn-content-wrap"><h2>${lang === 'zh' ? '全站目录主页' : 'OpenStax Site Directory'}</h2>
    <p class="cn-meta">${lang === 'zh' ? '由 OpenStax CMS 书目与 REX 章节树自动发现' : 'Discovered from OpenStax CMS book list and REX chapter trees'} · ${catalog?.total_cms_books || 0} ${lang === 'zh' ? '本在线教材' : 'CMS books'} · ${books.length} ${lang === 'zh' ? '本已编目' : 'cataloged'}</p>
    ${sections}</div>`;
}
