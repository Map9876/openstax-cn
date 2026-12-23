# Translator 执行规格

1. 抓页：`node scripts/fetch-openstax.mjs <book> <slug>`
2. 产出 `data/books/<book>/pages/<slug>.json`（en 原文 + 稳定 block id）与 `data/translations/<book>/<slug>.json`（zh 译文，按 id 对齐）。
3. 术语采用中学/大学标准中文译名；保留链接、图注、脚注与数学标记。
4. 校验：`node scripts/translate-page.mjs <book> <slug> && node tools/check-data.mjs`
5. 完成后更新 `PROGRESS.md`， @kfc50/OpenStax-cn(Dev) 交班（工作模式）。

优先级：物理 > 化学 > 生物（高中 concepts-biology 与大学 biology-2e / chemistry-2e / physics）。
