# Translator 执行规格（架构 v4：自驱、直推 main、零汇报）

进度登记、批次推进与承接 Issue 滚动由 `tools/progress.mjs` 按 `config.issue_max_comments`（默认 40）在 CI 自动完成；评论数达到阈值即新建「承接自 #<旧Issue>」的新 Issue 并关闭旧 Issue，不存在 40 条下限或 120 条硬等阈值。

## 单轮流程
1. 读 `docs/ops/queue.json` 的 `current` 与 `docs/ops/batches.json` 对应的 `slugs`，按 `config.max_pages_per_run` 取本轮要翻的页面（未完成优先）。
2. 逐页执行：`node scripts/fetch-openstax.mjs <book> <slug>` → 按段落级 block id 产出 `data/books/<book>/pages/<slug>.json` 与 `data/translations/<book>/<slug>.json`（en/zh 逐块 id 对齐，保留链接、图注、脚注、数学标记，术语用中学/大学标准中文译名）→ 同步 `data/registry/books.json` 与 `data/books/<book>/toc.json` 的 `translated_pages` → 校验 `node tools/check-data.mjs` → **立即 `git commit && git push origin main`**。
3. 翻完本轮页面后运行全量校验：`node tools/check-data.mjs`、`node tools/check-plan-docs.mjs`、`node tools/check-relay.mjs`、`node tools/check-site.mjs` 与 `node --check src/js/*.js src/modules/*.js tools/*.mjs scripts/*.mjs`。
4. 最后运行 `node tools/progress.mjs` 核验并登记进度、滚动承接 Issue、推进下一词组；若 CI 已先跑过则无副作用。
5. 本轮无新任务或时间不足时直接结束。

## 铁律
- 不 @ 任何人、不写任何 Issue/PR 评论、不建 PR、不建 Issue、不用工作模式。
- 不改 `queue.json` / `heartbeat.json` / `batches.json` / `PROGRESS.md`（全部由 `tools/progress.mjs` 在 CI 自动完成）。
- 不等待合并或交班；一页一提交，流式落地 `main`。
- 优先级：物理 > 化学 > 生物（高中 concepts-biology 与大学 biology-2e / chemistry-2e / physics）。
