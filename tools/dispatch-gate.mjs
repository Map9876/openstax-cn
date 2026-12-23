// 事件驱动派工门禁：只放行 CI 发出的当前 Issue 派工评论，其余历史/汇报评论直接短路退出
// 运行在 issue.comment@npc / pull_request.comment@npc 的 npc:go 之前；exit 1 终止构建
import fs from 'node:fs';

const body = process.env.CNB_COMMENT_BODY || process.env.CNB_NPC_TRIGGER_CONTENT || '';
const role = process.env.CNB_NPC_NAME || process.env.CNB_BUILD_USER_NPC_NAME || '';
const gate = JSON.parse(fs.readFileSync('docs/ops/config.json', 'utf8'));
const activeIssue = Number(JSON.parse(fs.readFileSync('docs/ops/queue.json', 'utf8')).issue);

const marker = gate.dispatch_marker || '【派工】';
console.log(`dispatch-gate: debug role=${role} bodyLen=${body.length} marker=${body.includes(marker)} ref=${body.includes(`Ref #${activeIssue}`)}`);
const isDispatch = (role === 'Dispatcher' || role === 'Translator' || role === 'Closeout')
  && body.includes(marker)
  && /@kfc50\/OpenStax-cn\((Translator|Closeout)\)/.test(body)
  && (activeIssue ? body.includes(`Ref #${activeIssue}`) : true);

if (!isDispatch) {
  console.log('dispatch-gate: skip (not an active dispatch)');
  process.exit(1);
}
console.log(`dispatch-gate: allow ${role} -> ${body.match(/@kfc50\/OpenStax-cn\((Translator|Closeout)\)/)[1]}`);
