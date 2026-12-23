# Closeout 执行规格（PR 合并后收尾）

PR 由 `main` 的自动合并流水线合并后，PM 派 Closeout 做一次收尾，闭环「合并 → 登记 → 下一词组」。

## 职责
1. 核验已合并 PR 的改动确实落在 main：目录/译文/registry/toc 计数一致、四份 check 与 `node --check` 全绿。
2. 更新 `PROGRESS.md` 的覆盖率、本批次交接记录，并同步 `docs/ops/batches.json` 中该批次 `state=completed`。
3. 只在任务 Issue 评论一次 `@kfc50/OpenStax-cn(PM)` 交班（不开工作模式，不带其他 @），附批次 ID 与已合并 PR 号。

## 禁止
- 不写代码、不合并 PR、不派下一批、不更新 `queue.json` 或 `heartbeat.json`（由 PM 负责）。
- 不发布「已完成 / 无需操作」类纯状态播报，不 @ 其他角色。
