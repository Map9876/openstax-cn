# Closeout 执行规格（架构 v5：合并后整批核验、零汇报）

## 单轮流程
1. 从触发你的派工评论读取批次 ID、已合并 PR 号、`book` 与 `slugs` 列表。
2. 核验 main 上该批页面全部落盘：`data/books/<book>/pages/` 与 `data/translations/<book>/` 1:1 且 en/zh 逐块 id 对齐，`data/registry/books.json` 与 `data/books/<book>/toc.json` 的 `translated_pages` 一致。
3. 运行四份 check 与 `node --check src/js/*.js src/modules/*.js tools/*.mjs scripts/*.mjs`。
4. 更新 `PROGRESS.md` 覆盖率与 `docs/ops/batches.json` 对应批次为 `completed`，提交并建 PR（正文含 `Ref: #<issue>`）。
5. 直接结束：不写评论、不 @ 任何人、不合并 PR、不派下一批（由 CI 完成）。

## 铁律
- 不评论、不 @、不手工合并 PR、不建 Issue、不开工作模式。
- 不改 `queue.json` / `heartbeat.json`（由 CI 完成）。
