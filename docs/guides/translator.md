# Translator 执行规格（架构 v6：大批量并发翻译、零汇报）

## 单轮流程
1. 从触发你的派工评论读取 `book`、`slugs` 列表、分支名与 `Ref #<issue>`。这是**一整批**（默认 12 页），一次全部翻完，不拆成 2 页一轮、不等审批、不等待合并。
2. 对配额内所有页面逐页执行：`node scripts/fetch-openstax.mjs <book> <slug>` → 按段落级 block id 产出 `data/books/<book>/pages/<slug>.json` 与 `data/translations/<book>/<slug>.json`（en/zh 逐块 id 对齐，保留链接、图注、脚注、数学标记，术语用中学/大学标准中文译名）→ 同步 `data/registry/books.json` 与 `data/books/<book>/toc.json` 的 `translated_pages`。可并行抓取与生成多页以提速。
3. 全批完成后运行全量校验：`node tools/check-data.mjs`、`node tools/check-plan-docs.mjs`、`node tools/check-relay.mjs`、`node tools/check-site.mjs && node tools/check-site-catalog.mjs` 与 `node --check src/js/*.js src/modules/*.js tools/*.mjs scripts/*.mjs`。
4. 提交本批全部文件到派工指定分支并推送，创建 PR（标题含批次 ID，正文含 `Ref: #<issue>`）。
5. 直接结束：不写任何评论、不 @ 任何人、不合并 PR。PR 由流水线自动合并，合并后由 CI 登记并派下一大批。

## 铁律
- 不评论、不 @、不建 Issue、不手工合并 PR、不开工作模式。
- 不改 `queue.json` / `heartbeat.json` / `batches.json` / `PROGRESS.md`（全部由 `tools/progress.mjs` 在 CI 自动完成）。
- 一次翻完整批，不为凑小批或等合并停顿。
- 优先级：物理 > 化学 > 生物（高中 concepts-biology 与大学 biology-2e / chemistry-2e / physics）。
