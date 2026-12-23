// 架构 v6 门禁：CI 唯一调度器、事件驱动多角色接力、零汇报、大批量翻译、PR 自动合并
import fs from 'node:fs';

const yml = fs.readFileSync('.cnb.yml', 'utf8');
const settings = fs.readFileSync('.cnb/settings.yml', 'utf8');
const read = (p) => fs.readFileSync(p, 'utf8');
const json = (p) => JSON.parse(read(p));

const sections = (text, indent) => {
  const result = new Map();
  let last = null;
  let buf = [];
  for (const line of text.split(/\r?\n/)) {
    const m = line.match(new RegExp('^ {' + indent + '}(?:"[^"]+"|[^\\s#][^:]*):\\s*(.*)$'));
    if (m) {
      if (last !== null) result.set(last, buf.join('\n'));
      last = m[0].replace(/:$/, '').trim();
      buf = [m[1] ? line : ''];
    } else if (last !== null) buf.push(line);
  }
  if (last !== null) result.set(last, buf.join('\n'));
  return result;
};

const root = sections(yml, 0);
let bad = 0;
const check = (name, ok) => { console.log((ok ? '✓ ' : '✗ ') + name); if (!ok) bad++; };
const shared = sections(root.get('$') || '', 2);
const main = sections(root.get('main') || '', 2);
const vscode = shared.get('vscode') || '';
const push = shared.get('push') || '';
const npcEvent = shared.get('issue.comment@npc') || '';
const prNpcEvent = shared.get('pull_request.comment@npc') || '';
const merged = main.get('pull_request.merged') || '';
const progressCron = [...main.entries()].find(([k]) => k.startsWith('"crontab: */30'))?.[1] || '';
const cfg = json('docs/ops/config.json');
const docs = ['docs/ops/README.md', 'docs/guides/pm.md'].map(read);
const progress = read('tools/progress.mjs');
const gate = read('tools/dispatch-gate.mjs');

const checks = [
  ['vscode 2 CPU', /runner:\s*\n\s*cpus:\s*2/.test(vscode)],
  ['push 2 CPU', /runner:\s*\n\s*cpus:\s*2/.test(push)],
  ['push fail-fast', /set -e/.test(push)],
  ['push static checks', ['check-data', 'check-plan-docs', 'check-relay', 'check-site']
    .every((n) => push.includes(`node tools/${n}.mjs`))],
  ['event-driven npc gate', [npcEvent, prNpcEvent].every((t) =>
    /key:\s*npc-(issue|pr)-\$CNB_/.test(t) && /node tools\/dispatch-gate\.mjs/.test(t)
    && /type:\s*npc:go/.test(t))],
  ['auto-merge gate', (main.get('pull_request') || '').includes('node tools/auto-merge.mjs')
    && yml.includes('OpenStax-cn-secrets')
    && /stages:\s*\*auto_merge_stages/.test(main.get('pull_request.mergeable') || '')],
  ['merged + fallback progress', merged.includes('node tools/progress.mjs')
    && progressCron.includes('node tools/progress.mjs')
    && /key:\s*npc-progress-sync/.test(merged) && /key:\s*npc-progress-sync/.test(progressCron)
    && [merged, progressCron].every((t) => /wait:\s*true/.test(t) && /timeout:\s*600/.test(t))],
  ['no 5/15min polling', !/crontab: \*\/5 |crontab: \*\/15 |crontab: \*\/3 /.test(yml)],
  ['config v6', cfg.issue_max_comments === 40
    && cfg.relay_interval_minutes === 30 && cfg.auto_merge === true
    && cfg.auto_merge_style === 'pull-request' && cfg.closeout_batch === true
    && Number.isInteger(cfg.batch_size) && cfg.batch_size >= 12 && cfg.batch_size <= 20
    && cfg.max_pages_per_run === cfg.batch_size
    && Array.isArray(cfg.priority_books) && cfg.priority_books.length === 4],
  ['multi-role relay', (() => {
    const roles = [...settings.matchAll(/^\s*- name:\s*(\S+)/gm)].map((m) => m[1]);
    return roles.length === 3 && roles.join(',') === 'Dispatcher,Translator,Closeout';
  })()],
  ['zero-report rules', (() => {
    const blocks = settings.split(/^\s*- name:\s*/m).slice(1);
    return blocks.length === 3 && blocks.every((b) => /不评论|不写任何评论/.test(b)
      && /不 @|不写任何评论/.test(b) && /不手工合并 PR/.test(b));
  })()],
  ['dispatcher active-issue gate', /origin\/main:docs\/ops\/queue\.json/.test(gate)
    && /CNB_COMMENT_BODY/.test(gate)
    && /dispatch_marker/.test(gate) && /Ref #/.test(gate)
    && /process\.exit\(1\)/.test(gate)],
  ['event-driven rollover rule', docs.every((t) => t.includes('issue_max_comments') && t.includes('承接自 #'))
    && /40/.test(read('docs/ops/README.md'))],
  ['no state PRs / no crontab translator', !/crontab: \*\/5/.test(yml)
    && !/crontab: \*\/15/.test(yml)
    && !/type:\s*npc:go/.test(progressCron + merged)],
  ['progress engine', /check-data/.test(progress) && /translated_pages/.test(progress)
    && /saveJson\('docs\/ops\/queue\.json'/.test(progress)
    && /saveJson\('docs\/ops\/heartbeat\.json'/.test(progress)
    && /saveJson\('docs\/ops\/batches\.json'/.test(progress)
    && /comment_count/.test(progress) && /state:\s*'closed'/.test(progress)
    && /承接自 #/.test(progress) && /call\('POST', 'issues',/.test(progress)
    && /cnb', \['issues', 'comment'/.test(progress)
    && /statuses\?\.npc/.test(progress) && /npc-observability\/actions/.test(progress)
    && /persistState\(\)/.test(progress)
    && /【派工】/.test(progress)],
  ['queue state', (() => { const q = json('docs/ops/queue.json'); return q.version === 6 && Object.hasOwn(q, 'current') && Object.hasOwn(q, 'issue'); })()],
  ['heartbeat state', (() => { const h = json('docs/ops/heartbeat.json'); return ['last_run_at', 'last_action', 'last_issue', 'last_role', 'last_n'].every((k) => Object.hasOwn(h, k)); })()],
  ['rollover batches', (() => {
    const b = json('docs/ops/batches.json');
    const counts = {};
    for (const x of [...(b.completed || []), ...(b.pending || [])]) counts[x.issue] = (counts[x.issue] || 0) + 1;
    return Object.keys(counts).length <= 6;
  })()],
  ['batch state', (() => {
    const b = json('docs/ops/batches.json');
    return b.version === 6 && b.batch_size === cfg.batch_size && Array.isArray(b.pending)
      && b.pending.every((x) => x.id && x.book && Array.isArray(x.slugs) && x.slugs.length === cfg.batch_size && x.issue > 0 && x.state);
  })()],
];
for (const [name, ok] of checks) check(name, ok);
if (bad) process.exit(1);
