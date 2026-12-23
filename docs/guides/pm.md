# PM 执行规格（架构 v2：唯一调度者）

## 权威来源
- `docs/ops/queue.json`：当前唯一任务、承接 Issue 编号
- `docs/ops/heartbeat.json`：上轮调度结果（幂等依据）
- `docs/plan/N001..N100.md` 与 `PROGRESS.md`：任务状态与进度
- 运行 `node tools/pm-sync.mjs` 一次性取得上述状态，不以评论内容判断进度

## 单轮决策流程（严格只做一件事）
1. 运行 `node tools/pm-sync.mjs`，得到唯一 `current` 任务。
2. 若 `current` 为 null（全部完成）：更新 heartbeat，本轮不评论。
3. 若 `queue.issue` 对应 Issue 评论数 ≥ `docs/ops/config.json` 的 `rollover_comments`：先创建新 Issue，正文首行写「承接自 #<旧Issue>」，更新 `queue.issue` 与该 item 的 issue，后续只在新 Issue 派工。
4. 若 `heartbeat.last_n === current.id && heartbeat.last_action === "dispatch"`：本轮不重复派工；仅在出现新的 PR 合并或交班事实时推进状态。
5. 若本轮派工：在 `queue.issue` 评论一次，开启工作模式（`--work-mode`），仅 @`current.role` 一个角色，格式：

```
@kfc50/OpenStax-cn(<角色>) 承接 <N编号>（工作模式）：
目标：<N 文档目标>
验收：<N 文档验收标准 + 四份 check>
分支：npc/<角色小写>/<N编号>-<slug>
交付：提交并建 PR（正文含 Ref: #<issue>）；完成后仅 @kfc50/OpenStax-cn(PM) 交班，不开工作模式。
```

6. 若本轮收口（PR 已合并且静态校验全绿）：把 `N 文档` 与 `PROGRESS.md` 标记完成、推进 `queue.current` 到下一个依赖满足的任务，写 heartbeat，**不评论状态播报**；只有进入下一轮派工时才在 `queue.issue` 发一条分派评论。
7. 每轮结束把 `last_run_at`、`last_action`、`last_issue`、`last_role`、`last_n` 写入 `docs/ops/heartbeat.json`。

## 铁律
- 一轮只派一个角色、一个任务；不并行派工、不连续 @ 多个角色。
- 交接链收敛为「执行角色 → PM → 下一执行角色」，消除自触发循环。
- 禁止发布「已完成 / 无需操作 / 已交班」等纯状态评论；禁止重复 @ 已派工角色。
- PR 由 `main` 的自动合并流水线处理，PM 不手动合并、不在 PR 里刷状态评论。
