// 目录层：首页教材卡片、抽屉目录与章列表
import { bookTitle, uiText } from './data.js';

export function renderHome(registry, ui, lang) {
  const books = registry?.books || [];
  const siteLink = `<div class="cn-site-dir"><a href="#site">${lang === 'zh' ? '全站目录主页 · 学科 / 教材 / 章节' : 'Site Directory · Subjects / Books / Chapters'} →</a></div>`;
  const cards = books.map((b) => `<a class="cn-book-card" href="#${b.slug}">
    <h3>${bookTitle(b, lang)}<span class="cn-tag">${b.subject} · ${b.level}</span></h3>
    <div class="cn-meta">${b.title} · ${b.chapter_count} ${uiText(ui, lang, 'chapterUnit', '章')} · ${b.page_count} ${uiText(ui, lang, 'pageUnit', '页')} · ${uiText(ui, lang, 'translated', '已中文化')} ${b.translated_pages} ${uiText(ui, lang, 'pageUnit', '页')}</div>
  </a>`).join('');
  return `<div class="cn-content-wrap">${siteLink}<h2>${uiText(ui, lang, 'homeTitle', 'OpenStax 教材中文化')}</h2>
    <p>${uiText(ui, lang, 'homeSubtitle', '优先物化生，按段落对齐中英切换，静态直达正文。')}</p>
    <div class="cn-home-grid">${cards}</div></div>`;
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
