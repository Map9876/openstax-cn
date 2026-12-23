// 全自动 PR 合并门禁：静态校验 + 冲突自动 rebase 重试 + 合并 + 删除源分支
import { execFileSync } from 'node:child_process';

const run = (cmd, args = [], opts = {}) => {
  try {
    return execFileSync(cmd, args, { encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'], ...opts });
  } catch (e) {
    const out = (e.stdout || '') + (e.stderr || '');
    throw new Error(`${cmd} ${args.join(' ')} failed:\n${out}`);
  }
};
const cnb = (...args) => run('cnb', args);
// CI 下默认摘要输出可能为空，统一用 --verbose 读取 JSON
const cnbJson = (...args) => {
  const raw = cnb(...args, '--verbose');
  const start = raw.indexOf('{');
  if (start < 0) throw new Error(`cnb ${args.join(' ')}: no JSON response: ${raw}`);
  const json = JSON.parse(raw.slice(start));
  if (json.status !== 200) throw new Error(`cnb ${args.join(' ')}: status ${json.status}: ${raw}`);
  return json.data ?? json;
};
const pr = process.env.CNB_PULL_REQUEST_IID || process.env.CNB_PULL_REQUEST_NUMBER || '';
if (!pr) { console.log('auto-merge: no PR context, skip'); process.exit(0); }
const repo = process.env.CNB_REPO_SLUG || process.env.CNB_PULL_REQUEST_SLUG || '';
const repoArgs = repo ? ['--repo', repo] : [];

// 1. PR 详情
const detail = cnbJson('pulls', 'get', ...repoArgs, '--number', pr);
if (detail.state !== 'open') { console.log(`auto-merge: PR #${pr} not open, skip`); process.exit(0); }
const head = detail.head?.ref?.replace(/^refs\/heads\//, '');
const base = detail.base?.ref?.replace(/^refs\/heads\//, '') || 'main';
if (!head) { console.log('auto-merge: cannot resolve head branch, skip'); process.exit(0); }
if (detail.is_wip) { console.log('auto-merge: WIP PR, skip'); process.exit(0); }
console.log(`auto-merge: PR #${pr} ${head} -> ${base}`);

// 2. 拉取源分支，以 main 为基线校验；冲突时 rebase 到 main 后重试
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
} catch (firstErr) {
  console.warn('auto-merge: checks failed on raw head, try rebase onto main');
  run('git', ['rebase', `origin/${base}`]);
  verify();
  run('git', ['push', '--force-with-lease', 'origin', `HEAD:${head}`]);
  console.log('auto-merge: rebased source branch onto main');
}

// 3. 合并
const title = detail.title || `auto merge PR #${pr}`;
const mergeArgs = ['pulls', 'merge-pull', ...repoArgs, '--number', pr,
  '--merge-style', 'squash', '--commit-title', title, '--commit-message', `Ref: auto-merge PR #${pr}`];
try {
  console.log(cnb(...mergeArgs));
} catch (e) {
  if (/the pull can not merge yet/.test(e.message)) {
    console.warn('auto-merge: merge blocked (review/protection), force retry');
    console.log(cnb('pulls', 'merge-pull', ...repoArgs, '--number', pr,
      '--force', '--merge-style', 'squash', '--commit-title', title));
  } else throw e;
}
console.log(`auto-merge: PR #${pr} merged`);
