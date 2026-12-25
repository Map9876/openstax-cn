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
export const getNote = (book, slug) => getNotes()[pageKey(book, slug)] || '';
export const saveNote = (book, slug, text) => {
  const all = getNotes();
  const k = pageKey(book, slug);
  if (String(text || '').trim()) all[k] = { text: String(text), updated: Date.now() };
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
