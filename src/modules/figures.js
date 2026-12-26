// 图/表引用统一走浮窗：点击 figure/table 链接先查静态图索引，命中则展示图片，不跳转 404 页面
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

export function resolveFigureFromDom(book, link, pageSlug) {
  const href = link.getAttribute('href') || '';
  const frag = href.split('#')[1];
  if (!frag) return null;
  const target = document.getElementById(frag);
  if (!target) return null;
  const imgs = [...target.querySelectorAll('img')].map((img) => normalizeImageSrc(img.getAttribute('src') || img.src));
  if (!imgs.length) return null;
  const cap = target.querySelector('figcaption, .os-caption-container');
  return { page: pageSlug, imgs, captionZh: '', captionEn: cap ? cleanText(cap.textContent) : '' };
}

export async function prepareFigure(book, link, pageSlug) {
  try { await loadIndex(book); } catch { /* 索引不可用时回退 DOM */ }
  return figureEntry(book, link.getAttribute('href'), pageSlug)
    || resolveFigureFromDom(book, link, pageSlug);
}

export function showFigureLightbox(lightbox, entry, lang = 'zh') {
  const img = lightbox.querySelector('#cn-lightbox-img');
  const caption = lightbox.querySelector('#cn-lightbox-caption');
  const imgs = entry?.imgs || [];
  if (!imgs.length) return false;
  img.src = imgs[0];
  img.alt = (lang === 'zh' ? entry.captionZh : entry.captionEn) || '';
  caption.textContent = (lang === 'zh' ? entry.captionZh : entry.captionEn)
    || (lang === 'zh' ? entry.captionEn : entry.captionZh) || '';
  lightbox.classList.add('open');
  lightbox.setAttribute('aria-hidden', 'false');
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
