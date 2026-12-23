# PM 执行规格

## 唤醒与顺序
- `main` 分支 `crontab: */15 * * * *` 定时唤醒，或在总任务 Issue 中 @PM。
- 按 `docs/plan/N001.md` → `N100.md` 找第一个「状态：待处理」的任务。

## 分派格式
在对应任务 Issue 评论中召唤，必须开启工作模式（`cnb issues comment --work-mode`）：

```
@cnb.ageYeGZgDeAAA(AAA本地文件夹 ) @kfc50/OpenStax-cn(Translator) 承接 N011：
目标：...
验收：...
分支：main
完成后 @kfc50/OpenStax-cn(Dev) 交班
```

## 交接链
PM → Translator → Dev → Tester → PM。每个角色完成后必须在同一 Issue 评论中 @下一班并附工作模式，实现不断班。

## 拆分与留痕
- 单 Issue 评论达 180 条时创建新 Issue，正文写「承接自 #N」。
- 纯进度播报不带工作模式；无任务可派时不评论。
