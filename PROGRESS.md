# PROGRESS · OpenStax-cn

## 当前状态
- 已完成：N001–N010 基础设施（workspace 2 CPU、cnb.yml、NPC 角色与接班、N001..N100 文档、静态站点骨架、段落锚定、biology-2e 3.3 Lipids 中文化）；N011 优先物化生逐页汉化接力（biology-2e 3-2-carbohydrates 44 块、3-4-proteins 55 块段落级中英对齐，Tester 验收通过，PR #3）
- 已完成：N012（仓库目录与数据契约 · 第 2 轮；data/registry|books|i18n|translations 与 src/modules 分层，PR #3 细粒度 44/55 块并入，check-data 段落级契约固化，Tester 分层验收通过，PR #4）
- 已完成：N013（2 CPU workspace 与 CI 门禁 · 第 2 轮；vscode/push 2 CPU 与 push 四份静态校验门禁固化于 check-relay.mjs，Tester 分层验收通过，main `aa47002`）
- 已完成：N014（NPC 角色与交替接班机制 · 第 2 轮；架构 v2 单调度 + 工作队列 + 自动合并，四角色与工作模式交接口径一致，PR #6 为 N013 唯一交付）
- 已完成：N015（定时巡检与 Issue 拆分规则 · 第 2 轮；crontab 15 分钟巡检与 `npc-pm-relay` 主锁、`rollover_comments: 120` / `max_comments_hard: 180` 承接 Issue 拆分规则复核，`check-relay.mjs` 门禁强化，#2 48/120 未达阈值无需滚动，四份 check 与 `node --check` 全绿）
- 已完成：N016（N1..N100 文档体系与进度看板 · 第 2 轮；归档为 v3 调度索引，基础设施已闭环，后续以词组批次推进翻译）
- 架构 v8：多 NPC 互相监督接力（Translator → Reviewer → Overseer），CI 只做静态校验/自动合并/记账；当前批次 D36-025（承接 Issue #389）
教材覆盖：biology-2e 13/495（2.63%）、concepts-biology 0/213（0.00%）、chemistry-2e 0/253（0.00%）、physics 0/374（0.00%）

## 接班机制
CI 自动派大批次 → Translator 一次翻完 36 页建 PR → 流水线自动合并 → CI 登记并派下一批（零 @、零交班评论、零状态 PR）。

## 更新记录
- 2026-12-23：初始化仓库、控制台、文档与首批内容。
- 2026-12-23：N011 完成 biology-2e 3.2 Carbohydrates 与 3.4 Proteins 段落级中英对齐；同步 translated_pages 1→3、PROGRESS.md 覆盖率；check-data / check-plan-docs / check-site / check-relay 全绿。
- 2026-12-23：N011 Tester 验收通过（PR #3 / #2，L1–L4 全绿，3/495 覆盖率 0.61%），标记 N011 完成并派 N012。
- 2026-12-23：N012 Tester 分层验收通过（PR #4 / #2，L1–L4 全绿，registry/toc translated_pages=3 与译文 1:1），标记 N012 完成并派 N013。
- 2026-12-23：N013 Dev 强化 .cnb.yml 的 vscode/push 2 CPU 与 push 四份静态校验门禁检查（check-relay.mjs），待 Tester 验收。
- 2026-12-23：N013 Tester 分层验收通过（main `aa47002`，L1–L4 全绿），PM 标记 N013 完成并派生 N014。
- 2026-12-23：N014 Tester 分层验收通过（PR #6 / #2，`f7a3928`，L1–L4 全绿），PM 标记 N013/N014 完成并派生 N015。
- 2026-12-23：N015 复核并强化 crontab/rollover 门禁（`tools/check-relay.mjs` 22 项全绿），#2 48/120 未达阈值不新建承接 Issue；同步 queue/heartbeat，PM 收口并派 N016。
- 2026-12-23：按用户最新口径升级架构 v3：不再按 N 轮转架构复核，改为词组批量翻译（每批 2 页、Closeout 合并后收尾、按词组 40..80 条评论新建承接 Issue）；`config.json`/`.cnb.yml`/`settings.yml`/`pm.md`/`closeout.md`/`batches.json`/`check-relay.mjs` 与 `pm-sync.mjs` 同步，N016 归档完成，下一词组 B001 待派。
- 2026-12-23：B001（biology-2e 3-1 Synthesis of Biological Macromolecules 16 块 + 3-5 Nucleic Acids 32 块）由 PR #25 合并至 main（`3b26daf`），en/zh 逐块 id 对齐、`translated_pages=5`、四份 check 与 `node --check` 全绿；Closeout 收尾完成，覆盖率 5/495（1.01%）。按词组滚动规则新建承接 Issue #26（承接自 #22），已派 B002。
- 2026-12-23：N014 复核强化 `.cnb/settings.yml` 四角色与工作模式交接口径（仅 PM 派工开启工作模式，执行角色一次交班 @PM 且不开工作模式；`tools/check-relay.mjs` 增补 `settings work-mode handoff` 断言，27 项全绿），四份 check 与 `node --check` 全绿；待 Tester 分层验收。
- 2026-12-23：B002（biology-2e 2-1 Atoms, Isotopes, Ions, and Molecules: The Building Blocks 79 块 + 2-2 Water 49 块）由 PR #28 合并至 main（`583f600`），en/zh 逐块 id 对齐、`translated_pages=7`、四份 check 与 `node --check` 全绿；Closeout 收尾完成，覆盖率 7/495（1.41%），`docs/ops/batches.json` 中 B002 标记 completed。
- 2026-12-23：B003（biology-2e `2-3-carbon` + `2-introduction`）由 PR #32 自动合并至 main（`6e52d53`），`translated_pages=9`；已关闭旧承接 Issue #2、#22，仅保留 #26 为单一活性承接 Issue，合并统一由流水线自动执行。
- 2026-12-23：B003（biology-2e `2-3-carbon` 36 块 + `2-introduction` 7 块）由 PR #32 合并至 main（`6e52d53`），en/zh 逐块 id 对齐、`translated_pages=9`、四份 check 与 `node --check` 全绿；Closeout 收尾完成，覆盖率 9/495（1.82%），`docs/ops/batches.json` 中 B003 标记 completed。
- 2026-12-23：Closeout 已交班 B003（PR #32 / main `6e52d53`），PM 核验合并结果与进度登记后推进下一词组 B004（`3-introduction` + `3-key-terms`），在 #26 以工作模式派发 Translator；#26 现 12 条评论，未达 40 条滚动下限。
- 2026-12-23：B004（biology-2e `3-introduction` + `3-key-terms`）由 PR #40 自动合并至 main（`a20ca5f`），已派 Closeout 收尾；#26 现 17 条评论，未达 40 条滚动下限。
- 2026-12-23：B004（biology-2e `3-introduction` 6 块 + `3-key-terms` 52 块）由 PR #40 合并至 main（`a20ca5f`），en/zh 逐块 id 对齐、`translated_pages=11`、四份 check 与 `node --check` 全绿；Closeout 收尾完成，覆盖率 11/495（2.22%），`docs/ops/batches.json` 中 B004 标记 completed。
- 2026-12-23：B004 收尾完成并交班（PR #40 / main `a20ca5f`），PM 核验合并结果与进度登记后推进下一词组 B005（`2-key-terms` + `2-chapter-summary`），在 #26 以工作模式派发 Translator；#26 现 22 条评论，未达 40 条滚动下限。

# diag
