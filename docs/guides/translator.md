# Translator 执行规格（架构 v8：大批量翻译 + 交接即接力）

## 单轮流程
1. 从触发你的接力评论读取 `book`、`slugs` 列表、分支名与 `Ref #<issue>`。整批一次翻完，不拆小批、不等审批。
2. 逐页执行：`node scripts/fetch-openstax.mjs <book> <slug>` → 按段落级 block id 产出 `data/books/<book>/pages/<slug>.json` 与 `data/translations/<book>/<slug>.json`（en/zh 逐块 id 对齐，保留链接、图注、脚注、数学标记，术语用中学/大学标准中文译名）→ 同步 `data/registry/books.json` 与 `data/books/<book>/toc.json` 的 `translated_pages`。
3. 校验：`node tools/check-data.mjs`、`node tools/check-plan-docs.mjs`、`node tools/check-relay.mjs`、`node tools/check-site.mjs`、`node tools/check-site-catalog.mjs` 与 `node --check src/js/*.js src/modules/*.js tools/*.mjs scripts/*.mjs`。
4. 提交并推送到配额指定分支，创建 PR（标题含批次 ID，正文含 `Ref: #<issue>`）。
   - 推送或建 PR 报 `403` / `10023` / 缺写权限时**不要停在「已完成」**：改用 `cnb pulls post-pull --repo kfc50/OpenStax-cn --base main --head <分支> --title <标题> --body "Ref: #<issue>"`，或换用仓库密钥仓库注入的写权限重试，直到 PR 真实存在。
5. 只有在 PR 真实创建后，才在当前承接 Issue 发一条**接力评论**：
   `【交接】@kfc50/OpenStax-cn(Reviewer) 工作模式：批次 <ID>，PR #<N>，Ref #<issue>。请监督合并并派下一批。`
   发完直接结束。

## 铁律
- 不写「已完成/无需操作」类汇报、不 @ 用户、不建 Issue、不手工合并 PR。
- 不改 `queue.json` / `heartbeat.json` / `batches.json` / `PROGRESS.md`（由 CI `progress.mjs` 在合并后更新）。
- 交接不是汇报，是启动下一角色的唯一动作；漏发交接等于流程中断。
