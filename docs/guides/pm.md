# 调度器已由 CI 取代（架构 v6）

架构 v6 恢复事件驱动的多角色接力，但把「派工 / 记账 / 滚动」全部交给无 AI 的唯一调度器 `tools/progress.mjs`：

- `main` 的 `pull_request` / `pull_request.mergeable` 跑 `tools/auto-merge.mjs`，校验通过后自动 rebase 并合并 PR。
- `pull_request.merged` 与兜底 `crontab: */30 * * * *` 串行跑 `tools/progress.mjs`（锁 `npc-progress-sync`：`wait: true`）：核验 main 译文、更新 registry/toc/PROGRESS、按 `config.issue_max_comments`（默认 40）滚动「承接自 #<旧Issue>」新 Issue、推进下一大批（默认 12 页），并以工作模式在 `queue.issue` 发一条 `【派工】` 评论。
- 先提交状态到 main，再发外部副作用；派工判重只认带 `statuses.npc` 的真实工作模式评论，滚动后重读当前 Issue 评论。
- 建 Issue 走 `POST issues`，派工走 `cnb issues comment --work-mode`；裸 curl 发评论不会触发 NPC。
- `issue.comment@npc` / `pull_request.comment@npc` 先过 `tools/dispatch-gate.mjs`：仅放行事实时有效、带 `【派工】`、工作模式的派工评论，历史交班与「已完成」类评论直接短路退出，不产生任何 AI 汇报。
- 放行后由 `Dispatcher` 角色原样分发给 `@kfc50/OpenStax-cn(Translator)` 或 `@kfc50/OpenStax-cn(Closeout)`；执行角色一次翻完整批（12 页）并建 PR，不评论、不 @、不合并。

无 PM 轮询、无 5/15 分钟空转、无交班评论、无状态播报、无状态 PR。
