// 验收：NPC 接力配置、2 CPU、push 静态校验门禁、架构 v3 词组/收尾/滚动规则
import fs from 'node:fs';

const yml = fs.readFileSync('.cnb.yml', 'utf8');
const settings = fs.readFileSync('.cnb/settings.yml', 'utf8');
const read = (p) => fs.readFileSync(p, 'utf8');
const json = (p) => JSON.parse(read(p));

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
let bad = 0;
const check = (name, ok) => { console.log((ok ? '✓ ' : '✗ ') + name); if (!ok) bad++; };
const shared = sections(root.get('$') || '', 2);
const vscode = shared.get('vscode') || '';
const push = shared.get('push') || '';
const cron = sections(root.get('main') || '', 2).get('"crontab: */15 * * * *"') || '';
const cfg = json('docs/ops/config.json');
const docs = ['docs/ops/README.md', 'docs/guides/pm.md', '.cnb/settings.yml'].map(read);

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
  ['auto-merge API', /\/merge|'merge-pull'/.test(read('tools/auto-merge.mjs'))],
  ['crontab', /^\s*"crontab: \*\/15 \* \* \* \*"\s*:/m.test(yml)],
  ['crontab relay lock', /key:\s*npc-pm-relay/.test(cron) && /expires:\s*900/.test(cron) && /type:\s*npc:go/.test(cron) && /role:\s*PM/.test(cron)],
  ['rollover config', cfg.rollover_comments === 120 && cfg.max_comments_hard === 180
    && cfg.relay_interval_minutes === 15 && cfg.auto_merge === true],
  ['batch config', Number.isInteger(cfg.batch_size) && cfg.batch_size >= 1 && cfg.batch_size <= 5
    && Number.isInteger(cfg.batch_issue_min) && Number.isInteger(cfg.batch_issue_max)
    && cfg.batch_issue_min >= 10 && cfg.batch_issue_max <= cfg.rollover_comments
    && cfg.batch_issue_min < cfg.batch_issue_max && cfg.merge_then_closeout === true],
  ['rollover rule', docs.every((t) => t.includes('rollover_comments') && t.includes('承接自 #')
    && t.includes('Closeout') && t.includes('batch_issue_min')) && /queue\.issue/.test(read('docs/guides/pm.md'))],
  ['dispatch idempotency', ['docs/guides/pm.md', '.cnb/settings.yml', '.cnb.yml'].every((f) => /同批次/.test(read(f)) && /工作模式派工评论/.test(read(f)))],
  ['batch issue rule', ['docs/ops/README.md', 'docs/guides/pm.md', '.cnb/settings.yml']
    .every((f) => /batch_issue_min/.test(read(f)) && /batch_issue_max/.test(read(f))
      && /按词组|词组批量/.test(read(f)) && /不按单个 N|不按单 N/.test(read(f)))],
  ['queue state', (() => { const q = json('docs/ops/queue.json'); return Array.isArray(q.items) && Object.hasOwn(q, 'current') && Object.hasOwn(q, 'issue'); })()],
  ['heartbeat state', (() => { const h = json('docs/ops/heartbeat.json'); return ['last_run_at', 'last_action', 'last_issue', 'last_role', 'last_n'].every((k) => Object.hasOwn(h, k)); })()],
  ['batch state', (() => {
    const b = json('docs/ops/batches.json');
    return b.version === 3 && b.batch_size === cfg.batch_size && Array.isArray(b.pending)
      && b.pending.length > 0 && b.pending.every((x) => x.id && x.book && Array.isArray(x.slugs)
        && x.slugs.length === cfg.batch_size && x.issue > 0 && x.state);
  })()],
  ['PM role', /name:\s*PM/.test(settings)],
  ['Translator role', /name:\s*Translator/.test(settings)],
  ['Dev role', /name:\s*Dev/.test(settings)],
  ['Tester role', /name:\s*Tester/.test(settings)],
  ['Closeout role', /name:\s*Closeout/.test(settings)],
  ['settings work-mode handoff', (() => {
    const roleBlocks = settings.split(/^\s*- name: /m).slice(1);
    const byName = new Map(roleBlocks.map((b) => [b.split(/\s/)[0], b]));
    const pm = byName.get('PM') || '';
    const exec = ['Translator', 'Dev', 'Tester', 'Closeout'].map((n) => byName.get(n) || '');
    return /pm-sync\.mjs/.test(pm) && /工作模式/.test(pm)
      && /交班链/.test(pm) && /自动合并 PR/.test(pm) && /Closeout/.test(pm)
      && exec.every((t) => /@kfc50\/OpenStax-cn\(PM\)/.test(t)
        && /不开工作模式/.test(t) && /不带其他 @/.test(t)
        && /不自行新建承接 Issue/.test(t) && /不手工合并 PR/.test(t))
      && /工作模式口径/.test(settings.split(/^npc:/m)[0]);
  })()],
  ['merge ownership', /自动合并流水线/.test(read('docs/guides/pm.md')) && /pull_request\.mergeable/.test(read('docs/guides/pm.md'))
    && /NPC 都不调用 merge API/.test(settings)
    && /合并\*\*不是 NPC 手工做的\*\*/.test(read('docs/ops/README.md'))],
  ['single active issue', /旧承接 Issue 关闭后不再向其中派工/.test(read('docs/guides/pm.md'))
    && /单一活性承接 Issue/.test(read('docs/ops/README.md'))],
];
for (const [name, ok] of checks) check(name, ok);
if (bad) process.exit(1);
