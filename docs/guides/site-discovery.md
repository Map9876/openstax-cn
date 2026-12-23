# 整站发现与协调口径

## 站点目录从哪来（不靠猜）
`scripts/discover-site.mjs` 自动发现整站，不硬编码：
1. OpenStax CMS 书目：`https://openstax.org/apps/cms/api/v2/pages?type=books.Book&limit=20&offset=N`（当前 130 本，含 `webview_rex_link` 与学科）。
2. 每本 REX 页的 `window.__PRELOADED_STATE__.content.book.tree`：真实章节树与全部页面 slug。
3. 产出 `data/registry/site-catalog.json`（全站目录主页数据源）、补齐 `data/registry/books.json` 与 `data/books/<book>/toc.json`，并把缺页按 12 页/批追加到 `docs/ops/batches.json`。

用法：`node scripts/discover-site.mjs --limit-books=8`（快验）、`node scripts/discover-site.mjs --all`（整站全量）、`--dry-run`（只发现不写文件）。

## 协调职责分工
- 整站发现由脚本（CI/手动）做，确定性、零 token；发现结果落地文件，不做状态播报。
- 翻译调度沿用现有唯一调度器 `tools/progress.mjs`：按 `docs/ops/batches.json` 顺序签发 `【派工】`，Translator 一次翻完 12 页建 PR，流水线自动合并，合并后继续下一批。
- 优先级：物理 > 化学 > 生物（高中/大学）→ 数/语/英等其余学科 → 全站；新发现的批次追加在现有 4 本主教材待办之后，不打断正在跑的链。
- 目录主页：`#site` 或首页「全站目录主页」入口，按学科 → 教材 → 章节/页直达，可展开查看已翻译页数。

## 扩站步骤
1. `node scripts/discover-site.mjs --all` 生成全站目录与批次。
2. 四份 check + `node --check` 全绿后合入 main。
3. 现有调度链自动按队列推进，无需新建 NPC 或改架构。
4. `.cnb.yml` 的 `crontab: 0 4 * * *` 每天自动跑一次 `--all` 刷新全站目录与待办，无需人工维护。
