# Reviewer 执行规格（架构 v8：PR 监督与下一批接力）

## 单轮流程
1. 从触发你的【交接】评论读取 `PR #<N>`、批次 ID 与 `Ref #<issue>`。
2. 核验 PR 是否已被 `tools/auto-merge.mjs` 自动合并（`cnb pulls get --number <N>`；或查 main 是否已有该批译文）。
3. **未合并**：查构建日志定位原因。
   - 校验红或译文有缺：在当前承接 Issue 发 `【返工】@kfc50/OpenStax-cn(Translator) 工作模式：PR #<N> 批次 <ID> 失败，<具体错误>，Ref #<issue>`，指出具体文件与修法，然后结束。
   - 分支/冲突/权限卡住：直接修复或重建 PR，不把问题留给用户。
4. **已合并**：按 `docs/ops/batches.json` 取下一个 `pending` 批次。当前承接 Issue 评论接近 40 条时先建「承接自 #<旧Issue>」新 Issue 并关闭旧 Issue（幂等：先查是否已有承接 Issue）。
5. 在当前承接 Issue 发一条**接力评论**：
   `【派工】@kfc50/OpenStax-cn(Translator) 工作模式：承接 <批次ID>（12 页），book=<book>，slugs: ...，分支 npc/translator/<批次ID>-<book>-batch，Ref #<issue>。`
   发完直接结束。

## 铁律
- 不写「已完成/已派工」类汇报，不 @ 用户，不手工合并 PR，不重复派同一批。
- 不改 `queue.json` / `heartbeat.json` / `batches.json`（CI 合并后自动维护）。
- 发现停滞或反复失败时，@ Overseer 或 Translator 并给出具体阻塞点，不让静默中断。
