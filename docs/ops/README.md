# NPC 协作架构 v3（唯一调度 + 词组批量 + 合并后收尾 + 批量滚动）

## 为什么改
v2 把 100 张 N 文档当成 100 次派工，PM 陷在「复核架构 / 更新看板 / 建文档」循环里，实际翻译停摆；同时按单 N 建 Issue 太碎、按评论数被动滚动又太长。v3 改为**以词组交付为主、架构任务只做一次、合并后由收尾角色闭环、按词组新建 Issue**。

## 合并归属（谁合并）
合并**不是 NPC 手工做的**：`main` 的 `pull_request` / `pull_request.mergeable` 运行 `tools/auto-merge.mjs`，通过密钥仓库注入的写权限令牌完成校验、冲突自动 rebase 和 squash 合并。所有 NPC（PM / Translator / Dev / Tester / Closeout）一律不手工合并 PR，避免并发写冲突、重复合并和令牌泄露。NPC 侧的「禁止合并 PR」指的是禁止手工合并，与流水线全自动合并并不矛盾。

## 新架构
1. **唯一调度者**：只有 `PM` 能派工和推进进度；Translator / Dev / Tester / Closeout 只交付并向 PM 交班，禁止互相 @、禁止工作模式交班、禁止状态播报。
2. **状态在文件，不在评论**：`docs/ops/queue.json`（唯一工作队列）、`docs/ops/heartbeat.json`（每轮调度结果）、`docs/ops/batches.json`（词组批次与 Issue 映射）、`docs/plan/N*.md` 与 `PROGRESS.md` 是进度权威。运行 `node tools/pm-sync.mjs` 获取唯一当前任务。
3. **一轮一任务，词组批量**：`main` 每 15 分钟 `crontab` 唤醒 PM，主锁 `npc-pm-relay` 保证同时只有一个 PM 在跑。PM 只处理 `queue.current`；一次派工就是一个「词组」（默认 `batch_size: 2` 个 slide/pages，例：`biology-2e 3-1 + 3-5`），不再一轮只派基础设施。基础设施 N 文档已够用，仅在确有缺口时由 PM 直接修，不按 N 轮转。
4. **合并后收尾**：PR 由 `main` 的 `pull_request` / `pull_request.mergeable` 跑 `tools/auto-merge.mjs` 自动合并（校验 + rebase + 合并）。PR 合并后 PM 派 `Closeout` 复查合并结果、登记进度与覆盖率、把批次标记完成，再向 PM 交班。收尾后 PM 才推进下一个词组。
5. **按词组建 Issue（不按单 N、不硬等评论阈值）**：一个 Issue 承载 `batch_issue_min..batch_issue_max`（默认 40..80）条评论对应的词组量；当前 Issue 评论数 ≥ `batch_issue_min` 且新批次将使预计评论数 > `batch_issue_max`，或 ≥ `rollover_comments`（120，硬上限 180）时，PM 先创建新 Issue（正文首行「承接自 #<旧Issue>」），更新 `queue.issue` 与该批次 item.issue，再派工。旧 Issue 不再承接新任务。这样 Issue 长度适中，既不是每个 N 一个，也不会拖到上百条。
6. **单一活性承接 Issue**：`queue.issue` 对应的 Issue 是唯一可派工/交班的承接 Issue；新建承接 Issue 后关闭旧 Issue（如 #2、#22），旧 Issue 的后续评论不再触发派工或交班。
7. **防重复护栏**：按 Issue/PR 编号的 NPC 去抖锁 + PM 主锁 + heartbeat 幂等判断 + 角色 prompt 禁令，四层阻断重复评论与重复派工。

## 文件说明
- `docs/ops/config.json`：可调参数（词组大小、单 Issue 评论区间、滚动阈值、分支前缀、自动合并开关）
- `docs/ops/queue.json`：任务队列，PM 唯一读写
- `docs/ops/heartbeat.json`：调度心跳，用于幂等判断
- `docs/ops/batches.json`：词组批次与 Issue 映射（新架构的派工单位）
- `tools/pm-sync.mjs`：只读状态推导，输出当前唯一任务与下一词组
- `tools/auto-merge.mjs`：全自动合并门禁
