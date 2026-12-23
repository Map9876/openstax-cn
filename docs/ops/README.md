# NPC 协作架构 v5（事件驱动多角色接力 + 零汇报 + 大批量并发翻译）

## 为什么要改
v3 一轮只翻 2 页，要经过 PM 派工 → Translator 建 PR → 合并 → Closeout 收尾 → PM 再派，AI 大部分 token 花在互相传话；
v4 改成单 Translator 由 5 分钟 crontab 空转驱动，触发延迟、且没有任务传递。

v5 保留原来的多角色接力，但**全部由事件驱动、零汇报、大批量**：
- 翻译一批 = 12 页（可在 `config.batch_size` 调整），Translator 一次翻完一整批再建 PR，不再「翻一点等十分钟审批」。
- 合并由流水线完成，合并事件立即触发 CI 登记并派下一批，无需定时轮询等待。

## 架构
1. **事件驱动入口**：`issue.comment@npc` 先跑 `tools/dispatch-gate.mjs`，只放行当前 `queue.issue` 上带 `【派工】` 的工作模式派工评论；其余历史评论一律 exit 1 短路，不产生 AI 汇报。
2. **角色**：`Dispatcher` 路由 → `Translator` 整批翻译建 PR → 流水线自动合并 → `Closeout` 合并后核验登记（按需）。执行角色只交付代码/PR，不评论、不 @、不合并。
3. **CI 记账与派工**：`pull_request.merged` 与兜底 `crontab: */30 * * * *` 跑 `tools/progress.mjs`：核验译文与目录契约 → 更新 registry/toc/PROGRESS.md → 评论数达 `issue_max_comments`（默认 40）时先建「承接自 #<旧Issue>」新 Issue、切 `queue.issue`、关旧 Issue → 推进下一批并以工作模式发一条派工评论。
4. **自动合并**：`pull_request` / `pull_request.mergeable` 用密钥仓库注入的令牌跑 `tools/auto-merge.mjs`，四份 check + 冲突自动 rebase + squash 合并。

## 文件说明
- `docs/ops/config.json`：`batch_size`（默认 12）、`issue_max_comments`（40）、`dispatch_marker`、优先级书单
- `docs/ops/queue.json` / `batches.json` / `heartbeat.json`：CI 维护的唯一状态源
- `tools/dispatch-gate.mjs`：派工门禁（去抖、防历史评论触发）
- `tools/progress.mjs`：无 AI 进度登记、Issue 滚动与派工
- `tools/auto-merge.mjs`：PR 自动合并
