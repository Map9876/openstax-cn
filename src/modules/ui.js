// 交互层：语言切换、抽屉开关与四个标签页（目录/教材/笔记/收藏）
export function updateToggle(root, lang) {
  for (const b of root.querySelectorAll('.cn-lang-toggle button')) {
    b.classList.toggle('active', b.dataset.lang === lang);
  }
}

export function bindUi({ drawer, mask, langButtons, onLangChange }) {
  const openDrawer = (tab = 'toc') => {
    drawer.classList.add('open');
    mask.classList.add('open');
    switchTab(tab);
  };
  const closeDrawer = () => { drawer.classList.remove('open'); mask.classList.remove('open'); };
  const switchTab = (tab) => {
    for (const b of drawer.querySelectorAll('.cn-drawer-tabs button')) {
      b.classList.toggle('active', b.dataset.tab === tab);
    }
    for (const id of ['toc', 'books', 'notes', 'favorites']) {
      const el = document.getElementById(`cn-drawer-${id}`);
      if (el) el.style.display = id === tab ? 'block' : 'none';
    }
  };
  for (const b of langButtons) b.addEventListener('click', () => onLangChange(b.dataset.lang));
  document.getElementById('cn-menu-btn').addEventListener('click', () => openDrawer('toc'));
  document.getElementById('cn-books-btn').addEventListener('click', () => openDrawer('books'));
  mask.addEventListener('click', closeDrawer);
  drawer.querySelectorAll('.cn-drawer-tabs button').forEach((b) => b.addEventListener('click', () => switchTab(b.dataset.tab)));
  drawer.addEventListener('click', (e) => { if (e.target.tagName === 'A') closeDrawer(); });
  return { openDrawer, closeDrawer, switchTab };
}
