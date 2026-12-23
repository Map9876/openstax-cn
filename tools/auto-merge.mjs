// 全自动 PR 合并门禁：静态校验 + 冲突自动 rebase 重试 + 合并
import { execFileSync } from 'node:child_process';

const run = (cmd, args = [], opts = {}) => {
  try {
    return execFileSync(cmd, args, { encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'], ...opts });
  } catch (e) {
    throw new Error(`${cmd} ${args.join(' ')} failed:\n${e.stdout || ''}${e.stderr || ''}`);
  }
};
const cnb = (...args) => run('cnb', args);
const pr = process.env.CNB_PULL_REQUEST_IID || process.env.CNB_PULL_REQUEST_NUMBER || '';
if (!pr) { console.log('auto-merge: no PR context, skip'); process.exit(0); }
const repo = process.env.CNB_REPO_SLUG;

// 1. PR 详情（cnb 快捷命令需 --repo）
const detail = cnb('pulls', 'get', '--repo', repo, '--number', pr);
if (!/\bstate:\s*open\b/.test(detail)) { console.log(`auto-merge: PR #${pr} not open, skip`); process.exit(0); }
const head = detail.match(/head:\s*\n\s*ref:\s*refs\/heads\/([^\s]+)/)?.[1] || process.env.CNB_PULL_REQUEST_BRANCH;
const base = detail.match(/base:\s*\n\s*ref:\s*refs\/heads\/([^\s]+)/)?.[1] || 'main';
if (!head) { console.log('auto-merge: cannot resolve head branch, skip'); process.exit(0); }
if (/is_wip:\s*true/.test(detail)) { console.log('auto-merge: WIP PR, skip'); process.exit(0); }
console.log(`auto-merge: PR #${pr} ${head} -> ${base}`);

// 2. 拉取源分支，以 main 为基线校验；冲突时自动 rebase 到 main 后重试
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
  verify();
  run('git', ['push', '--force-with-lease', 'origin', `HEAD:${head}`]);
  console.log('auto-merge: rebased source branch onto main');
}

// 3. 合并（squash；冲突时 force 兜底）
const title = detail.match(/title:\s*"(.+)"/)?.[1] || `auto merge PR #${pr}`;
const mergeArgs = (force) => ['pulls', 'merge-pull', '--repo', repo, '--number', pr,
  '--merge-style', 'squash', '--commit-title', title, '--commit-message', `Ref: auto-merge PR #${pr}`,
  ...(force ? ['--force'] : [])];
try {
  console.log(cnb(...mergeArgs(false)));
} catch (e) {
  if (/the pull can not merge yet/.test(e.message)) {
    console.warn('auto-merge: merge blocked, force retry');
    console.log(cnb(...mergeArgs(true)));
  } else throw e;
}
console.log(`auto-merge: PR #${pr} merged`);
