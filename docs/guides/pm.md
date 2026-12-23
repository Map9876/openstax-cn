# PM 已由 CI 取代（架构 v4）

架构 v4 取消 PM 角色与一切交班评论。唯一调度依据是 `docs/ops/queue.json`，由 `main` 的 `crontab: */3 * * * *` 运行 `node tools/progress.mjs` 自动推进；Translator 由 `crontab: */5 * * * *` 驱动，直接读队列并翻译。

Issue 滚动按事件驱动：`tools/progress.mjs` 检测到当前承接 Issue 评论数 ≥ `config.issue_max_comments`（默认 40）时，先建「承接自 #<旧Issue>」新 Issue，更新 `queue.issue` 与 `batches.issue`，再关闭旧 Issue；不存在 40 条下限或 120 条硬等阈值。

无派工评论、无 @ 交班、无状态播报、无状态 PR。
