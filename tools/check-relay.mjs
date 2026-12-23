// 验收：NPC 接力配置、2 CPU、push 静态校验门禁与角色齐备
import fs from 'node:fs';

const yml = fs.readFileSync('.cnb.yml', 'utf8');
const settings = fs.readFileSync('.cnb/settings.yml', 'utf8');

const sections = (text, indent) => {
  const result = new Map();
  let key = null;
  let buf = [];
  for (const line of text.split(/\r?\n/)) {
    const m = line.match(new RegExp(`^ {${indent}}((?:"[^"]+"|[^\\s#][^:]*)):\\s*(.*)$`));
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
  ['rollover config', (() => { const c = JSON.parse(fs.readFileSync('docs/ops/config.json', 'utf8')); return c.rollover_comments === 120 && c.max_comments_hard === 180 && c.relay_interval_minutes === 15 && c.auto_merge === true; })()],
  ['rollover rule', ['docs/ops/README.md', 'docs/guides/pm.md', '.cnb/settings.yml'].every((f) => {
    const t = fs.readFileSync(f, 'utf8');
    return t.includes('rollover_comments') && t.includes('承接自 #');
  }) && /queue\.issue/.test(fs.readFileSync('docs/guides/pm.md', 'utf8'))],
  ['queue state', (() => { const q = JSON.parse(fs.readFileSync('docs/ops/queue.json', 'utf8')); return Array.isArray(q.items) && Object.hasOwn(q, 'current') && Object.hasOwn(q, 'issue'); })()],
  ['heartbeat state', (() => { const h = JSON.parse(fs.readFileSync('docs/ops/heartbeat.json', 'utf8')); return ['last_run_at', 'last_action', 'last_issue', 'last_role', 'last_n'].every((k) => Object.hasOwn(h, k)); })()],
  ['crontab', /^\s*"crontab: \*\/15 \* \* \* \*"\s*:/m.test(yml)],
  ['crontab relay lock', (() => {
    const cron = sections(root.get('main') || '', 2).get('"crontab: */15 * * * *"') || '';
    return /key:\s*npc-pm-relay/.test(cron) && /expires:\s*900/.test(cron) && /type:\s*npc:go/.test(cron) && /role:\s*PM/.test(cron);
  })()],
  ['PM role', /name:\s*PM/.test(settings)],
  ['Translator role', /name:\s*Translator/.test(settings)],
  ['Dev role', /name:\s*Dev/.test(settings)],
  ['Tester role', /name:\s*Tester/.test(settings)],
];
for (const [name, ok] of checks) check(name, ok);
if (bad) process.exit(1);
