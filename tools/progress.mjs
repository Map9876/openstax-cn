// 架构 v5 无 AI 进度引擎：核验 main 译文 → 更新 registry/toc/PROGRESS → 滚动承接 Issue → 推进下一大批 → 工作模式派 Translator
// 由 main 的 pull_request.merged 与 crontab: */30 * * * * 驱动；不建 PR、不评论汇报（只发派工评论）
import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';

const root = process.cwd();
const read = (p) => fs.readFileSync(path.join(root, p), 'utf8');
const write = (p, s) => fs.writeFileSync(path.join(root, p), s);
const json = (p) => JSON.parse(read(p));
const saveJson = (p, v) => write(p, JSON.stringify(v, null, 2) + '\n');
const now = () => new Date().toISOString();

const run = (cmd, args = []) => {
  try { return execFileSync(cmd, args, { encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'] }); }
  catch (e) { throw new Error(`${cmd} ${args.join(' ')} failed:\n${e.stdout || ''}${e.stderr || ''}`); }
};
const token = process.env.CNB_TOKEN_FOR_WORKBUDDYCODE || process.env.CNB_TOKEN;
const repo = process.env.CNB_REPO_SLUG;
const endpoint = process.env.CNB_API_ENDPOINT || 'https://api.cnb.cool';
const api = (p, method = 'GET', body) => {
  if (!repo || !token) return null;
  const args = ['-sS', '-X', method, '-H', `Authorization: Bearer ${token}`,
    '-H', 'Accept: application/vnd.cnb.api+json'];
  if (body) args.push('-H', 'Content-Type: application/json', '-d', JSON.stringify(body));
  const path = p === '' && method === 'POST'
    ? `${endpoint}/${repo}/-/issues/${queue.issue}/comments`
    : `${endpoint}/${repo}/-/issues/${p}`;
  args.push(path);
  const raw = run('curl', args);
  try { return JSON.parse(raw); }
  catch { return { errcode: -1, errmsg: raw.slice(0, 120) }; }
};

const cfg = json('docs/ops/config.json');
const registryPath = 'data/registry/books.json';
const registry = json(registryPath);
const count = {};
for (const b of registry.books) {
  const trDir = path.join(root, 'data/translations', b.slug);
  const pageDir = path.join(root, 'data/books', b.slug, 'pages');
  const trFiles = fs.existsSync(trDir)
    ? fs.readdirSync(trDir).filter((f) => f.endsWith('.json')).map((f) => f.slice(0, -5)).sort() : [];
  const pageFiles = fs.existsSync(pageDir)
    ? fs.readdirSync(pageDir).filter((f) => f.endsWith('.json')).map((f) => f.slice(0, -5)).sort() : [];
  if (JSON.stringify(trFiles) !== JSON.stringify(pageFiles)) {
    throw new Error(`progress: ${b.slug} pages/translations mismatch (${pageFiles.length} vs ${trFiles.length})`);
  }
  count[b.slug] = trFiles;
  const tocPath = `data/books/${b.slug}/toc.json`;
  const toc = json(tocPath);
  if (toc.translated_pages !== trFiles.length || b.translated_pages !== trFiles.length) {
    b.translated_pages = trFiles.length;
    toc.translated_pages = trFiles.length;
    saveJson(tocPath, toc);
  }
}
saveJson(registryPath, registry);

for (const script of ['check-data', 'check-plan-docs', 'check-relay', 'check-site']) {
  run('node', [`tools/${script}.mjs`]);
}
run('node', ['--check', 'src/js/app.js', 'src/js/i18n.js', 'src/js/render.js']);

const lines = read('PROGRESS.md').split('\n');
const pct = (b) => (b.page_count ? (b.translated_pages / b.page_count * 100).toFixed(2) : '0.00');
const coverage = '教材覆盖：' + registry.books.map((b) => `${b.slug} ${b.translated_pages}/${b.page_count}（${pct(b)}%）`).join('、');
const queue = json('docs/ops/queue.json');
const arch = `- 架构 v5：事件驱动多角色接力、零汇报、大批量并发翻译、PR 流水线自动合并；当前批次 ${queue.current}（承接 Issue #${queue.issue}）`;
for (let i = 0; i < lines.length; i++) {
  if (lines[i].startsWith('- 教材覆盖：')) lines[i] = coverage;
  if (lines[i].startsWith('- 架构 v')) lines[i] = arch;
  if (lines[i].startsWith('PM 派词组')) lines[i] = 'CI 自动推进大批次 → 工作模式派 Translator 一次翻完 → PR 自动合并 → CI 登记并派下一批（零汇报、零 @ 交班）。';
}
write('PROGRESS.md', lines.join('\n'));

const batches = json('docs/ops/batches.json');
const done = (b) => b.slugs.every((s) => count[b.book]?.includes(s));
for (const b of batches.pending || []) {
  if (done(b)) {
    b.state = 'completed';
    if (!batches.completed.some((x) => x.id === b.id)) batches.completed.push(b);
  }
}
batches.pending = (batches.pending || []).filter((b) => b.state !== 'completed');

// 承接 Issue 滚动：达到阈值先建新 Issue、切 queue.issue、关闭旧 Issue；无令牌时跳过，不卡翻译
const call = (repo && token) ? api : null;
let commentList = null;
if (call) {
  const detail = call(`${queue.issue}`);
  const c = call(`${queue.issue}/comments?page_size=100`);
  commentList = Array.isArray(c) ? c : (c && !c.errcode ? (c.data || []) : null);
  const count = commentList ? commentList.length : (detail.comment_count || 0);
  const openIssues = call('?state=open&page_size=50');
  const openList = Array.isArray(openIssues) ? openIssues : (openIssues && !openIssues.errcode ? (openIssues.data || []) : null);
  const marker = `承接自 #${queue.issue}`;
  const fresh = openList && openList.find((x) => (x.body || '').includes(marker));
  if (fresh && Number(fresh.number) !== Number(queue.issue)) {
    const old = Number(queue.issue);
    call(`${old}`, 'PATCH', { state: 'closed', state_reason: 'completed' });
    queue.issue = Number(fresh.number);
    batches.issue = queue.issue;
    saveJson('docs/ops/queue.json', queue);
    saveJson('docs/ops/batches.json', batches);
    console.log(`progress: adopt existing rollover #${old} -> #${queue.issue}`);
  } else if (count >= cfg.issue_max_comments) {
    const old = Number(queue.issue);
    const created = call('', 'POST', {
      title: `词组汉化接力：${batches.pending[0]?.id || '下一大批'}（承接自 #${old}）`,
      body: `${marker}\n\n架构 v5 事件驱动滚动：#${old} 评论数达 ${cfg.issue_max_comments} 条，后续翻译在 #${old} 不再派工；本 Issue 作为新的单一活性承接 Issue。`,
    });
    if (created.errcode) {
      console.warn(`progress: rollover create failed (${created.errcode}: ${created.errmsg}), retry next run`);
    } else {
      const num = Number(String(created.number || created.data?.number || '').replace(/^#/, ''));
      if (num && num !== old) {
        call(`${old}`, 'PATCH', { state: 'closed', state_reason: 'completed' });
        queue.issue = num;
        batches.issue = num;
        saveJson('docs/ops/queue.json', queue);
        saveJson('docs/ops/batches.json', batches);
        console.log(`progress: rollover #${old} -> #${num}`);
      }
    }
  }
}

const next = batches.pending[0] || null;

// 派工去重：当前 Issue 已有本批次工作模式派工（含旧稿缺 Ref #）则不重复派
const comments = commentList || null;
const marker = cfg.dispatch_marker || '【派工】';
const alreadyDispatched = Boolean(commentList && next && commentList.some((c) => {
  const body = c.body || '';
  return body.includes(marker) && body.includes(`承接 ${next.id}（`) && !body.includes('【收尾】');
}));
if (next) {
  next.issue = queue.issue;
  next.state = 'dispatched';
  queue.current = next.id;
  batches.current = next.id;
  saveJson('docs/ops/queue.json', queue);
  saveJson('docs/ops/batches.json', batches);
  if (call && !alreadyDispatched) {
    const branch = `npc/translator/${next.id}-${next.book}-batch`;
    const slugList = next.slugs.join(' ');
    const body = `${marker} @kfc50/OpenStax-cn(Translator)\n`
      + `承接 ${next.id}（工作模式）：一次翻译 ${next.slugs.length} 页，book=${next.book}。\n`
      + `slugs: ${slugList}\n`
      + `目标：按段落级 block id 产出 data/books/${next.book}/pages/<slug>.json 与 data/translations/${next.book}/<slug>.json，同步 translated_pages；四份 check 与 node --check 全绿。\n`
      + `分支：${branch}\n`
      + `交付：提交并建 PR（正文含 Ref: #${queue.issue}；派工 Ref #${queue.issue}）；不评论、不 @、不合并，PR 由流水线自动合并。`;
    const res = call('', 'POST', { body });
    if (res.errcode) console.warn(`progress: dispatch failed (${res.errcode}: ${res.errmsg}), retry next run`);
    else console.log(`progress: dispatched ${next.id} (${next.slugs.length} pages) on #${queue.issue}`);
  }
} else {
  queue.current = null;
  batches.current = null;
  saveJson('docs/ops/queue.json', queue);
  saveJson('docs/ops/batches.json', batches);
}
saveJson('docs/ops/heartbeat.json', {
  last_run_at: now(),
  last_action: next ? 'dispatch' : 'idle',
  last_issue: queue.issue,
  last_role: 'Translator',
  last_n: queue.current || '',
});
// 状态必须落 main：dispatch-gate 从 queue.json 读取 activeIssue，否则滚动后无法放行新 Issue 派工
try {
  run('git', ['add', 'docs/ops/queue.json', 'docs/ops/heartbeat.json', 'docs/ops/batches.json', 'PROGRESS.md', registryPath,
    ...registry.books.map((b) => `data/books/${b.slug}/toc.json`)]);
  if (run('git', ['diff', '--cached', '--quiet']).length === 0) {
    run('git', ['commit', '-m', `chore(progress): sync state ${queue.current || 'idle'} on #${queue.issue}`]);
    run('git', ['pull', '--rebase', 'origin', 'main']);
    run('git', ['push', 'origin', 'HEAD:main']);
    console.log(`progress: state committed to main (issue=#${queue.issue})`);
  }
} catch (e) {
  console.warn(`progress: state commit skipped (${e.message}), retry next run`);
}
console.log(`progress: current=${queue.current} issue=${queue.issue} coverage=${coverage}`);
