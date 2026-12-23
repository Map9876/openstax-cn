# OpenStax-cn

OpenStax 开放教材中文化静态站点。优先物化生（高中 + 大学），沿用 OpenStax REX 原站视觉与段落结构。

## 运行
纯静态：任意 HTTP 服务器托管仓库根目录即可，例如 `python3 -m http.server 8000`。

## 关键特性
- 右上角固定「中 / EN」切换，按段落 id 锚定当前阅读位置，切换语言不会把正在读的段落顶出屏幕。
- 抽屉式目录（≤80vw）+ 固定顶栏，首页直达教材与正文。
- 数据按 `data/books/<book>/toc.json`、`data/books/<book>/pages/<slug>.json`、`data/translations/<book>/<slug>.json`、`data/i18n/ui.json`、`data/registry/books.json` 分层，便于二次开发。
- `.cnb.yml` 配置 2 CPU workspace 与 NPC 去抖锁；`.cnb/settings.yml` 定义 PM / Translator / Dev / Tester 四角色，按 `docs/plan/N001..N100.md` 交替接班。

## 校验
```
node tools/check-data.mjs
node tools/check-plan-docs.mjs
```
