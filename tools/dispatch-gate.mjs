// 事件驱动派工门禁：只放行 CI 发出的当前 Issue 派工评论，其余历史/汇报评论直接短路退出
// 运行在 issue.comment@npc / pull_request.comment@npc 的 npc:go 之前；exit 1 终止构建
import fs from 'node:fs';
import { execFileSync } from 'node:child_process';

const body = process.env.CNB_COMMENT_BODY || process.env.CNB_NPC_TRIGGER_CONTENT || '';
const role = process.env.CNB_NPC_NAME || process.env.CNB_BUILD_USER_NPC_NAME || '';
const gate = JSON.parse(fs.readFileSync('docs/ops/config.json', 'utf8'));
const activeIssue = Number(JSON.parse(fs.readFileSync('docs/ops/queue.json', 'utf8')).issue);
const marker = gate.dispatch_marker || '【派工】';

// 从权威 main 读取 queue.json，避免构建在旧 sha 上拿到过期 activeIssue
const latest = (() => {
  try { return JSON.parse(execFileSync('git', ['show', 'origin/main:docs/ops/queue.json'], { encoding: 'utf8' })).issue; }
  catch { return activeIssue; }
})();
const currentIssue = Number(latest) || activeIssue;

const isDispatch = (role === 'Dispatcher' || role === 'Translator' || role === 'Closeout')
  && body.includes(marker)
  && /@kfc50\/OpenStax-cn\((Translator|Closeout)\)/.test(body)
  && (currentIssue ? body.includes(`Ref #${currentIssue}`) : true);

if (!isDispatch) {
  console.log(`dispatch-gate: skip (not an active dispatch, issue=#${currentIssue})`);
  process.exit(1);
}
console.log(`dispatch-gate: allow ${role} -> ${body.match(/@kfc50\/OpenStax-cn\((Translator|Closeout)\)/)[1]}`);
