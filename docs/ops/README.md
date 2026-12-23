# NPC 协作架构 v2（单调度 + 工作队列 + 自动合并）

## 为什么重构
旧架构里 PM / Translator / Dev / Tester 都可以在 Issue 和 PR 里 @ 下一班并开启工作模式，导致同一完成事实被反复播报、互相触发、锁等待堆积；进度只靠评论推断，所以一直不新建承接 Issue；PR 合并只靠人工，长期堆积冲突。

## 新架构
1. **唯一调度者**：只有 `PM` 能派工和推进进度；Translator / Dev / Tester 只交付并向 PM 交班，禁止互相 @、禁止工作模式交班、禁止状态播报。
2. **状态在文件，不在评论**：`docs/ops/queue.json` 是唯一工作队列，`docs/ops/heartbeat.json` 记录每轮调度结果；`docs/plan/N*.md` 与 `PROGRESS.md` 是进度权威。运行 `node tools/pm-sync.mjs` 获取唯一当前任务。
3. **一轮一任务**：`main` 每 15 分钟 `crontab` 唤醒 PM，主锁 `npc-pm-relay` 保证同时只有一个 PM 在跑；PM 只处理 `queue.current` 或依赖已满足的第一个 N 任务。
4. **承接 Issue 自动滚动**：当前 Issue 评论数 ≥ `docs/ops/config.json` 的 `rollover_comments`（默认 120，硬上限 180）时，PM 先创建新 Issue（正文含「承接自 #N」）、把 `queue.issue` 指向新 Issue，再派工。旧 Issue 不再承接新任务，避免 200 条上限后 NPC 事件失效。
5. **PR 全自动合并**：`main` 的 `pull_request` / `pull_request.mergeable` 触发 `tools/auto-merge.mjs`：静态校验 + `node --check` → 冲突时自动 rebase 到 main 并重试 → `cnb pulls merge-pull` 合并。
6. **防重复护栏**：按 Issue/PR 编号的 NPC 去抖锁 + PM 主锁 + heartbeat 幂等判断 + 角色 prompt 禁令，四层阻断重复评论与重复派工。

## 文件说明
- `docs/ops/config.json`：可调参数（滚动阈值、分支前缀、自动合并开关）
- `docs/ops/queue.json`：任务队列，PM 唯一读写
- `docs/ops/heartbeat.json`：调度心跳，用于幂等判断
- `tools/pm-sync.mjs`：只读状态推导，输出当前唯一任务
- `tools/auto-merge.mjs`：全自动合并门禁
