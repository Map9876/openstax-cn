// 架构 v7 唯一调度器：核验 main 译文 → 更新 registry/toc/PROGRESS → 滚动承接 Issue → 签发唯一工作模式派工
// 由 main 的 pull_request.merged 与 crontab: */30 * * * * 驱动；全局单锁串行，不建 PR、不评论汇报（只发派工评论）
import fs from 'node:fs';
import path from 'node:path';
import { execFileSync, spawnSync } from 'node:child_process';

const root = process.cwd();
const ws = process.env.CNB_BUILD_WORKSPACE || root;
const read = (p) => fs.readFileSync(path.join(root, p), 'utf8');
const write = (p, s) => fs.writeFileSync(path.join(root, p), s);
const json = (p) => JSON.parse(read(p));
const saveJson = (p, v) => write(p, JSON.stringify(v, null, 2) + '\n');
const now = () => new Date().toISOString();

const run = (cmd, args = []) => {
  try { return execFileSync(cmd, args, { encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'] }); }
  catch (e) { throw new Error(`${cmd} ${args.join(' ')} failed:\n${e.stdout || ''}${e.stderr || ''}`); }
};
// 先对齐权威 main，拿最新签发状态；避免旧快照重复派工
run('git', ['fetch', 'origin', 'main']);
run('git', ['checkout', '-B', 'main', 'origin/main']);

const inRepo = (cmd, args, opts = {}) => {
  const r = spawnSync(cmd, args, { cwd: ws, encoding: 'utf8', stdio: opts.stdio });
  if (r.status !== 0) throw new Error(`${cmd} ${args.join(' ')} failed:\n${r.stdout || ''}${r.stderr || ''}`);
  return r.stdout;
};
const token = process.env.CNB_TOKEN_FOR_WORKBUDDYCODE || process.env.CNB_TOKEN;
const repo = process.env.CNB_REPO_SLUG;
const endpoint = process.env.CNB_API_ENDPOINT || 'https://api.cnb.cool';
const api = (method, urlPath, body) => {
  if (!repo || !token) return null;
  const args = ['-sS', '-X', method, '-H', `Authorization: Bearer ${token}`,
    '-H', 'Accept: application/vnd.cnb.api+json'];
  if (body) args.push('-H', 'Content-Type: application/json', '-d', JSON.stringify(body));
  args.push(urlPath.startsWith('http') ? urlPath : `${endpoint}/${repo}/-/${urlPath}`);
  const raw = run('curl', args);
  try { return JSON.parse(raw); } catch { return { errcode: -1, errmsg: raw.slice(0, 120) }; }
};
const call = (repo && token) ? api : null;
const getComments = (issue) => {
  if (!call) return null;
  const c = call('GET', `issues/${issue}/comments?page_size=100`);
  return Array.isArray(c) ? c : (c && !c.errcode ? (c.data || []) : null);
};
const getActions = () => {
  if (!call) return [];
  const c = call('GET', 'npc-observability/actions?page_size=100');
  return Array.isArray(c) ? c : (c && !c.errcode ? (c.items || c.data || []) : []);
};

const cfg = json('docs/ops/config.json');
const queue = json('docs/ops/queue.json');
const registryPath = 'data/registry/books.json';
const registry = json(registryPath);
const translated = {};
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
  translated[b.slug] = trFiles;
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
const arch = `- 架构 v7：唯一调度器 + 签发式单次派工、事件驱动多角色接力、零汇报、大批量并发翻译、PR 流水线自动合并；当前批次 ${queue.current}（承接 Issue #${queue.issue}）`;
for (let i = 0; i < lines.length; i++) {
  if (lines[i].startsWith('- 教材覆盖：')) lines[i] = coverage;
  if (lines[i].startsWith('- 架构 v')) lines[i] = arch;
  if (lines[i].startsWith('PM 派词组')) lines[i] = 'CI 事件驱动推进大批次 → 签发唯一工作模式派工 → Translator 一次翻完 → PR 自动合并 → CI 登记并派下一批（零汇报）。';
}
write('PROGRESS.md', lines.join('\n'));

const batches = json('docs/ops/batches.json');
const done = (b) => b.slugs.every((s) => translated[b.book]?.includes(s));
for (const b of batches.pending || []) {
  if (done(b)) {
    b.state = 'completed';
    delete b.dispatch_receipt;
    if (!batches.completed.some((x) => x.id === b.id)) batches.completed.push(b);
  }
}
batches.pending = (batches.pending || []).filter((b) => b.state !== 'completed');

// 权威状态先提交 main，再发外部副作用；CI 侧失败可安全重试
const marker0 = cfg.dispatch_marker || '【派工】';
// 用平台工作模式调用记录与派工评论时间匹配，已真实派工即不再重复发评论
const dispatchedCommentIds = (actions) => {
  const comments = getComments(queue.issue) || [];
  const used = new Set();
  for (const x of actions) {
    if (x.event !== 'issue.comment@npc' || Number(x.iid) !== Number(queue.issue)
      || x.npc_name !== 'Translator' || x.work_mode !== 1 || x.status !== 0) continue;
    const minute = String(x.create_time || '').slice(0, 16);
    const c = comments.find((y) => !used.has(y.id) && String(y.created_at || '').slice(0, 16) === minute
      && (y.body || '').includes(marker0));
    if (c) used.add(c.id);
  }
  return used;
};

const persistState = () => {
  const files = ['docs/ops/queue.json', 'docs/ops/heartbeat.json', 'docs/ops/batches.json', 'PROGRESS.md', registryPath,
    ...registry.books.map((b) => `data/books/${b.slug}/toc.json`)];
  run('git', ['add', ...files]);
  if (run('git', ['diff', '--cached', '--name-only']).trim()) {
    run('git', ['commit', '-m', `chore(progress): sync state ${queue.current || 'idle'} on #${queue.issue}`]);
    run('git', ['push', '--force-with-lease', 'origin', 'HEAD:main']);
    console.log(`progress: state committed to main (issue=#${queue.issue})`);
  } else {
    console.log('progress: state unchanged on main');
  }
};

// 承接 Issue 滚动：达阈值先建「承接自 #N」新 Issue、切 queue.issue、关闭旧 Issue；幂等
if (call) {
  const detail = call('GET', `issues/${queue.issue}`);
  const currentComments = getComments(queue.issue);
  const commentCount = currentComments ? currentComments.length : (detail?.comment_count || 0);
  const openIssues = call('GET', 'issues?state=open&page_size=50');
  const openList = Array.isArray(openIssues) ? openIssues : (openIssues && !openIssues.errcode ? (openIssues.data || []) : null);
  const marker = `承接自 #${queue.issue}`;
  const fresh = openList && openList.find((x) => (x.body || '').includes(marker));
  if (fresh && Number(fresh.number) !== Number(queue.issue)) {
    const old = Number(queue.issue);
    queue.issue = Number(fresh.number);
    batches.issue = queue.issue;
    saveJson('docs/ops/queue.json', queue);
    saveJson('docs/ops/batches.json', batches);
    persistState();
    call('PATCH', `issues/${old}`, { state: 'closed', state_reason: 'completed' });
    console.log(`progress: adopt rollover #${old} -> #${queue.issue}`);
  } else if (commentCount >= cfg.issue_max_comments) {
    const old = Number(queue.issue);
    const created = call('POST', 'issues', {
      title: `词组汉化接力：${batches.pending[0]?.id || '下一大批'}（${marker}）`,
      body: `${marker}\n\n架构 v7 事件驱动滚动：#${old} 评论数达 ${cfg.issue_max_comments} 条，后续翻译在 #${old} 不再派工；本 Issue 作为新的单一活性承接 Issue。`,
    });
    if (created && !created.errcode) {
      const num = Number(String(created.number || created.data?.number || '').replace(/^#/, ''));
      if (num && num !== old) {
        queue.issue = num;
        batches.issue = num;
        saveJson('docs/ops/queue.json', queue);
        saveJson('docs/ops/batches.json', batches);
        persistState();
        call('PATCH', `issues/${old}`, { state: 'closed', state_reason: 'completed' });
        console.log(`progress: rollover #${old} -> #${num}`);
      }
    } else {
      console.warn(`progress: rollover create failed (${created?.errcode}: ${created?.errmsg}), retry next run`);
    }
  }
}

const next = batches.pending[0] || null;
const marker = cfg.dispatch_marker || '【派工】';

if (next) {
  next.issue = queue.issue;
  next.state = 'dispatched';
  queue.current = next.id;
  batches.current = next.id;
  saveJson('docs/ops/queue.json', queue);
  saveJson('docs/ops/batches.json', batches);
  saveJson('docs/ops/heartbeat.json', {
    last_run_at: now(), last_action: 'dispatch', last_issue: queue.issue, last_role: 'Translator', last_n: next.id,
  });
  persistState();

  const actions = getActions();
  const usedComments = dispatchedCommentIds(actions);
  const comments = getComments(queue.issue) || [];
  const existing = comments.find((c) => usedComments.has(c.id)
    && (c.body || '').includes(`承接 ${next.id}（`));
  const receiptOk = (r) => {
    if (!r || !r.create_time) return false;
    const rt = Date.parse(String(r.create_time || ''));
    const action = actions.find((x) => x.event === 'issue.comment@npc' && Number(x.iid) === Number(queue.issue)
      && x.npc_name === 'Translator' && x.work_mode === 1 && x.status === 0
      && Math.abs(Date.parse(String(x.create_time || '')) - rt) <= 60000);
    const st = (comments.find((c) => String(c.id) === String(r.comment_id))?.statuses?.npc || [])
      .flatMap((x) => x.statuses || []).map((x) => x.state);
    const stale = st.includes('error') && action && (r.sn ? action.sn !== r.sn : Boolean(action.sn));
    return Boolean(action) && (!st.includes('error') || stale);
  };
  if (receiptOk(next.dispatch_receipt) || (existing && !next.dispatch_receipt)) {
    if (!next.dispatch_receipt && existing) {
      const existingMs = Date.parse(String(existing.created_at || ''));
      const action = actions.find((x) => x.event === 'issue.comment@npc' && Number(x.iid) === Number(queue.issue)
        && x.npc_name === 'Translator' && x.work_mode === 1 && x.status === 0
        && Math.abs(Date.parse(String(x.create_time || '')) - existingMs) <= 60000);
      if (!next.dispatch_receipt || !next.dispatch_receipt.create_time) {
        next.dispatch_receipt = {
          issue: queue.issue, batch: next.id, comment_id: String(existing.id), role: 'Translator',
          create_time: action?.create_time || existing.created_at,
          ...(action?.sn ? { sn: action.sn } : {}),
        };
      }
      saveJson('docs/ops/batches.json', batches);
      persistState();
    }
    console.log(`progress: ${next.id} already dispatched on #${queue.issue}, skip`);
  } else if (call) {
    const body = `${marker} @kfc50/OpenStax-cn(Translator)\n`
      + `承接 ${next.id}（工作模式）：一次翻译 ${next.slugs.length} 页，book=${next.book}。\n`
      + `slugs: ${next.slugs.join(' ')}\n`
      + `目标：按段落级 block id 产出 data/books/${next.book}/pages/<slug>.json 与 data/translations/${next.book}/<slug>.json，同步 translated_pages；四份 check 与 node --check 全绿。\n`
      + `分支：npc/translator/${next.id}-${next.book}-batch\n`
      + `交付：提交并建 PR（正文含 Ref: #${queue.issue}；派工 Ref #${queue.issue}）；不评论、不 @、不合并，PR 由流水线自动合并。`;
    try {
      const before = new Set((getComments(queue.issue) || []).map((c) => String(c.id)));
      const issuedAt = now();
      const posted = call('POST', `issues/${queue.issue}/comments`, { body, work_mode: true });
      if (posted?.errcode) throw new Error(`POST comment failed: ${posted.errcode} ${posted.errmsg}`);
      const created = (getComments(queue.issue) || []).find((c) => !before.has(String(c.id))
        && (c.body || '').includes(`承接 ${next.id}（`));
      if (!created) {
        console.warn('progress: dispatch failed (comment not visible), retry next run');
      } else {
      const createdMs = Date.parse(String(created.created_at || ''));
      const after = getActions().find((x) => x.event === 'issue.comment@npc' && Number(x.iid) === Number(queue.issue)
        && x.npc_name === 'Translator' && x.work_mode === 1 && x.status === 0
        && Math.abs(Date.parse(String(x.create_time || '')) - createdMs) <= 60000);
      next.dispatched_at = issuedAt;
      next.dispatch_receipt = {
        issue: queue.issue, batch: next.id, comment_id: String(created.id), role: 'Translator',
        create_time: after?.create_time || created.created_at,
        ...(after?.sn ? { sn: after.sn, create_time: after.create_time } : {}),
      };
      saveJson('docs/ops/batches.json', batches);
      persistState();
      console.log(`progress: dispatched ${next.id} (${next.slugs.length} pages) on #${queue.issue} (comment=${created.id})`);
      }
    } catch (e) {
      console.warn(`progress: dispatch failed (${e.message.slice(0, 300)}), retry next run`);
    }
  }
} else {
  queue.current = null;
  batches.current = null;
  saveJson('docs/ops/queue.json', queue);
  saveJson('docs/ops/batches.json', batches);
  saveJson('docs/ops/heartbeat.json', {
    last_run_at: now(), last_action: 'idle', last_issue: queue.issue, last_role: 'Translator', last_n: '',
  });
  persistState();
}
console.log(`progress: current=${queue.current} issue=${queue.issue} coverage=${coverage}`);
