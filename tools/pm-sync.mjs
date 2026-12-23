// PM 调度状态机（v3）：从队列/批次/进度推导唯一当前任务与下一词组
import fs from 'node:fs';
import path from 'node:path';

const root = process.cwd();
const read = (p) => fs.readFileSync(path.join(root, p), 'utf8');
const json = (p) => JSON.parse(read(p));

const cfg = json('docs/ops/config.json');
const queue = json('docs/ops/queue.json');
const batches = json('docs/ops/batches.json');
const heartbeat = json('docs/ops/heartbeat.json');
const progress = read('PROGRESS.md');

const pendingBatches = (batches.pending || []).filter((b) => b.state !== 'completed');
const currentBatch = pendingBatches.find((b) => b.id === batches.current)
  || pendingBatches.find((b) => b.issue === (queue.issue ?? batches.issue))
  || pendingBatches[0] || null;

const items = queue.items || [];
const current = items.find((x) => x.id === queue.current && x.state !== 'completed')
  || items.find((x) => x.state === 'pending' || x.state === 'dispatched')
  || null;

console.log(JSON.stringify({
  config: cfg,
  queue_issue: queue.issue ?? null,
  heartbeat,
  current,
  next_batch: currentBatch,
  completed_batches: (batches.completed || []).length,
  pending_batches: pendingBatches.length,
  progress_head: progress.split('\n').slice(0, 10).join('\n'),
}, null, 2));
