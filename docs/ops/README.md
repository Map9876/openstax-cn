# NPC 协作架构 v8（多 NPC 互相监督 + 零脚本监督）

## 为什么回到互相 @
v7 把派工、判重、在途判定全写成 MJS 脚本 + 签发凭据门禁，结果脚本之间互相打架（锁占用、凭据时间错位、失败构建误判在途），NPC 一次翻译完却推不上去、也没人接下一批，连续停摆 20~40 分钟。

v8 把调度权交回 NPC，CI 只保留机械工作：
1. `push` 五份静态校验；
2. `pull_request` / `pull_request.mergeable` 跑 `tools/auto-merge.mjs` 自动合并；
3. `pull_request.merged` 跑 `tools/progress.mjs` 核验译文、更新 registry/toc/PROGRESS、按 40 条评论阈值滚动承接 Issue。

## NPC 接力链（互相 @，不中断）
- `Translator`：一次翻完一批 36 页，建 PR 后在承接 Issue 发 `【交接】@kfc50/OpenStax-cn(Reviewer)` 工作模式评论。
- `Reviewer`：确认 PR 合并后发 `【派工】@kfc50/OpenStax-cn(Translator)` 工作模式评论派下一批；未合并则定位原因并 `@Translator` 返工。
- `Overseer`：每 10 分钟定时巡检；超 10 分钟无活动发 `【监督唤醒】`@工作模式 催活，有在途则直接结束不评论。
- `Closeout`：按需核验合并质量。

`issue.comment@npc` 与 `pull_request.comment@npc` 均按 Issue/PR 编号上锁（`wait: true, cancel-in-wait: true`），突发多条评论自动收敛成一轮，不排队堆积、不重复自激。

## 文件说明
- `.cnb.yml`：2 CPU、NPC 事件锁、PR 自动合并、合并后记账、Overseer 巡检、整站发现
- `.cnb/settings.yml`：Translator / Reviewer / Overseer / Closeout 四角色
- `docs/guides/translator.md` / `reviewer.md` / `overseer.md`：接力规格
- `docs/ops/config.json`：批次大小、Issue 滚动阈值、监督间隔
- `docs/ops/queue.json` / `batches.json` / `heartbeat.json`：CI 合并后维护的唯一状态源
- `tools/progress.mjs`：合并后记账（不派工、不唤醒 NPC）
- `tools/auto-merge.mjs`：PR 自动合并（密钥仓库注入令牌）

## 整站发现
`node scripts/discover-site.mjs [--all]` 从 OpenStax CMS 书目 + REX `content.book.tree` 生成 `data/registry/site-catalog.json` 并补齐队列；每日 04:00 自动刷新。
