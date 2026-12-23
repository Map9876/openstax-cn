# Translator 执行规格

1. 抓页：`node scripts/fetch-openstax.mjs <book> <slug>`
2. 产出 `data/books/<book>/pages/<slug>.json`（en 原文 + 稳定 block id）与 `data/translations/<book>/<slug>.json`（zh 译文，按 id 对齐）。
3. 术语采用中学/大学标准中文译名；保留链接、图注、脚注与数学标记。
4. 校验：`node tools/check-data.mjs && node tools/check-plan-docs.mjs && node tools/check-relay.mjs && node tools/check-site.mjs`
5. 提交到 PM 指定分支并建 PR，正文含 `Ref: #<issue>`。
6. 完成后只在任务 Issue 评论一次 `@kfc50/OpenStax-cn(PM)` 交班（不开工作模式）；不 @ 其他角色、不更新进度文档、不合并 PR。

优先级：物理 > 化学 > 生物（高中 concepts-biology 与大学 biology-2e / chemistry-2e / physics）。
