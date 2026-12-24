// 监督者：每 10 分钟检查承接 Issue 上的 Translator 是否卡住，必要时工作模式唤醒
// 数据来源：CNB Issue 评论 + npc-observability/actions + 构建历史；零 AI 会话
import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';

const root = process.cwd();
const ws = process.env.CNB_BUILD_WORKSPACE || root;
const read = (p) => fs.readFileSync(path.join(root, p), 'utf8');
const json = (p) => JSON.parse(read(p));
const saveJson = (p, v) => fs.writeFileSync(path.join(root, p), JSON.stringify(v, null, 2) + '\n');
const now = () => new Date().toISOString();
const run = (cmd, args = []) => {
  try { return execFileSync(cmd, args, { encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'] }); }
  catch (e) { throw new Error(`${cmd} ${args.join(' ')} failed:\n${e.stdout || ''}${e.stderr || ''}`); }
};
run('git', ['fetch', 'origin', 'main']);
run('git', ['checkout', '-B', 'main', 'origin/main']);

const cfg = json('docs/ops/config.json');
const queue = json('docs/ops/queue.json');
const batches = json('docs/ops/batches.json');
const issue = Number(queue.issue);
const next = (batches.pending || [])[0];
const token = process.env.CNB_TOKEN_FOR_WORKBUDDYCODE || process.env.CNB_TOKEN;
const repo = process.env.CNB_REPO_SLUG;
const endpoint = process.env.CNB_API_ENDPOINT || 'https://api.cnb.cool';
const sup = cfg.supervisor || {};
const staleMin = Number(sup.stale_minutes || 30);
const marker = cfg.dispatch_marker || '【派工】';
const wakeTag = sup.wake_marker || '【监督唤醒】';
const wakePrompt = sup.wake_prompt || '请按本 @ 之前最近一条【派工】的配额继续翻译并交付 PR；不要重复已完成的页面。';

const api = (method, pathPart, body) => {
  if (!repo || !token) return null;
  const args = ['-sS', '-X', method, '-H', `Authorization: Bearer ${token}`,
    '-H', 'Accept: application/vnd.cnb.api+json'];
  if (body) args.push('-H', 'Content-Type: application/json', '-d', JSON.stringify(body));
  args.push(`${endpoint}/${repo}/-/${pathPart}`);
  const raw = run('curl', args);
  try { return JSON.parse(raw); } catch { return { errcode: -1, errmsg: raw.slice(0, 140) }; }
};
const buildLogs = () => {
  try {
    const raw = execFileSync('cnb', ['build', 'get-build-logs', '--repo', repo, '--page-size', '100', '-v'],
      { encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'] });
    const j = JSON.parse(raw.slice(raw.indexOf('{')));
    return j.data?.data || [];
  } catch { return []; }
};
const list = (r, pathPart, key) => {
  if (!r) return null;
  const d = Array.isArray(r) ? r : (r.errcode ? null : (r.data?.data || r.data?.[key] || r[key] || []));
  if (!d) return null;
  return Array.isArray(d) ? d : (d.data || d[key] || []);
};
const ts = (t) => Date.parse(String(t || '')) || 0;
const minutesAgo = (t) => Math.max(0, (Date.now() - ts(t)) / 60000);

if (!issue || !next) {
  console.log(`supervisor: idle (issue=${issue}, pending=${(batches.pending || []).length})`);
  process.exit(0);
}

const actions = list(api('GET', 'npc-observability/actions?page_size=100'), '', 'items') || [];
const builds = buildLogs();
const comments = list(api('GET', `issues/${issue}/comments?page_size=100`), '', 'data') || [];
const active = (x) => x === 'pending' || x === 'running' || x === 'in_progress';
const inFlight = actions.some((x) => x.npc_name === 'Translator' && Number(x.iid) === issue
  && active(x) && minutesAgo(x.create_time) < 180);
const building = builds.some((x) => x.event === 'issue.comment@npc' && active(x.status)
  && minutesAgo(x.createTime) < 180 && /Translator|【派工】|【监督唤醒】/.test(String(x.title || '')));
// 所有唤醒都失败时，超过阈值后允许补发新唤醒
const wakeComments = comments.filter((c) => (c.body || '').includes(wakeTag));
const allWakesFailed = wakeComments.length > 0 && wakeComments.every((c) =>
  (c.statuses?.npc || []).flatMap((x) => x.statuses || []).every((x) => x.state === 'error'));
// 构建已结束（success/error/cancel）即不再占用派工锁；状况由 idleMin 判断
const failedBuild = builds.some((x) => x.event === 'issue.comment@npc' && x.status === 'error'
  && minutesAgo(x.createTime) <= Math.max(staleMin * 3, 30)
  && /Translator|【派工】|【监督唤醒】/.test(String(x.title || '')));
const latestAction = actions
  .filter((x) => x.npc_name === 'Translator' && Number(x.iid) === issue && x.work_mode === 1)
  .sort((a, b) => ts(b.create_time) - ts(a.create_time))[0];
const latestBuild = builds
  .filter((x) => x.event === 'issue.comment@npc' && /Translator|【派工】|【监督唤醒】/.test(String(x.title || '')))
  .sort((a, b) => ts(b.createTime) - ts(a.createTime))[0];
const lastActivity = Math.max(ts(latestAction?.create_time), ts(latestBuild?.createTime));
const idleMin = lastActivity ? minutesAgo(new Date(lastActivity).toISOString()) : Infinity;
const lastWake = (sup.state?.last_wake_at || '');
const cooldownMin = Number(sup.cooldown_minutes || staleMin);
const recentWake = comments.some((c) => (c.body || '').includes(wakeTag)
  && minutesAgo(c.created_at) < cooldownMin);
const expectedCode = `SUP-${issue}-${next.id}`;
// 已发出但未成功落盘签发凭据的唤醒：不可重复发帖，应只补写凭据
const orphanWake = [...comments].reverse().find((c) => (c.body || '').includes(wakeTag)
  && (c.body || '').includes(expectedCode)
  && minutesAgo(c.created_at) < Math.max(cooldownMin * 3, 60)
  && !(c.statuses?.npc || []).flatMap((x) => x.statuses || []).some((x) => x.state === 'error'));

const status = {
  checked_at: now(), issue, batch: next.id,
  last_translator_activity: lastActivity ? new Date(lastActivity).toISOString() : '',
  idle_minutes: Number.isFinite(idleMin) ? Math.round(idleMin) : null,
  in_flight: inFlight || building,
  threshold_minutes: staleMin,
  action: 'none',
};
console.log(`supervisor: issue=#${issue} batch=${next.id} idle=${status.idle_minutes ?? 'n/a'}m in_flight=${status.in_flight}`);

if (status.in_flight) { console.log('supervisor: skip (in-flight)'); process.exit(0); }
if (orphanWake && (orphanWake.body || '').includes(expectedCode)) {
  const supState = JSON.parse(read('docs/ops/supervisor.json') || '{}');
  if (String(supState.last_wake?.comment_id) === String(orphanWake.id)) {
    console.log('supervisor: skip (receipt already persisted)');
  } else {
    const observed = actions.find((x) => x.event === 'issue.comment@npc' && Number(x.iid) === issue
      && x.npc_name === 'Translator' && Math.abs(ts(x.create_time) - ts(orphanWake.created_at)) <= 60000);
    const receipt = {
      ...supState,
      last_check: status,
      last_wake: {
        issue, batch: next.id, comment_id: String(orphanWake.id), code: expectedCode,
        created_at: orphanWake.created_at, create_time: observed?.create_time || orphanWake.created_at,
        ...(observed?.sn ? { sn: observed.sn } : {}),
      },
    };
    saveJson('docs/ops/supervisor.json', receipt);
    persist();
    console.log(`supervisor: recovered wake receipt for comment ${orphanWake.id}`);
  }
  process.exit(0);
}
if ((recentWake && !allWakesFailed) || (!failedBuild && idleMin <= staleMin)) {
  console.log(`supervisor: skip (${recentWake ? 'cooldown' : 'active'})`);
  process.exit(0);
}

const deltas = JSON.parse(read('docs/ops/supervisor.json') || '{}');
function persist() {
  run('git', ['fetch', 'origin', 'main']);
  run('git', ['checkout', '-B', 'main', 'origin/main']);
  saveJson('docs/ops/supervisor.json', JSON.parse(read('docs/ops/supervisor.json')));
  run('git', ['add', 'docs/ops/supervisor.json']);
  if (run('git', ['diff', '--cached', '--name-only']).trim()) {
    run('git', ['commit', '-m', `chore(supervisor): wake ${next.id} on #${issue}`]);
    run('git', ['push', 'origin', 'HEAD:main']);
  }
};
const trDir = path.join(root, 'data/translations', next.book);
const done = (next.slugs || []).filter((s) => fs.existsSync(path.join(trDir, `${s}.json`))).length;
const code = `SUP-${issue}-${next.id}`;
const body = `${wakeTag} @kfc50/OpenStax-cn(Translator)\n`
  + `监督者巡检：#${issue} 的 ${next.id} 已 ${status.idle_minutes} 分钟无 Translator 活动（阈值 ${staleMin} 分钟），`
  + `当前已落盘 ${done}/${next.slugs.length} 页。${wakePrompt}\n`
  + `幂等键：${code}；Ref #${issue}`;

const before = new Set(comments.map((c) => String(c.id)));
const posted = api('POST', `issues/${issue}/comments`, { body, work_mode: false });
if (posted?.errcode) {
  console.warn(`supervisor: wake comment failed (${posted.errcode}: ${posted.errmsg})`);
  process.exit(0);
}
const created = (list(api('GET', `issues/${issue}/comments?page_size=100`), '', 'data') || [])
  .find((c) => !before.has(String(c.id)) && (c.body || '').includes(code));
if (!created) { console.warn('supervisor: wake comment not visible'); process.exit(0); }

saveJson('docs/ops/supervisor.json', {
  ...deltas,
  last_check: status,
  last_wake: {
    issue, batch: next.id, comment_id: String(created.id), code,
    created_at: created.created_at, idle_minutes: status.idle_minutes, done_pages: done,
  },
});
const observed = actions
  .filter((x) => x.event === 'issue.comment@npc' && Number(x.iid) === issue
    && x.npc_name === 'Translator'
    && Math.abs(ts(x.create_time) - ts(created.created_at)) <= 60000)
  .sort((a, b) => ts(a.create_time) - ts(b.create_time))[0];
const receipt = JSON.parse(read('docs/ops/supervisor.json'));
receipt.last_wake.create_time = observed?.create_time || created.created_at;
if (observed?.sn) receipt.last_wake.sn = observed.sn;
saveJson('docs/ops/supervisor.json', receipt);
persist();
console.log(`supervisor: woke Translator on #${issue} (${next.id}, idle=${status.idle_minutes}m, comment=${created.id})`);
