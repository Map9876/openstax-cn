// 中英切换与「按段落锚定」核心逻辑
// 记录切换前视口中心所在段落 id，语言切换后滚动到同一段落并做短暂蓝色高亮，
// 让用户明确知道切的是哪一段，且不会被另一侧更长文本顶出屏幕。
export function createI18n({ getBlocks, onLangChange }) {
  let lang = localStorage.getItem('openstax-cn-lang') || 'zh';
  let anchor = null;

  const captureAnchor = () => {
    const blocks = getBlocks();
    const mid = window.scrollY + window.innerHeight * 0.35;
    let best = blocks[0] || null;
    let bestDist = Infinity;
    for (const el of blocks) {
      const top = el.getBoundingClientRect().top + window.scrollY;
      const dist = Math.abs(top - mid);
      if (dist < bestDist) { bestDist = dist; best = el; }
    }
    if (!best) return null;
    const rect = best.getBoundingClientRect();
    return {
      id: best.dataset.blockId,
      ratio: Math.min(1, Math.max(0, (mid - (rect.top + window.scrollY)) / Math.max(1, rect.height)))
    };
  };

  const flashAnchor = (id) => {
    if (!id) return;
    const el = document.querySelector(`[data-block-id="${CSS.escape(id)}"]`);
    if (!el) return;
    el.classList.remove('cn-lang-flash');
    void el.offsetWidth;
    el.classList.add('cn-lang-flash');
    setTimeout(() => el.classList.remove('cn-lang-flash'), 1600);
  };

  const restoreAnchor = (saved) => {
    if (!saved) return;
    const el = document.querySelector(`[data-block-id="${CSS.escape(saved.id)}"]`);
    if (!el) return;
    const top = el.getBoundingClientRect().top + window.scrollY;
    const target = top + saved.ratio * el.getBoundingClientRect().height - window.innerHeight * 0.35;
    window.scrollTo({ top: Math.max(0, target), behavior: 'instant' });
    flashAnchor(saved.id);
  };

  const setLang = (next, { anchorLock = true } = {}) => {
    if (next === lang) return;
    const saved = anchorLock ? captureAnchor() : null;
    lang = next;
    localStorage.setItem('openstax-cn-lang', lang);
    onLangChange(lang);
    requestAnimationFrame(() => { if (saved) restoreAnchor(saved); else flashAnchor(anchor?.id); });
  };

  return { getLang: () => lang, setLang, captureAnchor, restoreAnchor, flashAnchor };
}
