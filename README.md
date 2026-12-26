# OpenStax-cn

OpenStax 开放教材中文化静态站点。优先物化生（高中 + 大学），沿用 OpenStax REX 原站视觉与段落结构。

- **在线预览（GitHub Pages）**：https://map9876.github.io/openstax-cn/
- **CNB 仓库（翻译主仓）**：https://cnb.cool/kfc50/OpenStax-cn/
- **GitHub 镜像仓库**：https://github.com/Map9876/openstax-cn

每次 CNB `main` 有新译文推送，流水线自动把站点同步到 GitHub 的 `main` 与 `gh-pages` 分支，Pages 前端实时更新。首页为紧凑高密度导航：已翻译的物化生置顶并打勾，其余按待译状态显示 ☐，随翻译进度自动更新。

## 运行
纯静态：任意 HTTP 服务器托管仓库根目录即可，例如 `python3 -m http.server 8000`。

## 关键特性
- 首页紧凑导航：按「物理 / 化学 / 生物」优先置顶已译教材，带勾选状态、进度条与章节直达；`data/registry/books.json` 与 `site-catalog.json` 驱动，自动更新。
- 右上角固定「中 / EN」切换，按段落 id 锚定当前阅读位置，切换语言不会把正在读的段落顶出屏幕。
- 抽屉式目录（≤80vw）+ 固定顶栏，首页直达教材与正文。
- 数据按 `data/books/<book>/toc.json`、`data/books/<book>/pages/<slug>.json`、`data/translations/<book>/<slug>.json`、`data/i18n/ui.json`、`data/registry/books.json` 分层，便于二次开发。
- `.cnb.yml` 配置 2 CPU workspace、NPC 去抖锁、PR 全自动合并、兼容层自动重建、GitHub 实时镜像；`.cnb/settings.yml` 定义 Translator / Reviewer / Overseer / Closeout，协作架构见 `docs/ops/README.md`。
- 全站兼容层自动流水线：`node scripts/rebuild-compat.mjs` 为所有已译教材重建导航译名、图索引、站内路由表与搜索索引，只读译文层、不占翻译 NPC 工时；主线翻译与兼容层巡检在 #1 / #484 分线运行。

## 校验
```
node tools/check-data.mjs
node tools/check-plan-docs.mjs
node tools/check-relay.mjs
node tools/check-site.mjs
node tools/check-site-catalog.mjs
```
