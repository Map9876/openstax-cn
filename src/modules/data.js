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
  const raw = hash.replace(/^#/, '');
  const [path, query = ''] = raw.split('?');
  const parts = path.split('/').filter(Boolean);
  const params = new URLSearchParams(query);
  return {
    book: parts[0] || null,
    slug: parts[1] || null,
    query: params.get('q') || '',
    block: params.get('block') || '',
    fig: params.get('fig') || ''
  };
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

// 导航译文：从译文层/上下文生成的 nav.zh.json 读取章节、页面、单元中文名
export function navZh(nav, book, kind, key) {
  return nav?.books?.[book]?.[kind]?.[key] || '';
}

export function pageTitle(page, lang = 'zh', nav, book, slug) {
  if (lang === 'zh') {
    const fromNav = navZh(nav, book, 'pages', slug);
    if (fromNav) return fromNav;
    return page?.title?.zh || cleanText(page?.title?.en) || slug;
  }
  return page?.title?.en || slug;
}

export function tocItemTitle(item, lang = 'zh', nav, book) {
  const key = item?.slug || item?.title || '';
  if (lang === 'zh') {
    const fromNav = navZh(nav, book, 'pages', key) || navZh(nav, book, 'chapters', item?.number);
    if (fromNav) return fromNav;
    return cleanText(item?.title?.zh || item?.title || item?.title_zh || key);
  }
  return cleanText(item?.title?.en || item?.title || key);
}

export function chapterTitle(chapter, lang = 'zh', nav, book) {
  if (lang === 'zh') return navZh(nav, book, 'chapters', chapter?.number) || cleanText(chapter?.title);
  return cleanText(chapter?.title);
}

export function unitTitle(unit, lang = 'zh', nav, book) {
  if (lang === 'zh') return navZh(nav, book, 'units', unit) || unit;
  return unit;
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

export function cleanText(html) {
  return String(html || '').replace(/<[^>]+>/g, ' ').replace(/&amp;/g, '&').replace(/\s+/g, ' ').trim();
}

// 正文链接统一兼容层：相对 slug、章容器、跨教材简写、xhtml、页内图/脚注锚点
// 全部归一为站内 #<book>/<slug>（图锚点走 ?fig=<id>），不产生 404 或死链。
export function resolvePageHref(href, book, slug, toc, allTocs = null) {
  const raw = String(href || '').trim();
  if (!raw || /^(?:https?:|mailto:|tel:|javascript:|data:)/i.test(raw)) return null;
  const isHash = raw.startsWith('#');
  const body = isHash ? raw.slice(1) : raw;
  const hashIdx = body.indexOf('#');
  const path = (hashIdx >= 0 ? body.slice(0, hashIdx) : body).replace(/^\.?\//, '').trim();
  const frag = hashIdx >= 0 ? body.slice(hashIdx + 1) : '';
  if (!path || path === slug || path === `${book}/${slug}`) return null;
  // 纯页内锚点（#footnote-ref1、#Image-3.02）由图片/块处理，不当成页面跳转
  if (isHash && !path.includes('/')) return null;
  let targetBook = book;
  let targetSlug = path;
  if (targetSlug.endsWith('.xhtml')) targetSlug = targetSlug.slice(0, -6);
  const parts = targetSlug.split('/').filter(Boolean);
  if (parts.length >= 2 && /^[a-z0-9-]+$/i.test(parts[0])) {
    const first = parts[0];
    if (allTocs?.[first] || first === book) {
      targetBook = first;
      targetSlug = parts[1];
    } else if (parts.length === 2 && /pages$/.test(parts[0])) {
      targetBook = book;
      targetSlug = parts[1];
    }
  }
  targetSlug = targetSlug.replace(/\.xhtml$/i, '');
  // 译文里偶发把英文 slug 部分汉化（如 7-2-右-triangle-trigonometry），按前导数字/词段回退到真实 slug
  const tocs = allTocs || (toc ? { [book]: toc } : {});
  const targetToc = tocs[targetBook] || toc;
  let pages = targetToc?.pages || [];
  const has = (s) => pages.some((p) => p.slug === s);
  if (!has(targetSlug)) {
    const chapter = (targetToc?.chapters || []).find((c) => c.slug === targetSlug);
    if (chapter) {
      const first = pages.find((p) => p.chapter === chapter.number && /-introduction$/.test(p.slug))
        || pages.find((p) => p.chapter === chapter.number);
      if (first) targetSlug = first.slug;
    }
  }
  if (!has(targetSlug)) {
    const prefix = targetSlug.match(/^(\d+(?:-\d+)?)-/)?.[1];
    const hit = prefix && pages.find((p) => p.slug.startsWith(prefix + '-'));
    if (hit) targetSlug = hit.slug;
    else {
      const norm = (s) => String(s || '').toLowerCase().replace(/[^a-z0-9]+/g, '');
      const key = norm(targetSlug);
      const fuzzy = key && pages.find((p) => norm(p.slug) === key || norm(p.slug).startsWith(key.slice(0, 10)));
      if (fuzzy) targetSlug = fuzzy.slug;
    }
  }
  if (!has(targetSlug)) return null;
  const query = frag ? '?fig=' + encodeURIComponent(frag) : '';
  return `#${targetBook}/${targetSlug}${query}`;
}
