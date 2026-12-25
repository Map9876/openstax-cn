// CNB -> GitHub 实时镜像：按 .cnb.yml 的 imports 注入密钥仓库令牌推送 main 与 gh-pages。
// 本脚本不保存、不打印任何凭证；无 GH_TOKEN 时静默跳过（避免误伤普通 push 校验）。
import { execFileSync } from 'node:child_process';

const token = process.env.GH_TOKEN || process.env.GITHUB_TOKEN;
const target = process.env.GH_TARGET || 'https://github.com/Map9876/openstax-cn.git';
if (!token) {
  console.log('github-sync: GH_TOKEN missing, skip');
  process.exit(0);
}
const run = (args) => execFileSync('git', args, {
  encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'], env: process.env
});
const tryRun = (args) => {
  try { return run(args); } catch (e) {
    const msg = String(e.stderr || e.message).replace(/https:\/\/x-access-token:[^@]*@/g, 'https://***@');
    throw new Error(`git ${args.join(' ')}: ${msg}`);
  }
};
const url = target.replace(/^https:\/\//, `https://x-access-token:${token}@`);
const sha = run(['rev-parse', 'HEAD']).trim();

tryRun(['remote', 'set-url', 'github-sync', url]);
tryRun(['fetch', 'github-sync', '+refs/heads/gh-pages:refs/remotes/github-sync/gh-pages']);
tryRun(['push', '--force-with-lease', 'github-sync', 'HEAD:refs/heads/main']);
tryRun(['push', '--force', 'github-sync', 'HEAD:refs/heads/gh-pages']);
console.log(`github-sync: pushed ${sha} to main and gh-pages`);
