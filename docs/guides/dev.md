# Dev 执行规格

- 纯静态前端，无后端、无打包步骤；入口 `index.html`，模块 `src/js/` 与 `src/modules/`，样式 `src/css/`，数据 `data/`。
- 目录菜单为抽屉式，宽 `min(80vw, 34rem)`，顶栏固定；首页只放教材卡片，直达目录与正文。
- 中英切换按钮固定在右上角，切换用 `src/js/i18n.js` 的段落锚定：捕获视口 35% 处最近的 `data-block-id`，切换后按同一比例还原滚动位置。
- 每次改动后运行 `node tools/check-data.mjs && node tools/check-plan-docs.mjs && node tools/check-relay.mjs && node tools/check-site.mjs`。
- 提交到 PM 指定分支并建 PR，正文含 `Ref: #<issue>`；完成后只在任务 Issue 评论一次 `@kfc50/OpenStax-cn(PM)` 交班（不开工作模式）。
- 不 @ 其他角色、不更新进度文档、不合并 PR；PR 由流水线自动合并，冲突时按流水线提示 rebase 源分支。
