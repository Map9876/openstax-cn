// 架构 v8：合并后机械记账（核验译文 → 更新 registry/toc/PROGRESS → 滚动承接 Issue）
// 不派工、不唤醒 NPC、不建 PR；接力由 Translator / Reviewer / Overseer 互相 @ 完成
import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';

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
if (!process.argv.includes('--report-only')) {
  run('git', ['fetch', 'origin', 'main']);
  run('git', ['checkout', '-B', 'main', 'origin/main']);
}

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
const list = (r, key) => Array.isArray(r) ? r : (r && !r.errcode ? (r.data?.[key] || r.data || r[key] || []) : null);

const cfg = json('docs/ops/config.json');
const queue = json('docs/ops/queue.json');
const registryPath = 'data/registry/books.json';
const registry = json(registryPath);
const translated = {};
for (const b of registry.books) {
  const trDir = path.join(root, 'data/translations', b.slug);
  const pageDir = path.join(root, 'data/books', b.slug, 'pages');
  const trFiles = fs.existsSync(trDir) ? fs.readdirSync(trDir).filter((f) => f.endsWith('.json')).map((f) => f.slice(0, -5)).sort() : [];
  const pageFiles = fs.existsSync(pageDir) ? fs.readdirSync(pageDir).filter((f) => f.endsWith('.json')).map((f) => f.slice(0, -5)).sort() : [];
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

for (const script of ['check-data', 'check-plan-docs', 'check-relay', 'check-site', 'check-site-catalog']) {
  run('node', [`tools/${script}.mjs`]);
}

const batches = json('docs/ops/batches.json');
const done = (b) => translated[b.book]?.length >= b.slugs.length && b.slugs.every((s) => translated[b.book].includes(s));
for (const b of batches.pending || []) {
  if (done(b)) {
    b.state = 'completed';
    delete b.dispatch_receipt;
    if (!batches.completed.some((x) => x.id === b.id)) batches.completed.push(b);
  }
}
batches.pending = (batches.pending || []).filter((b) => b.state !== 'completed');
batches.current = batches.pending[0]?.id || null;
queue.current = batches.current;
const next = batches.pending[0];
saveJson('docs/ops/queue.json', queue);
saveJson('docs/ops/batches.json', batches);
if (process.argv.includes('--report-only')) {
  console.log('progress: report only');
  process.exit(0);
}
saveJson('docs/ops/heartbeat.json', {
  last_run_at: now(), last_action: next ? 'progress' : 'idle', last_issue: queue.issue,
  last_role: 'Translator', last_n: next?.id || '',
});

const lines = read('PROGRESS.md').split('\n');
const pct = (b) => (b.page_count ? (b.translated_pages / b.page_count * 100).toFixed(2) : '0.00');
const coverage = '教材覆盖：' + registry.books.map((b) => `${b.slug} ${b.translated_pages}/${b.page_count}（${pct(b)}%）`).join('、');
const arch = `- 架构 v8：多 NPC 互相监督接力（Translator → Reviewer → Overseer），CI 只做静态校验/自动合并/记账；当前批次 ${queue.current || 'idle'}（承接 Issue #${queue.issue}）`;
for (let i = 0; i < lines.length; i++) {
  if (lines[i].startsWith('- 教材覆盖：')) lines[i] = coverage;
  if (lines[i].startsWith('- 架构 v')) lines[i] = arch;
  if (lines[i].startsWith('PM 派词组')) lines[i] = 'Translator 翻完整批建 PR → Reviewer 监督合并并 @ 派下一批 → Overseer 每 10 分钟巡检唤醒；CI 合并后自动记账。';
}
write('PROGRESS.md', lines.join('\n'));

const persistState = () => {
  const files = ['docs/ops/queue.json', 'docs/ops/heartbeat.json', 'docs/ops/batches.json', 'PROGRESS.md', registryPath,
    ...registry.books.map((b) => `data/books/${b.slug}/toc.json`)];
  run('git', ['add', ...files]);
  if (run('git', ['diff', '--cached', '--name-only']).trim()) {
    run('git', ['commit', '-m', `chore(progress): sync state ${queue.current || 'idle'} on #${queue.issue}`]);
    run('git', ['push', 'origin', 'HEAD:main']);
    console.log(`progress: state committed to main (issue=#${queue.issue})`);
  } else {
    console.log('progress: state unchanged on main');
  }
};

// 承接 Issue 幂等滚动：达阈值先建「承接自 #N」新 Issue、切 queue.issue、关闭旧 Issue
if (call) {
  const detail = call('GET', `issues/${queue.issue}`);
  const comments = list(call('GET', `issues/${queue.issue}/comments?page_size=100`), 'data') || [];
  const commentCount = comments.length || detail?.comment_count || 0;
  const openList = list(call('GET', 'issues?state=open&page_size=50'), 'data') || [];
  const marker = `承接自 #${queue.issue}`;
  const fresh = openList.find((x) => (x.body || '').includes(marker));
  // 目录页有缺口但队列为空时，仅补建 pending 批次，不新建/关闭承接 Issue
  const catalog = json('data/registry/site-catalog.json');
  const planned = new Set([...(batches.completed || []), ...(batches.pending || [])]
    .flatMap((x) => x.slugs.map((s) => x.book + '/' + s)));
  const missing = catalog.books.flatMap((bk) => bk.pages
    .map((p) => bk.slug + '/' + p.slug).filter((s) => !planned.has(s)));
  if (!next && missing.length) {
    const byBook = new Map();
    for (const key of missing) {
      const [book, slug] = key.split('/');
      if (!byBook.has(book)) byBook.set(book, []);
      byBook.get(book).push(slug);
    }
    const filled = [];
    for (const [book, slugs] of byBook) {
      for (let i = 0; i < slugs.length; i += cfg.batch_size) {
        const chunk = slugs.slice(i, i + cfg.batch_size);
        const pad = [...(translated[book] || [])].filter((x) => !chunk.includes(x))
          .slice(0, cfg.batch_size - chunk.length);
        while (chunk.length + pad.length < cfg.batch_size) pad.push(chunk[pad.length % chunk.length]);
        filled.push({ id: 'G' + Date.now().toString(36).toUpperCase() + '-' + String(filled.length + 1).padStart(3, '0'), book,
          slugs: chunk.concat(pad), issue: queue.issue, state: 'pending', source: 'catalog-gap' });
      }
    }
    batches.issue = queue.issue;
    batches.pending = filled;
    batches.current = filled[0]?.id || null;
    queue.current = batches.current;
    saveJson('docs/ops/queue.json', queue);
    saveJson('docs/ops/batches.json', batches);
    persistState();
    console.log(`progress: refilled ${filled.length} batches from catalog gap (${missing.length} pages)`);
  }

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
      title: `词组汉化接力：${next?.id || '下一大批'}（${marker}）`,
      body: `${marker}\n\n架构 v8 多 NPC 互相监督接力：#${old} 评论数达 ${cfg.issue_max_comments} 条，后续翻译在 #${old} 不再派工；本 Issue 作为新的单一活性承接 Issue。`,
    });
    const num = Number(String(created?.number || created?.data?.number || '').replace(/^#/, ''));
    if (created && !created.errcode && num && num !== old) {
      queue.issue = num;
      batches.issue = num;
      if (next) next.issue = num;
      for (const b of batches.pending) b.issue = num;
      saveJson('docs/ops/queue.json', queue);
      saveJson('docs/ops/batches.json', batches);
      persistState();
      call('PATCH', `issues/${old}`, { state: 'closed', state_reason: 'completed' });
      console.log(`progress: rollover #${old} -> #${num}`);
    }
  }
}
persistState();
console.log(`progress: current=${queue.current} issue=${queue.issue} coverage=${coverage}`);
