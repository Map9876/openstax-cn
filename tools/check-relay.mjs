// 架构 v8 门禁：多 NPC 互相监督接力、CI 仅静态检查/自动合并/记账、零签发脚本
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
const cron10 = main.get('"crontab: */10 * * * *"') || '';
const cfg = json('docs/ops/config.json');

const checks = [
  ['vscode 2 CPU', /runner:\s*\n\s*cpus:\s*2/.test(vscode)],
  ['push 2 CPU + fail-fast + 5 checks', /runner:\s*\n\s*cpus:\s*2/.test(push) && /set -e/.test(push)
    && ['check-data', 'check-plan-docs', 'check-relay', 'check-site', 'check-site-catalog']
      .every((n) => push.includes(`node tools/${n}.mjs`))],
  ['NPC issue/PR 评论互相 @ 且同锁去抖', /\*npc/.test(npcEvent)
    && /type:\s*npc:go/.test(prNpcEvent)
    && /key:\s*npc-issue-\$CNB_ISSUE_IID/.test(yml)
    && /key:\s*npc-pr-\$CNB_PULL_REQUEST_IID/.test(yml)
    && /wait:\s*true/.test(yml) && /cancel-in-wait:\s*true/.test(yml)
    && !/dispatch-gate/.test(yml)],
  ['auto-merge gate', yml.includes('node tools/auto-merge.mjs')
    && yml.includes('OpenStax-cn-secrets')
    && /-\s*\*auto_merge/.test(main.get('pull_request') || '')
    && /\*auto_merge/.test(main.get('pull_request.mergeable') || '')],
  ['merged -> progress 记账（不派工）', /\*?progress/.test(merged) && /node tools\/progress\.mjs/.test(merged)
    && !/type:\s*npc:go/.test(merged)],
  ['Overseer 保底巡检', /role:\s*Overseer/.test(cron10) && /type:\s*npc:go/.test(cron10)
    && /crontab: \*\/10 \* \* \* \*/.test(yml)],
  ['config v8', cfg.issue_max_comments === 40 && cfg.relay_interval_minutes === 10
    && cfg.auto_merge === true && cfg.batch_size === 36 && cfg.max_pages_per_run === 36
    && cfg.max_pages_per_run === cfg.batch_size && Array.isArray(cfg.priority_books)
    && cfg.priority_books.length === 4],
  ['multi-role supervision', (() => {
    const roles = [...settings.matchAll(/^\s*- name:\s*(\S+)/gm)].map((m) => m[1]);
    return roles.join(',') === 'Translator,Reviewer,Overseer,Closeout';
  })()],
  ['接力而非汇报', (() => {
    const blocks = settings.split(/^\s*- name:\s*/m).slice(1);
    return blocks.length === 4
      && blocks.every((b) => /工作模式/.test(b) && /不写.*汇报/.test(b))
      && settings.includes('【交接】') && settings.includes('【派工】') && settings.includes('【监督唤醒】');
  })()],
  ['无签发/监督脚本', !fs.existsSync('tools/dispatch-gate.mjs') && !fs.existsSync('tools/supervisor.mjs')
    && !fs.existsSync('docs/ops/supervisor.json')],
  ['discover-site 拉取全站 CMS 书目并按批次去重', (() => {
    const d = read('scripts/discover-site.mjs');
    return d.includes('res.meta?.total_count') && d.includes('priorityOrder.has')
      && d.includes('[...new Set(b.pages.map((p) => p.slug))]')
      && !d.includes('const known = new Set(');
  })()],
  ['progress 按 (book,slug) 判完成并补齐目录缺口', (() => {
    const p = read('tools/progress.mjs');
    return p.includes('translated[b.book]?.length >= b.slugs.length')
      && p.includes("data/registry/site-catalog.json")
      && p.includes("source: 'catalog-gap'")
      && p.includes('batches.issue = queue.issue');
  })()],
  ['progress 只记账不唤醒 NPC', /check-data/.test(read('tools/progress.mjs'))
    && /translated_pages/.test(read('tools/progress.mjs'))
    && /saveJson\('docs\/ops\/queue\.json'/.test(read('tools/progress.mjs'))
    && /saveJson\('docs\/ops\/heartbeat\.json'/.test(read('tools/progress.mjs'))
    && /承接自 #/.test(read('tools/progress.mjs'))
    && /state:\s*'closed'/.test(read('tools/progress.mjs'))
    && !/work_mode:\s*true/.test(read('tools/progress.mjs'))
    && !/【派工】/.test(read('tools/progress.mjs'))],
  ['兼容层自动重建（不碰译文/队列）', /node scripts\/rebuild-compat\.mjs/.test(push)
    && fs.existsSync('scripts/rebuild-compat.mjs')
    && /data\/i18n data\/registry\/routes\.json data\/search/.test(push)
    && !/data\/translations/.test(push.split('rebuild-compat')[1]?.split('sync-to-github')[0] || '')
    && /nav\/figure\/route\/search/.test(push)],
  ['site discovery', /scripts\/discover-site\.mjs --all/.test(yml) && /crontab: 0 4 /.test(yml)
    && fs.existsSync('data/registry/site-catalog.json')
    && /content\?\.book\?\.tree/.test(read('scripts/discover-site.mjs'))],
  ['queue / heartbeat state', (() => {
    const q = json('docs/ops/queue.json');
    const h = json('docs/ops/heartbeat.json');
    return q.version === 7 && Object.hasOwn(q, 'current') && Object.hasOwn(q, 'issue')
      && ['last_run_at', 'last_action', 'last_issue', 'last_role', 'last_n'].every((k) => Object.hasOwn(h, k));
  })()],
  ['github 实时同步', /sync-to-github/.test(push) && /github-sync/.test(push)
    && !/OpenStax-cn-secrets\/-\/blob\/main\/github\.yml/.test(push)
    && /kfc50\/key\/-\/blob\/main\/envs\.yml/.test(push)
    && /GIT_PASSWORD/.test(read('scripts/sync-github.mjs'))
    && /node scripts\/sync-github\.mjs/.test(push)
    && fs.existsSync('scripts/sync-github.mjs')],
  ['README pages 与 CNB 链接', /map9876\.github\.io\/openstax-cn/.test(read('README.md'))
    && /cnb\.cool\/kfc50\/OpenStax-cn/.test(read('README.md'))],
  ['batch state', (() => {
    const b = json('docs/ops/batches.json');
    return b.version === 7 && b.batch_size === cfg.batch_size && Array.isArray(b.pending)
      && b.pending.every((x) => x.id && x.book && Array.isArray(x.slugs) && x.slugs.length === cfg.batch_size && x.issue > 0 && x.state);
  })()],
];
for (const [name, ok] of checks) check(name, ok);
if (bad) process.exit(1);
