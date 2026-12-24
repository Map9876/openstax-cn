// 派工门禁：只允许当前承接 Issue 上、由权威 CI 签发的唯一有效派工触发 NPC
// 全部判断均来自权威 main（origin/main）与平台 NPC 调用记录，exit 1 直接短路，杜绝重复与历史评论自激
import fs from 'node:fs';
import { execFileSync } from 'node:child_process';

const body = process.env.CNB_COMMENT_BODY || process.env.CNB_NPC_TRIGGER_CONTENT || '';
const role = process.env.CNB_NPC_NAME || process.env.CNB_BUILD_USER_NPC_NAME || '';
const event = process.env.CNB_EVENT || '';
const iid = String(process.env.CNB_ISSUE_IID || process.env.CNB_PULL_REQUEST_IID || '');
const commentId = String(process.env.CNB_COMMENT_ID || '');
const token = process.env.CNB_TOKEN_FOR_WORKBUDDYCODE || process.env.CNB_TOKEN;
const endpoint = process.env.CNB_API_ENDPOINT || 'https://api.cnb.cool';
const repo = process.env.CNB_REPO_SLUG;

const mainFile = (p) => execFileSync('git', ['show', `origin/main:${p}`], { encoding: 'utf8' });
const deny = (reason) => { console.log(`dispatch-gate: deny (${reason})`); process.exit(1); };

if (!['issue.comment@npc', 'pull_request.comment@npc'].includes(event)) deny(`event=${event}`);
if (!commentId || !iid) deny('missing comment/issue context');

