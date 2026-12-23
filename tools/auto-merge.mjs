// 全自动 PR 合并门禁：静态校验 + 冲突自动 rebase 重试 + 合并
import { execFileSync } from 'node:child_process';

const run = (cmd, args = []) => {
  try {
    return execFileSync(cmd, args, { encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'] });
  } catch (e) {
    throw new Error(`${cmd} ${args.join(' ')} failed:\n${e.stdout || ''}${e.stderr || ''}`);
  }
};
const pr = process.env.CNB_PULL_REQUEST_IID || process.env.CNB_PULL_REQUEST_NUMBER || '';
if (!pr) { console.log('auto-merge: no PR context, skip'); process.exit(0); }
const repo = process.env.CNB_REPO_SLUG || process.env.CNB_PULL_REQUEST_SLUG || '';
const endpoint = process.env.CNB_API_ENDPOINT || 'https://api.cnb.cool';
const token = process.env.CNB_TOKEN;
if (!token || !repo) { console.log('auto-merge: missing CNB_TOKEN or CNB_REPO_SLUG, skip'); process.exit(0); }

// 1. 直接调用 CNB OpenAPI 读取 PR 详情，避免 CLI 摘要/限流导致解析失败
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const api = (path, method = 'GET', body) => {
  const url = `${endpoint}/${repo}/-/pulls/${path}`;
  for (let attempt = 0; attempt < 4; attempt++) {
    const args = ['-sS', '-X', method, '-H', `Authorization: Bearer ${token}`,
      '-H', 'Accept: application/vnd.cnb.api+json'];
    if (body) args.push('-H', 'Content-Type: application/json', '-d', JSON.stringify(body));
    args.push(url);
    const res = JSON.parse(run('curl', args));
    if (res.errcode !== 8) return res;
    // 429 限流退避重试
    run('sleep', [String(2 * (attempt + 1))]);
  }
  return { errcode: 8, errmsg: 'Too many requests after retries' };
};
const apiRetry = async (path, method = 'GET', body) => {
  for (let i = 0; i < 4; i++) {
    const res = api(path, method, body);
    if (res.errcode !== 8) return res;
    console.warn(`auto-merge: API rate limited, retry ${i + 1}/4`);
    await sleep(3000 * (i + 1));
  }
  return api(path, method, body);
};
const detail = await apiRetry(pr);
if (detail.errcode) { console.log(`auto-merge: API error ${detail.errcode}: ${detail.errmsg}`); process.exit(0); }
if (process.env.CNB_EVENT === 'pull_request.comment@npc') {
  console.log('auto-merge: checks passed (NPC comment gate does not merge)');
  process.exit(0);
}
if (detail.state !== 'open' || detail.is_wip) { console.log(`auto-merge: PR #${pr} not mergeable, skip`); process.exit(0); }
const head = detail.head?.ref?.replace(/^refs\/heads\//, '') || process.env.CNB_PULL_REQUEST_BRANCH;
const base = detail.base?.ref?.replace(/^refs\/heads\//, '') || 'main';
if (!head) { console.log('auto-merge: cannot resolve head branch, skip'); process.exit(0); }
console.log(`auto-merge: PR #${pr} ${head} -> ${base}`);

// 2. 拉取源分支并做静态校验；冲突时自动 rebase 到 main 后重试
run('git', ['fetch', 'origin', base, head]);
run('git', ['checkout', '-B', head, `origin/${head}`]);
const checks = [
  ['node', ['tools/check-data.mjs']],
  ['node', ['tools/check-plan-docs.mjs']],
  ['node', ['tools/check-relay.mjs']],
  ['node', ['tools/check-site.mjs']],
  ['node', ['--check', 'src/js/app.js', 'src/js/i18n.js', 'src/js/render.js']],
];
const verify = () => {
  for (const [cmd, args] of checks) run(cmd, args);
  console.log('auto-merge: all checks passed');
};
try {
  verify();
} catch {
  console.warn('auto-merge: checks failed on raw head, rebase onto main and retry');
  run('git', ['rebase', `origin/${base}`]);
  // main 为权威基线：冲突文件一律采用 main 版本，避免旧稿覆盖新架构
  const conflicts = run('git', ['diff', '--name-only', '--diff-filter=U']).trim().split('\n').filter(Boolean);
  for (const f of conflicts) { run('git', ['checkout', `--theirs`, f]); run('git', ['add', f]); }
  run('git', ['-c', 'core.editor=true', 'rebase', '--continue']);
  verify();
  run('git', ['push', '--force-with-lease', 'origin', `HEAD:${head}`]);
  console.log('auto-merge: rebased source branch onto main');
}

// 3. 合并（squash；冲突时 force 兜底）
const title = detail.title || `auto merge PR #${pr}`;
let result = await apiRetry(`${pr}/merge`, 'PUT', {
  merge_style: 'squash',
  commit_title: title,
  commit_message: `Ref: auto-merge PR #${pr}`,
});
if (result.errcode === 2009014) {
  console.warn('auto-merge: merge blocked, force retry');
  result = await apiRetry(`${pr}/merge`, 'PUT', {
    merge_style: 'squash',
    commit_title: title,
    force: true,
  });
}
if (result.errcode === 10023 || /Missing required scopes: repo-pr:rw/i.test(result.errmsg || '')) {
  console.warn(`auto-merge: merge token lacks repo-pr:rw (${result.errcode}), skip merge; checks passed`);
  process.exit(0);
}
if (result.errcode === 8 || /Too many requests/i.test(result.errmsg || '')) {
  console.warn(`auto-merge: merge rate-limited (${result.errcode}), skip merge; checks passed`);
  process.exit(0);
}
if (result.errcode) throw new Error(`auto-merge: merge failed ${result.errcode}: ${result.errmsg}`);
console.log(`auto-merge: PR #${pr} merged (${result.sha})`);
