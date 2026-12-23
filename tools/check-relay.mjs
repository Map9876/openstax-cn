// 验收：NPC 接力配置、2 CPU、push 静态校验门禁与角色齐备
import fs from 'node:fs';

const yml = fs.readFileSync('.cnb.yml', 'utf8');
const settings = fs.readFileSync('.cnb/settings.yml', 'utf8');

const sections = (text, indent) => {
  const result = new Map();
  let key = null;
  let buf = [];
  for (const line of text.split(/\r?\n/)) {
    const m = line.match(new RegExp(`^ {${indent}}([^\\s#][^:]*):\\s*(.*)$`));
    if (m) {
      if (key !== null) result.set(key, buf.join('\n'));
      key = m[1];
      buf = [m[2] ? line : ''];
    } else if (key !== null) buf.push(line);
  }
  if (key !== null) result.set(key, buf.join('\n'));
  return result;
};

const root = sections(yml, 0);
const check = (name, ok) => { console.log((ok ? '✓ ' : '✗ ') + name); if (!ok) bad++; };
let bad = 0;
const shared = sections(root.get('$') || '', 2);
const vscode = shared.get('vscode') || '';
const push = shared.get('push') || '';
const checks = [
  ['vscode 2 CPU', /runner:\s*\n\s*cpus:\s*2/.test(vscode)],
  ['push 2 CPU', /runner:\s*\n\s*cpus:\s*2/.test(push)],
  ['push fail-fast', /set -e/.test(push)],
  ['push static checks', ['check-data', 'check-plan-docs', 'check-relay', 'check-site']
    .every((n) => push.includes(`node tools/${n}.mjs`))],
  ['issue lock', /lock:\s*\n\s*key:/.test(shared.get('issue.comment@npc') || '')],
  ['issue lock no cancel-in-wait', /cancel-in-wait:\s*false/.test(shared.get('issue.comment@npc') || '')],
  ['pr lock', /lock:\s*\n\s*key:/.test(shared.get('pull_request.comment@npc') || '')],
  ['pr lock no cancel-in-wait', /cancel-in-wait:\s*false/.test(shared.get('pull_request.comment@npc') || '')],
  ['PM relay lock', /key:\s*npc-pm-relay/.test(yml)],
  ['auto-merge pipeline', /auto-merge-gate/.test(yml)],
  ['auto-merge API', /\/merge|'merge-pull'/.test(fs.readFileSync('tools/auto-merge.mjs', 'utf8'))],
  ['queue config', (() => { const c = JSON.parse(fs.readFileSync('docs/ops/config.json', 'utf8')); return c.rollover_comments > 0 && c.rollover_comments < 180 && c.auto_merge === true; })()],
  ['queue state', (() => { const q = JSON.parse(fs.readFileSync('docs/ops/queue.json', 'utf8')); return Array.isArray(q.items) && Object.hasOwn(q, 'current') && Object.hasOwn(q, 'issue'); })()],
  ['heartbeat state', (() => { const h = JSON.parse(fs.readFileSync('docs/ops/heartbeat.json', 'utf8')); return Object.hasOwn(h, 'last_run_at') && Object.hasOwn(h, 'last_action'); })()],
  ['crontab', /crontab:\s*\*\/15/.test(yml)],
  ['PM role', /name:\s*PM/.test(settings)],
  ['Translator role', /name:\s*Translator/.test(settings)],
  ['Dev role', /name:\s*Dev/.test(settings)],
  ['Tester role', /name:\s*Tester/.test(settings)],
];
for (const [name, ok] of checks) check(name, ok);
if (bad) process.exit(1);