const obsApi = (path) => {
  const raw = execFileSync('curl', ['-sS', '-H', `Authorization: Bearer ${token}`,
    '-H', 'Accept: application/vnd.cnb.api+json', `${endpoint}/${repo}/-/${path}`], { encoding: 'utf8' });
  try { return JSON.parse(raw); } catch { return { errcode: -1, errmsg: raw.slice(0, 120) }; }
};
const buildLogs = () => {
  try {
    const raw = execFileSync('cnb', ['build', 'get-build-logs', '--repo', repo, '--page-size', '100', '-v'],
      { encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'] });
    const j = JSON.parse(raw.slice(raw.indexOf('{')));
    return j.data?.data || [];
  } catch { return []; }
};
const cfg = JSON.parse(mainFile('docs/ops/config.json'));
const queue = JSON.parse(mainFile('docs/ops/queue.json'));
const batches = JSON.parse(mainFile('docs/ops/batches.json'));
const marker = cfg.dispatch_marker || '【派工】';
const activeIssue = String(queue.issue || '');
const next = (batches.pending || [])[0];

if (event !== 'issue.comment@npc' || iid !== activeIssue) deny(`not active issue #${activeIssue}`);
if (!next) deny('no pending batch');
const sup = cfg.supervisor || {};
const wakeMarker = sup.wake_marker || '【监督唤醒】';
const isWake = body.includes(wakeMarker);

const target = body.match(/@kfc50\/OpenStax-cn\((Translator|Closeout)\)/)?.[1];
if (!target || (role !== 'Dispatcher' && role !== target)) deny(`role=${role} target=${target || 'none'}`);
if (!body.includes(`Ref #${activeIssue}`) && !body.includes(`Ref: #${activeIssue}`)) deny('missing Ref');

const obs = obsApi('npc-observability/actions?page_size=100');
const items = Array.isArray(obs) ? obs : (obs && !obs.errcode ? (obs.items || obs.data || []) : []);
const ts = (t) => Date.parse(String(t || ''));
const minutesAgo = (t) => Math.max(0, (Date.now() - ts(t)) / 60000);
const windowSec = Number(cfg.dispatch_match_window_seconds || 60);

// 监督唤醒：巡检确认无在途 Translator 后，工作模式 @Translator 接管当前批次；无需覆盖 dispatch_receipt
if (isWake) {
  const supState = JSON.parse(mainFile('docs/ops/supervisor.json'));
  const wake = supState.last_wake;
  const wakeIssued = ts(wake?.create_time);
  const comment = obsApi(`issues/${activeIssue}/comments?page_size=100`);
  const cList = Array.isArray(comment) ? comment : (comment && !comment.errcode ? (comment.data || []) : []);
  const c = cList.find((x) => String(x.id) === commentId);
  const nextBatch = JSON.parse(mainFile('docs/ops/batches.json')).pending[0];
  const bodyTime = ts(c?.created_at) || (nextBatch?.dispatched_at ? ts(nextBatch.dispatched_at) : 0);
  // 监督唤醒按幂等键 + Ref 放行，同一 (issue, batch, code) 仅允许一次真实 NPC 调用
  const code = (body.match(/幂等键：([A-Za-z0-9_-]+)/) || [])[1];
  const expectedCode = `SUP-${activeIssue}-${next.id}`;
  console.log(`dispatch-gate: debug wake code=${code} expected=${expectedCode} bodyTime=${bodyTime} role=${role} marker=${isWake}`);
  if (code === expectedCode && target === 'Translator' && bodyTime && (body.includes(`Ref #${activeIssue}`) || body.includes(`Ref: #${activeIssue}`))) {
    const hit = items.filter((x) => x.event === 'issue.comment@npc' && Number(x.iid) === Number(activeIssue)
      && x.npc_name === 'Translator' && x.work_mode === 1 && x.status === 0
      && Math.abs(ts(x.create_time) - bodyTime) <= windowSec * 1000);
    if (hit.length === 1) {
      console.log(`dispatch-gate: allow supervisor wake ${next.id} on #${activeIssue} (comment=${commentId}, sn=${hit[0].sn || 'n/a'})`);
      process.exit(0);
    }
    // npc-observability 的 status=0 只表示触发记录，不反映会话状态；用构建状态判在途
    const builds = buildLogs();
    const failedBuild = builds.some((x) => x.event === 'issue.comment@npc' && x.status === 'error'
      && minutesAgo(x.createTime) < staleMin
      && /Translator|监督唤醒/.test(String(x.title || '')));
    const inFlight = builds.some((x) => x.event === 'issue.comment@npc' && /Translator|监督唤醒/.test(String(x.title || ''))
      && (x.status === 'pending' || x.status === 'running' || x.status === 'in_progress')
      && minutesAgo(x.createTime) < 180);
    // 构建失败即锁已释放，允许新评论唤醒（hit 已按 comment_id 时间窗去重）
    if (!inFlight && (failedBuild || hit.length === 0)) {
      console.log(`dispatch-gate: allow supervisor wake retry ${next.id} on #${activeIssue} (comment=${commentId})`);
      process.exit(0);
    }
    deny('translator already in flight');
  }
  if (!wake || String(wake.comment_id) !== commentId || String(wake.issue) !== activeIssue
      || wake.batch !== next.id || target !== 'Translator') deny('no matching supervisor wake receipt');
  console.log(`dispatch-gate: allow supervisor wake ${next.id} on #${activeIssue} (comment=${commentId})`);
  process.exit(0);
}

if (!body.includes(marker) || !body.includes(`承接 ${next.id}（`)) deny('not current batch dispatch');

// 权威签发记录是续跑令牌：由 CI 写入 main，保证一条派工只对应一次真实 NPC 运行
const receipt = next.dispatch_receipt;
if (!receipt || String(receipt.issue) !== activeIssue || String(receipt.batch) !== next.id
    || String(receipt.comment_id) !== commentId || receipt.role !== target) {
  deny('no matching main dispatch receipt');
}
// 仅允许签发凭据对应的那一次调用；同批重复评论/重放均无签发记录
// observability 的 create_time 可能比评论晚 1~2 秒，按 ±60s 窗口匹配，再用 sn 唯一性防重放
const issued = ts(receipt?.create_time);
const match = items.filter((x) => x.event === 'issue.comment@npc' && Number(x.iid) === Number(activeIssue)
  && x.npc_name === target && x.work_mode === 1 && x.status === 0
  && Math.abs(ts(x.create_time) - issued) <= windowSec * 1000
  && (!receipt.sn || !x.sn || x.sn === receipt.sn));
if (match.length !== 1) deny('dispatch already consumed or not observed');
if (receipt.sn && match[0].sn !== receipt.sn) deny('dispatch sn mismatch');

console.log(`dispatch-gate: allow ${next.id} ${target} on #${activeIssue} (comment=${commentId})`);
