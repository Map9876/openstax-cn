# NPC 协作架构 v7（签发式单次派工 + 唯一调度器 + 监督者 + 零汇报 + 大批量翻译）

## 为什么改到 v7
v6 的 `progress.mjs` 在构建目录里执行 `git add` / `cnb issues comment`，且判重只靠「先看评论再提交状态」的竞态窗口：多条 `chore(progress)` 并发覆盖 `heartbeat.json`，同批 B006 在 #26/#61 被连发 7 次；`pull_request.comment@npc` 还会唤起 NPC，进一步放大自激。

## v7 的硬约束（生产级防自激）
1. **唯一写者**：只有 `tools/progress.mjs` 可改 `queue.json` / `batches.json` / `heartbeat.json`、发派工、建关 Issue。启动时先 `git fetch origin main && git checkout -B main origin/main`，所有 git/cnb 操作指向 `$CNB_BUILD_WORKSPACE` 主仓库。
2. **先状态后副作用，签发式派工**：先把下一批与 `dispatch_receipt` 提交到 main，再用 `cnb issues comment --work-mode` 发一条 `【派工】`；成功后把 `comment_id` 与 `npc-observability/actions` 的 `create_time` 写回 main 作为签发凭据。
3. **派工门禁只认签发凭据**：`tools/dispatch-gate.mjs` 从 `origin/main` 读取 `batches.pending[0].dispatch_receipt`，逐项比对 `CNB_COMMENT_ID` / 批次 / Issue / 角色，并要求该次工作模式调用恰好一条。历史评论、重复评论、重放评论一律 `exit 1` 短路，不产生 AI 会话。
4. **并发安全**：`pull_request.merged` 与 `crontab: */10 * * * *` 共用 `npc-progress-sync` 全局锁（`wait: true`）；`issue.comment@npc` 锁 `wait: false`，拿不到锁直接退出，不排队堆积。
5. **零汇报与零自激**：`pull_request.comment@npc` 为 noop；所有 NPC 不评论、不 @、不手工合并 PR；NPC 自己的提交走 `push` 静态检查，不触发任何调度。
6. **承接 Issue 滚动**：按 `config.issue_max_comments`（默认 40）达阈值先建「承接自 #N」新 Issue、切 `queue.issue`、关闭旧 Issue；幂等。

## 事件链
`PR 合并` → `tools/progress.mjs`（核验译文 + 滚动 Issue + 签发唯一派工）→ `dispatch-gate` 校验 main 签发凭据 → `Dispatcher` 原样输出 → `Translator` 一次翻完 12 页建 PR → `tools/auto-merge.mjs` 自动合并 → 下一批。

## 文件说明
- `.cnb.yml`：2 CPU；`$` 静态检查与唯一 NPC 入口；`main` 下自动合并、合并后进度与 10 分钟兜底
- `.cnb/settings.yml`：Dispatcher / Translator / Closeout 三角色，零汇报
- `docs/ops/config.json`：`batch_size`（12）、`issue_max_comments`（40）、`dispatch_marker`、优先级书单
- `docs/ops/queue.json` / `batches.json` / `heartbeat.json`：CI 维护的唯一状态源；`batches[].dispatch_receipt` 为签发凭据
- `tools/dispatch-gate.mjs`：签发式派工门禁
- `tools/progress.mjs`：唯一调度器
- `tools/auto-merge.mjs`：PR 自动合并（密钥仓库注入令牌）

## 整站发现（site discovery）
- `node scripts/discover-site.mjs [--all] [--limit-books=N] [--dry-run]`：从 OpenStax CMS 书目 + REX `content.book.tree` 生成 `data/registry/site-catalog.json`，补齐 registry/toc 与 12 页/批待办队列。
- 站点目录主页 `#site` 读取 `site-catalog.json`，按学科 → 教材 → 章节展示整站目录；协调规则见 `docs/guides/site-discovery.md`。

## 监督者（每 10 分钟巡检）
- `tools/supervisor.mjs` 由 `crontab: */10 * * * *` 与 `api_trigger` 驱动，锁 `npc-supervisor`（`wait: true`），与进度同步串行。
- 读取当前承接 Issue 的评论、`npc-observability/actions` 与 `cnb build get-build-logs` 构建历史，以构建 `pending/running` 判定 Translator 在途（`obs.status=0` 只代表触发记录）；无在途且距最近活动超过 `supervisor.stale_minutes`（10 分钟）时，发一条非工作模式的 `【监督唤醒】 @kfc50/OpenStax-cn(Translator)` 评论，并写 `docs/ops/supervisor.json` 的 `last_wake` 签发凭据。
- `dispatch-gate` 只放行与 `last_wake` 精确匹配、且无在途 Translator 的那一次评论；`cooldown_minutes`（10 分钟）防止重复唤醒。监督者不建 PR、不改队列、不产生 AI 汇报。
