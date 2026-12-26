// 图/表引用统一走浮窗：优先复用当前页 DOM 已加载图片，跨页引用再查静态图索引
import { normalizeImageSrc } from '../js/render.js';
import { cleanText } from './data.js';

const cache = new Map();
const inflight = new Map();

function loadIndex(book) {
  if (cache.has(book)) return cache.get(book);
  if (!inflight.has(book)) {
    inflight.set(book, fetch(`data/i18n/figures/${encodeURIComponent(book)}.json`)
      .then((r) => { if (!r.ok) throw new Error(`figures ${r.status}`); return r.json(); })
      .then((d) => { cache.set(book, d); inflight.delete(book); return d; })
      .catch((e) => { inflight.delete(book); throw e; }));
  }
  return inflight.get(book);
}


// 按链接文字的图号（如图 1.4 / Table 1.2）在当前页找到对应的已渲染 figure
function findFigureByCaption(text, frag) {
  const m = String(text || '').match(/(?:图|表|Figure|Table)\s*(\d+(?:\.\d+)?)/i);
  const num = m?.[1];
  if (!num) return null;
  const blocks = [...document.querySelectorAll('.cn-block[data-block-id]')];
  for (const b of blocks) {
    const numEl = b.querySelector('.os-number');
    if (numEl && numEl.textContent.trim() === num && b.querySelector('img')) return b;
  }
  const fallback = blocks.find((b) => b.querySelector('img') && b.textContent.includes(num));
  return fallback || null;
}

function inCurrentPage(link, pageSlug) {
  const href = link.getAttribute('href') || '';
  const frag = href.split('#')[1];
  if (!frag) return null;
  // 链接指向当前页（或仅 #frag）时，直接复用页面里已加载的 DOM 图片
  const [hp] = href.split('#');
  if (hp && pageSlug && !hp.endsWith(`/${pageSlug}`) && hp !== pageSlug) return null;
  const block = link.closest('.cn-block[data-block-id]');
  const target = document.getElementById(frag) || link.closest('[id]');
  // 中文译文 figure 的图号/锚点可能与英文不一致，优先按英文锚点定位，
  // 否则回退到所在段落块或同页按图注编号（如图 1.4）匹配，直接复用已加载图片
  let scope = target?.querySelectorAll('img')?.length ? target : null;
  if (!scope && block?.querySelectorAll('img').length) scope = block;
  if (!scope) scope = findFigureByCaption(link.textContent, frag);
  if (!scope) return null;
  const imgs = [...scope.querySelectorAll('img')]
    .map((img) => normalizeImageSrc(img.getAttribute('src') || img.src))
    .filter(Boolean);
  if (!imgs.length) return null;
  const cap = scope.querySelector('figcaption, .os-caption-container');
  return { page: pageSlug, imgs, captionZh: '', captionEn: cap ? cleanText(cap.textContent) : '' };
}

export function figureEntry(book, href, pageSlug) {
  const raw = String(href || '').trim();
  if (!/^(?:[a-z0-9-]+\/)?[^#]*#/.test(raw)) return null;
  const [hp, frag] = raw.split('#');
  if (!frag) return null;
  const page = hp || pageSlug || '';
  const data = cache.get(book);
  if (!data) return null;
  return data.figures[frag] || data.figures[hp] || data.aliases[`${page}#${frag}`]
    || data.aliases[`${pageSlug}#${frag}`] || data.aliases[`#${frag}`] || null;
}

// 由 ?fig=<id> 或页内图锚点定位静态图索引，跨页引用同样可弹窗
export function figureEntryById(book, frag, pageSlug) {
  const data = cache.get(book);
  if (!data || !frag) return null;
  return data.figures[frag]
    || data.aliases[`${pageSlug}#${frag}`]
    || data.aliases[`#${frag}`]
    || Object.entries(data.aliases).find(([k]) => k.endsWith(`#${frag}`))?.[1]
    || null;
}

export function resolveFigureFromDom(link, pageSlug) {
  return inCurrentPage(link, pageSlug);
}

// 同步返回当前页已加载的 figure；跨页才需要异步加载静态索引
export function prepareFigureSync(book, link, pageSlug) {
  return inCurrentPage(link, pageSlug);
}

export async function prepareFigure(book, link, pageSlug) {
  return inCurrentPage(link, pageSlug)
    || (await loadIndex(book).catch(() => null))
    && figureEntry(book, link.getAttribute('href'), pageSlug)
    || resolveFigureFromDom(link, pageSlug);
}

export function showFigureLightbox(lightbox, entry, lang = 'zh') {
  const img = lightbox.querySelector('#cn-lightbox-img');
  const caption = lightbox.querySelector('#cn-lightbox-caption');
  const imgs = entry?.imgs || [];
  if (!imgs.length) return false;
  const src = imgs[0];
  const text = (lang === 'zh' ? entry.captionZh : entry.captionEn)
    || (lang === 'zh' ? entry.captionEn : entry.captionZh)
    || (entry.caption || '');
  img.alt = (lang === 'zh' ? entry.captionZh : entry.captionEn) || '';
  caption.textContent = text;
  lightbox.classList.add('open', 'loading');
  lightbox.setAttribute('aria-hidden', 'false');
  if (img.src === src && img.complete && img.naturalWidth) {
    lightbox.classList.remove('loading');
    return true;
  }
  let done = false;
  const finish = () => {
    if (done) return;
    done = true;
    img.removeEventListener('load', finish);
    img.removeEventListener('error', finish);
    lightbox.classList.remove('loading');
  };
  img.addEventListener('load', finish);
  img.addEventListener('error', finish);
  img.src = src;
  if (img.complete) finish();
  return true;
}

// 直接点原图时从所在 figure 抽取图注，优先当前语言，回退另一语言；与图索引口径一致
export function resolveImageCaption(fig, lang = 'zh') {
  const cap = fig?.querySelector('.os-caption-container, figcaption');
  if (!cap) return '';
  const parts = [...cap.querySelectorAll('.os-caption, .os-title-label, .os-number')];
  const label = cleanText(parts.filter((el) => !el.classList.contains('os-caption')).map((el) => el.textContent).join(' '));
  const desc = cleanText(cap.querySelector?.('.os-caption')?.textContent || cap.textContent);
  const caption = label && desc && !desc.startsWith(label) ? `${label} ${desc}` : (desc || label);
  return caption.replace(/\s*\([^)]*(?:点击放大|Click to enlarge)[^)]*\)\s*/gi, ' ').trim();
}
