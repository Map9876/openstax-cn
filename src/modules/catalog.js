// 目录层：首页教材卡片、抽屉目录与章列表
import { bookTitle, uiText } from './data.js';

export function renderHome(registry, ui, lang) {
  const books = registry?.books || [];
  const cards = books.map((b) => `<a class="cn-book-card" href="#${b.slug}">
    <h3>${bookTitle(b, lang)}<span class="cn-tag">${b.subject} · ${b.level}</span></h3>
    <div class="cn-meta">${b.title} · ${b.chapter_count} ${uiText(ui, lang, 'chapterUnit', '章')} · ${b.page_count} ${uiText(ui, lang, 'pageUnit', '页')} · ${uiText(ui, lang, 'translated', '已中文化')} ${b.translated_pages} ${uiText(ui, lang, 'pageUnit', '页')}</div>
  </a>`).join('');
  return `<div class="cn-content-wrap"><h2>${uiText(ui, lang, 'homeTitle', 'OpenStax 教材中文化')}</h2>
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
