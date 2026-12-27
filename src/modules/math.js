// 公式排版：OpenStax 页面内嵌 MathML（及 LaTeX 定界符）交由 MathJax 渲染，
// 中文译文缺公式时从同段英文块补齐，避免化学/物理表达式丢失。
let queue = Promise.resolve();

export function typesetMath(root = document.body) {
  if (!root || !window.MathJax?.typesetPromise) return;
  queue = queue.then(() => window.MathJax.typesetClear([root]))
    .then(() => window.MathJax.typesetPromise([root]))
    .catch(() => {});
  return queue;
}
