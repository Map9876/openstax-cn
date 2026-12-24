# 协作架构 v8（多 NPC 互相监督 + 零脚本监督）

调度权交回 NPC，CI 只保留三件机械工作：
1. `push` 跑五份静态校验；
2. `pull_request` / `pull_request.mergeable` 跑 `tools/auto-merge.mjs` 自动合并；
3. `pull_request.merged` 跑 `tools/progress.mjs` 核验译文、更新 registry/toc/PROGRESS、滚动承接 Issue。

接力由 NPC 互相 @ 完成，不经过签发门禁：
- `Translator` 一次翻完 12 页建 PR → 在承接 Issue 发 `【交接】@kfc50/OpenStax-cn(Reviewer)`（工作模式）；
- `Reviewer` 确认 PR 合并 → 发 `【派工】@kfc50/OpenStax-cn(Translator)`（工作模式）派下一批；
- `Overseer` 每 10 分钟巡检，发现停滞超 10 分钟发 `【监督唤醒】`@工作模式 催活；
- `Closeout` 按需核验合并质量。

`issue.comment@npc` 与 `pull_request.comment@npc` 都按 Issue/PR 编号上锁（`wait: true, cancel-in-wait: true`），并发评论自动收敛成一轮，不会出现多条同时跑或历史评论排队自激。

没有签发凭据、`dispatch-gate`、监督脚本；唯一保留的状态脚本是合并后的 `progress.mjs`，它不唤醒 NPC、不派工，只记账。
