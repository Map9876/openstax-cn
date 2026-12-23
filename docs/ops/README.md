# NPC 协作架构 v4（单自驱 Translator + 零汇报 + CI 登记进度 + 事件驱动滚动）

## 为什么要改
旧架构一轮翻译要经 4 次 NPC 会话：调度 → 建 PR → 合并 → 收尾 → 再调度。每批产生多条 @ 评论与状态 PR，AI 大部分 token 花在互相传递「已完成」上，data 每几分钟才新增一页。

v4 把**信息传递全部移出 AI**：只有 `Translator` 一个执行角色，直接从 `docs/ops/queue.json` 读当前批次；翻完直接推 `main`；进度登记、Issue 滚动、下一批推进由 CI 里的 `tools/progress.mjs` 完成，全程零 @、零交班评论、零状态 PR。

## 架构
1. **唯一执行角色**：`main` 的 `"crontab: */5 * * * *"` 唤醒一次 `Translator`（锁 `npc-translator-loop`，`wait: false`），一次可翻 `max_pages_per_run` 页，翻完一页即推 `main`；不建 PR、不评论、不 @。
2. **无 AI 调度器**：没有调度/收尾/验收角色接力，也没有工作模式派工评论。`issue.comment@npc` 与 `pull_request.comment@npc` 是 noop，历史评论不再触发任何 AI 汇报。
3. **CI 自动记账**：`"crontab: */3 * * * *"` 跑 `node tools/progress.mjs`（锁 `npc-progress-sync`）。它对比 `main` 上的 `data/translations` 与 `data/books/*/pages`，自动更新 `registry/toc` 的 `translated_pages`、`PROGRESS.md` 覆盖率、`docs/ops/batches.json`、`docs/ops/queue.json` 与 `docs/ops/heartbeat.json`。
4. **事件驱动 Issue 滚动**：不设 40 条下限、不靠评论数触发。任一活性承接 Issue 评论数达到 `issue_max_comments`（默认 40）时，由 `tools/progress.mjs` 先建「承接自 #<旧Issue>」新 Issue、切换 `queue.issue` 与 `batches.issue`，再关闭旧 Issue；找不到令牌时只记 `rollover_pending`，下轮重试，绝不卡住翻译。
5. **流式翻译**：批次（`batch_size: 2`）仅用于组织队列；Translator 按页落地，不因凑齐词组或等合并而停顿。

## 文件说明
- `docs/ops/config.json`：可调参数（`issue_max_comments`、`relay_interval_minutes`、`batch_size`、`max_pages_per_run`）
- `docs/ops/queue.json`：唯一工作队列，CI 推进
- `docs/ops/heartbeat.json`：调度心跳，CI 写入
- `docs/ops/batches.json`：批次与承接 Issue 映射，CI 写入
- `tools/progress.mjs`：无 AI 进度登记与 Issue 滚动（CI 驱动）
- `tools/pm-sync.mjs`：只读状态推导，输出当前批次与下一词组
