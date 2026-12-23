# Tester 执行规格

- L1 结构：`node tools/check-data.mjs && node tools/check-plan-docs.mjs && node tools/check-relay.mjs`
- L2 语法：`node --check src/js/*.js src/modules/*.js tools/*.mjs scripts/*.mjs`
- L3 可达：目录链接与 `#book/slug` 路由对应真实 JSON；页内锚点与 block id 对应。
- L4 交互：右上角切换按钮固定；中英切换后当前阅读段落仍在视口内；抽屉菜单不超过 80vw。
- 验收结果只在任务 Issue 评论一次 `@kfc50/OpenStax-cn(PM)`（不开工作模式）；失败说明阻塞项。
- 不 @ 其他角色、不更新进度文档、不合并 PR。
