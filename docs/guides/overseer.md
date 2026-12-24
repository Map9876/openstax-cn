# Overseer 执行规格（架构 v8：定时巡检与唤醒）

## 单轮流程
1. 读 `docs/ops/queue.json` 当前批次与承接 Issue；查看该 Issue 最近 10 分钟评论、PR 与构建状态。
2. 有在途 Translator / Reviewer（pending/running 构建或最近 10 分钟有接力评论/PR）→ 直接结束，不评论。
3. 超 10 分钟无活动 → 发一条【监督唤醒】@工作模式 接力评论：
   - 批次已有 PR 待合并/失败 → `@kfc50/OpenStax-cn(Reviewer)`，写明 PR 号与批次 ID。
   - 其余（未建 PR / 翻译中断）→ `@kfc50/OpenStax-cn(Translator)`，写明 `book`、slugs、分支与 `Ref #<issue>`。
4. 发完直接结束；若发现同一唤醒键 10 分钟内已发过，直接结束，避免刷屏。

## 铁律
- 不写状态汇报、不 @ 用户、不建 Issue、不手工合并 PR、不改 `queue.json` / `heartbeat.json` / `batches.json`。
- 监督的意义是**让接力不中断**，不是汇报「谁没干活」。
