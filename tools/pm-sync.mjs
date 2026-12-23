// PM 调度状态机：从 docs/plan/N*.md + PROGRESS.md 推导唯一当前任务，输出结构化决策
import fs from 'node:fs';
import path from 'node:path';

const root = process.cwd();
const read = (p) => fs.readFileSync(path.join(root, p), 'utf8');
const json = (p) => JSON.parse(read(p));

const cfg = json('docs/ops/config.json');
const queue = json('docs/ops/queue.json');
const heartbeat = json('docs/ops/heartbeat.json');
const progress = read('PROGRESS.md');

const tasks = [];
for (let i = 1; i <= 100; i++) {
  const id = `N${String(i).padStart(3, '0')}`;
  const file = `docs/plan/${id}.md`;
  const text = read(file);
  const status = text.match(/^- 状态：(.+)$/m)?.[1]?.trim() || '待处理';
  const role = text.match(/^- 负责角色：@?(.+)$/m)?.[1]?.trim() || 'Dev';
  const depends = (text.match(/^- 依赖：(.+)$/m)?.[1] || '').trim();
  const depNum = depends.match(/N(\d+)/)?.[1];
  tasks.push({ id, file, status, role, depends: depNum ? `N${depNum.padStart(3, '0')}` : null, title: text.split('\n')[0].replace(/^# /, '') });
}
const done = (t) => t.status.startsWith('已完成');
const pending = tasks.filter((t) => !done(t));
const current = pending.find((t) => queue.current === t.id) || pending.find((t) => !t.depends || done(tasks[Number(t.depends.slice(1)) - 1]));
const doneIds = tasks.filter(done).map((t) => t.id);
const blocking = pending.filter((t) => t.depends && !done(tasks[Number(t.depends.slice(1)) - 1])).map((t) => t.id);

console.log(JSON.stringify({
  config: cfg,
  queue_issue: queue.issue ?? null,
  heartbeat,
  done_count: doneIds.length,
  done_last: doneIds[doneIds.length - 1] || null,
  current,
  next_pending: pending.slice(0, 5).map((t) => t.id),
  blocking,
  progress_head: progress.split('\n').slice(0, 8).join('\n'),
}, null, 2));
