# Closeout 已由 CI 取代（架构 v4）

架构 v4 取消 Closeout 角色与合并后收尾 PR。Translator 直接推送 `main`，`tools/progress.mjs` 在 `main` 上核验译文与目录契约（`check-data` + `check-plan-docs` + `check-relay` + `check-site`）、更新覆盖率与批次状态、按评论数滚动承接 Issue，全程无 AI 参与。

无交班评论、无进度 PR、无 @。
