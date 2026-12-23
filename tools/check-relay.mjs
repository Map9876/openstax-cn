// 验收：NPC 接力配置、2 CPU、定时巡检与 N 文档齐备
import fs from 'node:fs';
const yml = fs.readFileSync('.cnb.yml', 'utf8');
const settings = fs.readFileSync('.cnb/settings.yml', 'utf8');
const checks = [
  ['vscode 2 CPU', /vscode:[\s\S]*?runner:\s*\n\s*cpus:\s*2/.test(yml)],
  ['push 2 CPU', /push:[\s\S]*?runner:\s*\n\s*cpus:\s*2/.test(yml)],
  ['issue lock', /issue\.comment@npc:[\s\S]*?lock:/.test(yml)],
  ['pr lock', /pull_request\.comment@npc:[\s\S]*?lock:/.test(yml)],
  ['crontab', /crontab:\s*\*\/15/.test(yml)],
  ['PM role', /name:\s*PM/.test(settings)],
  ['Translator role', /name:\s*Translator/.test(settings)],
  ['Dev role', /name:\s*Dev/.test(settings)],
  ['Tester role', /name:\s*Tester/.test(settings)],
];
let bad = 0;
for (const [name, ok] of checks) { console.log((ok ? '✓ ' : '✗ ') + name); if (!ok) bad++; }
if (bad) process.exit(1);
