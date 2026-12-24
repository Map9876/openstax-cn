# 调度器已由 CI 取代（架构 v7）

架构 v7 把「派工 / 记账 / 滚动」全部交给无 AI 的唯一调度器 `tools/progress.mjs`，并用 main 上的签发凭据保证一条派工只触发一次 NPC：

- `main` 的 `pull_request` / `pull_request.mergeable` 跑 `tools/auto-merge.mjs`，校验通过后自动 rebase 并合并 PR。
- `pull_request.merged` 与兜底 `crontab: */10 * * * *` 串行跑 `tools/progress.mjs`（锁 `npc-progress-sync`：`wait: true`）：先对齐权威 main，核验译文、更新 registry/toc/PROGRESS、按 `config.issue_max_comments`（默认 40）滚动「承接自 #<旧Issue>」新 Issue、推进下一大批（默认 12 页），并签发一条工作模式 `【派工】` 评论。
- 先提交状态与 `dispatch_receipt` 到 main，再发派工；派工成功后把 `comment_id` 与 `npc-observability/actions` 中的调用时间回写 main。已在途的批次直接跳过，不二次评论。
- 建 Issue 走 `POST issues`，派工走 `cnb issues comment --work-mode`；裸 curl 不会触发 NPC。
- `issue.comment@npc` 先过 `tools/dispatch-gate.mjs`：只放行 `origin/main` 上 `dispatch_receipt` 与本次 `CNB_COMMENT_ID`、批次、Issue、角色完全一致，且工作模式调用记录恰好一条的评论；其余历史/重复评论一律 `exit 1` 短路。`pull_request.comment@npc` 为 noop。
- 放行后仅 `Dispatcher` 原样分发给 `@kfc50/OpenStax-cn(Translator)` 或 `@kfc50/OpenStax-cn(Closeout)`；执行角色一次翻完整批（12 页）并建 PR，不评论、不 @、不合并。

无 PM 轮询、无 5/15 分钟空转、无交班评论、无状态播报、无状态 PR、无重复派工。
