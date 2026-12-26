// 本地笔记与收藏：按 教材/页面 维度存储在 localStorage，静态站无需后端
const NOTES_KEY = 'openstax-cn-notes';
const FAVS_KEY = 'openstax-cn-favorites';

function read(key, fallback) {
  try { const v = JSON.parse(localStorage.getItem(key)); return v && typeof v === 'object' ? v : fallback; }
  catch { return fallback; }
}
function write(key, value) {
  try { localStorage.setItem(key, JSON.stringify(value)); } catch {}
}
export const pageKey = (book, slug) => `${book}/${slug}`;

export const getNotes = () => read(NOTES_KEY, {});
// 旧版本可能把整个记录对象落盘成字符串，读取时还原为纯文本，避免显示 [object Object]
export const normalizeNoteText = (v) => {
  if (typeof v === 'string') return v;
  if (v && typeof v === 'object') return typeof v.text === 'string' ? v.text : '';
  return '';
};
export const getNote = (book, slug) => {
  const entry = getNotes()[pageKey(book, slug)];
  const text = normalizeNoteText(typeof entry === 'string' ? (() => { try { return JSON.parse(entry); } catch { return entry; } })() : entry);
  return text.includes('[object Object]') ? '' : text;
};
export const saveNote = (book, slug, text) => {
  const all = getNotes();
  const k = pageKey(book, slug);
  const clean = normalizeNoteText(text).replace(/\[object Object\]/g, '');
  if (clean.trim()) all[k] = { text: clean, updated: Date.now() };
  else delete all[k];
  write(NOTES_KEY, all);
  return all;
};

export const getFavorites = () => read(FAVS_KEY, []);
export const isFavorite = (book, slug) => getFavorites().includes(pageKey(book, slug));
export const toggleFavorite = (book, slug) => {
  const all = getFavorites();
  const k = pageKey(book, slug);
  const idx = all.indexOf(k);
  if (idx >= 0) all.splice(idx, 1); else all.push(k);
  write(FAVS_KEY, all);
  return all;
};
