// 数据层：统一解析 books / translations / i18n / registry 四层路径与契约
export const DEFAULT_LAYERS = {
  registry: 'data/registry/books.json',
  books: 'data/books',
  i18n: 'data/i18n',
  translations: 'data/translations'
};

export function getLayers(registry) {
  return { ...DEFAULT_LAYERS, ...(registry?.layers || {}) };
}

export async function loadJson(url) {
  const r = await fetch(url);
  if (!r.ok) throw new Error(`404 ${url}`);
  return r.json();
}

export function parseRoute(hash = location.hash) {
  const parts = hash.replace(/^#/, '').split('/').filter(Boolean);
  return { book: parts[0] || null, slug: parts[1] || null };
}

export function bookTitle(book, lang = 'zh') {
  return (lang === 'zh' && book?.title_zh) ? book.title_zh : (book?.title || '');
}

export function uiText(ui, lang, key, fallback = '') {
  return ui?.strings?.[lang]?.[key] ?? ui?.nav?.[key] ?? fallback;
}

export function tocPath(layers, book) {
  return `${layers.books}/${book}/toc.json`;
}

export function pagePath(layers, book, slug) {
  return `${layers.books}/${book}/pages/${slug}.json`;
}

export function translationPath(layers, book, slug) {
  return `${layers.translations}/${book}/${slug}.json`;
}

// 合并 books 与 translations 两层：以 block id 为键，译文层补齐/校准页面 zh 字段
export function mergePageTranslations(page, translation) {
  if (!page) return page;
  const blocks = page.blocks || [];
  const layer = translation?.blocks || {};
  if (Array.isArray(layer)) {
    for (const b of layer) if (b?.id && b.zh) layer[b.id] = b.zh;
  }
  for (const b of blocks) {
    if (Object.prototype.hasOwnProperty.call(layer, b.id)) {
      const zh = layer[b.id];
      if (typeof zh === 'string' && zh) {
        b.zh = zh;
        b.text_zh = b.text_zh || cleanText(zh);
      }
    }
  }
  if (translation?.title_zh && !page.title?.zh) page.title.zh = translation.title_zh;
  return page;
}

function cleanText(html) {
  return String(html).replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
}
