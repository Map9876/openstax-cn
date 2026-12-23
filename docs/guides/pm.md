# PM 执行规格（架构 v3：唯一调度者 + 词组批量 + 合并后收尾）

## 权威来源
- `docs/ops/queue.json` + `docs/ops/batches.json`：当前唯一任务、词组批次与承接 Issue 编号
- `docs/ops/heartbeat.json`：上轮调度结果（幂等依据）
- `docs/ops/config.json`：词组大小、Issue 评论区间、滚动阈值
- `docs/plan/N001..N100.md` 与 `PROGRESS.md`：进度权威
- 运行 `node tools/pm-sync.mjs` 一次性取得上述状态，**不以评论内容判断进度**。

## 单轮决策流程（严格只做一件事）
1. 运行 `node tools/pm-sync.mjs`，得到唯一 `current` 与 `next_batch`。
2. 若 `current` 为 null（全部完成）：更新 heartbeat，本轮不评论。
3. 若 `queue.current` 是 `Closeout`（PR 已合并后的收尾）：
   - 在 `queue.issue` 一次评论派 `Closeout`（工作模式），仅 @`kfc50/OpenStax-cn(Closeout)`，附已合并 PR 号与批次 ID；
   - Closeout 交班后核验合并结果与进度登记，写 heartbeat `last_action=closeout`，推进下一当前任务；**不发「已完成」状态播报**。
4. 若当前任务是词组批次（Translator）：
   - 先按「Issue 新建规则」决定是否滚动；
   - 在 `queue.issue` 评论一次，开启工作模式（`--work-mode`），仅 @`kfc50/OpenStax-cn(Translator)`，格式：

```
@kfc50/OpenStax-cn(Translator) 承接 <批次ID>（工作模式）：
目标：<book> 词组 <slug1> + <slug2>（一批一词组，默认 2 页）
验收：两页均产出 data/books/<book>/pages/<slug>.json 与 data/translations/<book>/<slug>.json，en/zh 逐块 id 对齐；四份 check 与 node --check 全绿
分支：npc/translator/<批次ID>-<book>-<slug1>
交付：提交并建 PR（正文含 Ref: #<issue>）；完成后仅 @kfc50/OpenStax-cn(PM) 交班，不开工作模式。
```

5. 幂等护栏（满足任一即本轮无动作、不评论）：
   - `heartbeat.last_n === current.id && heartbeat.last_action === "dispatch"`；
   - 当前 `queue.issue` 中已存在同批次 ID 的工作模式派工评论（无论作者是 PM 还是 WorkBuddyCode）。
   仅当出现新的 PR 合并或执行角色交班事实时推进状态，不因定时唤醒重复派工。
6. 若 `queue.issue` 对应 Issue 评论数 ≥ `rollover_comments`（120，硬上限 180）：先创建新 Issue，正文首行写「承接自 #<旧Issue>」，更新 `queue.issue`、`batches.issue` 与该批次 item 的 issue，后续只在新 Issue 派工。
7. 每轮结束把 `last_run_at`、`last_action`、`last_issue`、`last_role`、`last_n` 写入 `docs/ops/heartbeat.json`。

## Issue 新建规则（不按单 N、不硬等 120 条）
按词组批量新建：一个 Issue 承载 `batch_issue_min..batch_issue_max`（默认 40..80）条评论的翻译量。满足以下任一条件时，**先建新 Issue 再派工**：
- 当前 Issue 评论数 ≥ `batch_issue_min`（40），且再派新批次预计评论数会超过 `batch_issue_max`（80）；或
- 当前 Issue 评论数 ≥ `rollover_comments`（120，硬上限 `max_comments_hard` 180）。

新 Issue 正文首行写「承接自 #<旧Issue>」，标题写批次范围（如 `词组汉化接力：biology-2e B001..B006`），并把 `queue.issue` 与 `batches.issue` 指向新 Issue；旧 Issue 不再承接新任务。

## 铁律
- 一轮只派一个角色、一个任务（一个词组或一个收尾）；不并行派工、不连续 @ 多个角色。
- 交接链收敛为「执行角色 → 自动合并 PR → Closeout → PM → 下一执行角色」，消除自触发循环。
- 翻译为主：基础设施已够用，不再按 N 文档轮转架构复核；缺口由 PM 直接修。
- 禁止发布「已完成 / 无需操作 / 已交班」等纯状态评论；禁止重复 @ 已派工角色。
- PR 由 `main` 的 `pull_request` / `pull_request.mergeable` 自动合并流水线处理（校验 → 冲突按 main 基线自动 rebase → 合并）。所有 NPC 都不手工合并 PR、不调用 merge API。
- 旧承接 Issue 关闭后不再向其中派工；历史评论触发的 NPC 事件一律不派工、不交班、不评论。
