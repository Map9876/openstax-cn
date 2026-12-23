// 验收：NPC 协作架构 v2（2 CPU、单调度、工作队列、自动合并、角色护栏）
import fs from 'node:fs';
const read = (p) => fs.readFileSync(p, 'utf8');
const yml = read('.cnb.yml');
const settings = read('.cnb/settings.yml');
const cfg = JSON.parse(read('docs/ops/config.json'));
const queue = JSON.parse(read('docs/ops/queue.json'));
const hb = JSON.parse(read('docs/ops/heartbeat.json'));

const checks = [
  ['vscode 2 CPU', /vscode:[\s\S]*?runner:\s*\n\s*cpus:\s*2/.test(yml)],
  ['push 2 CPU', /push:[\s\S]*?runner:\s*\n\s*cpus:\s*2/.test(yml)],
  ['issue lock', /issue\.comment@npc:[\s\S]*?lock:/.test(yml)],
  ['pr lock', /pull_request\.comment@npc:[\s\S]*?lock:/.test(yml)],
  ['PM relay lock', /key:\s*npc-pm-relay/.test(yml)],
  ['crontab', /crontab:\s*\*\/15/.test(yml)],
  ['auto-merge pipeline', /pull_request[,\s\S]*?auto-merge-gate/.test(yml)],
  ['auto-merge API', /'merge-pull'/.test(read('tools/auto-merge.mjs')) && /auto-merge\.mjs/.test(yml)],
  ['queue config', cfg.rollover_comments > 0 && cfg.rollover_comments < 180 && cfg.auto_merge === true],
  ['queue state', Array.isArray(queue.items) && Object.hasOwn(queue, 'current') && Object.hasOwn(queue, 'issue')],
  ['heartbeat state', Object.hasOwn(hb, 'last_run_at') && Object.hasOwn(hb, 'last_action')],
  ['PM role', /name:\s*PM/.test(settings)],
  ['Translator role', /name:\s*Translator/.test(settings)],
  ['Dev role', /name:\s*Dev/.test(settings)],
  ['Tester role', /name:\s*Tester/.test(settings)],
  ['no self-dispatch', !/@kfc50\/OpenStax-cn\(Dev\).*交班/.test(settings.split('name: PM')[0])],
];
let bad = 0;
for (const [name, ok] of checks) { console.log((ok ? '✓ ' : '✗ ') + name); if (!ok) bad++; }
if (bad) { console.error(`check-relay: ${bad} error(s)`); process.exit(1); }
