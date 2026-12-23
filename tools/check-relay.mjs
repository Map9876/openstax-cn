// 架构 v4 门禁：单 Translator 自驱、零 @ 汇报、CI 登记进度、事件驱动滚动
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
const main = sections(root.get('main') || '', 2);
const vscode = shared.get('vscode') || '';
const push = shared.get('push') || '';
const translatorCron = main.get('"crontab: */5 * * * *"') || '';
const progressCron = main.get('"crontab: */3 * * * *"') || '';
const cfg = json('docs/ops/config.json');
const docs = ['docs/ops/README.md', 'docs/guides/translator.md', 'docs/guides/pm.md', '.cnb/settings.yml'].map(read);
const progress = read('tools/progress.mjs');

const checks = [
  ['vscode 2 CPU', /runner:\s*\n\s*cpus:\s*2/.test(vscode)],
  ['push 2 CPU', /runner:\s*\n\s*cpus:\s*2/.test(push)],
  ['push fail-fast', /set -e/.test(push)],
  ['push static checks', ['check-data', 'check-plan-docs', 'check-relay', 'check-site']
    .every((n) => push.includes(`node tools/${n}.mjs`))],
  ['translator crontab 5min', /key:\s*npc-translator-loop/.test(translatorCron)
    && /expires:\s*1800/.test(translatorCron) && /wait:\s*false/.test(translatorCron)
    && /type:\s*npc:go/.test(translatorCron) && /role:\s*Translator/.test(translatorCron)],
  ['progress crontab 3min', /key:\s*npc-progress-sync/.test(progressCron)
    && /wait:\s*false/.test(progressCron) && /node tools\/progress\.mjs/.test(progressCron)],
  ['npc comment events noop', ['issue.comment@npc', 'pull_request.comment@npc']
    .every((k) => (shared.get(k) || '').includes('architecture v4: NPC only runs from crontab driver')
      && !/npc:go/.test(shared.get(k) || ''))],
  ['no relay / PR machinery', !/auto-merge-gate|npc-pm-relay|work-mode|Closeout|pull_request:/.test(yml)],
  ['config v4', cfg.issue_max_comments === 40 && cfg.relay_interval_minutes === 5
    && Number.isInteger(cfg.batch_size) && cfg.batch_size >= 1 && cfg.batch_size <= 5
    && Number.isInteger(cfg.max_pages_per_run) && cfg.max_pages_per_run >= 1 && cfg.max_pages_per_run <= 5
    && cfg.auto_merge === true && cfg.auto_merge_style === 'direct-push'],
  ['single Translator role', (() => {
    const roles = [...settings.matchAll(/^\s*- name:\s*(\S+)/gm)].map((m) => m[1]);
    return roles.length === 1 && roles[0] === 'Translator';
  })()],
  ['translator zero-report rules', (() => {
    const t = settings.split(/^\s*- name:\s*Translator/m)[1] || '';
    return /不 @ 任何人/.test(t) && /不写任何 Issue\/PR 评论/.test(t)
      && /不建 PR/.test(t) && /不建 Issue/.test(t) && /不用工作模式/.test(t)
      && /直推 main|直接推送 main/.test(t) && /不手工合并 PR/.test(t)
      && /直推 main|直接推送 main/.test(read('docs/guides/translator.md'));
  })()],
  ['no @ in settings prompts', !/@kfc50\/OpenStax-cn\(/.test(settings)],
  ['event-driven rollover rule', docs.every((t) => t.includes('issue_max_comments') && t.includes('承接自 #'))
    && /评论数/.test(read('docs/ops/README.md')) && /40/.test(read('docs/ops/README.md'))],
  ['no closeout/PM roles in docs', !/Closeout|PM 派/.test(read('docs/ops/README.md'))
    && !/工作模式派工/.test(read('docs/guides/pm.md'))],
  ['progress engine', /check-data/.test(progress) && /translated_pages/.test(progress)
    && /saveJson\('docs\/ops\/queue\.json'/.test(progress)
    && /saveJson\('docs\/ops\/heartbeat\.json'/.test(progress)
    && /saveJson\('docs\/ops\/batches\.json'/.test(progress)
    && /comment_count/.test(progress) && /state:\s*'closed'/.test(progress)
    && /承接自 #/.test(progress)],
  ['queue state', (() => { const q = json('docs/ops/queue.json'); return q.version === 4 && Array.isArray(q.items) && Object.hasOwn(q, 'current') && Object.hasOwn(q, 'issue'); })()],
  ['heartbeat state', (() => { const h = json('docs/ops/heartbeat.json'); return ['last_run_at', 'last_action', 'last_issue', 'last_role', 'last_n'].every((k) => Object.hasOwn(h, k)); })()],
  ['batch state', (() => {
    const b = json('docs/ops/batches.json');
    return b.version === 4 && b.batch_size === cfg.batch_size && Array.isArray(b.pending)
      && b.pending.every((x) => x.id && x.book && Array.isArray(x.slugs) && x.slugs.length === cfg.batch_size && x.issue > 0 && x.state);
  })()],
];
for (const [name, ok] of checks) check(name, ok);
if (bad) process.exit(1);
