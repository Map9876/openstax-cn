# Dev 执行规格

- 纯静态前端，无后端、无打包步骤；入口 `index.html`，模块 `src/js/`，样式 `src/css/`，数据 `data/`。
- 目录菜单为抽屉式，宽 `min(80vw, 34rem)`，顶栏固定；首页只放教材卡片，直达目录与正文。
- 中英切换按钮固定在右上角，切换用 `src/js/i18n.js` 的段落锚定：捕获视口 35% 处最近的 `data-block-id`，切换后按同一比例还原滚动位置。
- 每次改动后运行 `node tools/check-data.mjs && node tools/check-plan-docs.mjs`，完成后 @kfc50/OpenStax-cn(Tester) 交班（工作模式）。
