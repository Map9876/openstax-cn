// 架构 v4 无 AI 进度登记：核验 main 译文 → 更新 registry/toc/PROGRESS/batches/queue/heartbeat → 按评论数滚动承接 Issue
// 注意：本文件运行于 CI，所有变更直接提交 main；不建 PR、不评论、不 @
// 由 main 的 crontab: */3 * * * * 驱动，只需 repo-issue:r（滚动时另需写权限，缺失则记 rollover_pending）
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
const api = () => {
  const repo = process.env.CNB_REPO_SLUG;
  const token = process.env.CNB_TOKEN_FOR_WORKBUDDYCODE || process.env.CNB_TOKEN;
  const endpoint = process.env.CNB_API_ENDPOINT || 'https://api.cnb.cool';
  if (!repo || !token) return null;
  return (p, method = 'GET', body) => {
    const args = ['-sS', '-X', method, '-H', `Authorization: Bearer ${token}`,
      '-H', 'Accept: application/vnd.cnb.api+json'];
    if (body) args.push('-H', 'Content-Type: application/json', '-d', JSON.stringify(body));
    args.push(`${endpoint}/${repo}/-/issues/${p}`);
    return JSON.parse(run('curl', args));
  };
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

// 更新 PROGRESS.md 覆盖率与当前架构说明
const lines = read('PROGRESS.md').split('\n');
const pct = (b) => (b.page_count ? (b.translated_pages / b.page_count * 100).toFixed(2) : '0.00');
const coverage = '教材覆盖：' + registry.books.map((b) => `${b.slug} ${b.translated_pages}/${b.page_count}（${pct(b)}%）`).join('、');
const arch = `- 架构 v4：单 Translator 自驱直推 main、零 @ 汇报、CI 登记进度、按评论数事件驱动滚动承接 Issue；当前批次 ${json('docs/ops/queue.json').current}（承接 Issue #${json('docs/ops/queue.json').issue}）`;
for (let i = 0; i < lines.length; i++) {
  if (lines[i].startsWith('- 教材覆盖：')) lines[i] = coverage;
  if (lines[i].startsWith('- 架构 v')) lines[i] = arch;
  if (lines[i].startsWith('PM 派词组')) lines[i] = 'Translator 直推 main → CI 自动登记进度并滚动承接 Issue → 下一词组（零 @、零交班评论、零状态 PR）。';
}
write('PROGRESS.md', lines.join('\n'));

// 批次状态：已全部翻译的批次标 completed
const batches = json('docs/ops/batches.json');
const done = (b) => b.slugs.every((s) => count[b.book]?.includes(s));
for (const b of [...(batches.pending || []), ...(batches.completed || [])]) {
  if (done(b)) {
    b.state = 'completed';
    if (!batches.completed.some((x) => x.id === b.id)) batches.completed.push(b);
  }
}
batches.pending = (batches.pending || []).filter((b) => b.state !== 'completed');

// 按队列顺序找下一个未完成批次
const queue = json('docs/ops/queue.json');
const next = batches.pending[0] || null;
if (next) {
  queue.current = next.id;
  queue.issue = next.issue || queue.issue;
  batches.current = next.id;
  for (const item of queue.items || []) {
    if (item.id === next.id && item.state !== 'completed') item.state = 'dispatched';
  }
} else {
  queue.current = null;
  batches.current = null;
}
queue.updated_at = now();
batches.issue = queue.issue;
saveJson('docs/ops/queue.json', queue);
saveJson('docs/ops/batches.json', batches);
saveJson('docs/ops/heartbeat.json', {
  last_run_at: now(),
  last_action: next ? 'dispatch' : 'idle',
  last_issue: queue.issue,
  last_role: 'Translator',
  last_n: queue.current || '',
});

// 事件驱动滚动：承接 Issue 评论数达阈值即建新 Issue 并关闭旧 Issue
const call = api();
if (call) {
  const detail = call(String(queue.issue));
  if (!detail.errcode && (detail.comment_count || 0) >= cfg.issue_max_comments) {
    const old = Number(queue.issue);
    const created = call('', 'POST', {
      title: `词组汉化接力：${batches.current || '下一词组'}（承接自 #${old}）`,
      body: `承接自 #${old}\n\n架构 v4 自动滚动：#${old} 评论数达 ${cfg.issue_max_comments} 条，后续翻译在 #${old} 不再派工、不再交班；本 Issue 作为新的单一活性承接 Issue。`,
    });
    if (created.errcode) {
      console.warn(`progress: rollover create failed (${created.errcode}: ${created.errmsg}), retry next run`);
    } else {
      const raw = created.number || created.data?.number;
      const fresh = Number(String(raw).replace(/^#/, ''));
      if (fresh && fresh !== old) {
        call(`${old}`, 'PATCH', { state: 'closed' });
        queue.issue = fresh;
        batches.issue = fresh;
        if (next) next.issue = fresh;
        saveJson('docs/ops/queue.json', queue);
        saveJson('docs/ops/batches.json', batches);
        console.log(`progress: rollover #${old} -> #${fresh}`);
      }
    }
  }
}
console.log(`progress: current=${queue.current} issue=${queue.issue} coverage=${coverage}`);
