import fs from 'node:fs';
import path from 'node:path';
const root = process.cwd();
let errors = 0;
for (let i = 1; i <= 100; i++) {
  const f = path.join(root, 'docs/plan', `N${String(i).padStart(3, '0')}.md`);
  if (!fs.existsSync(f)) { errors++; console.error(`✗ missing ${f}`); continue; }
  const text = fs.readFileSync(f, 'utf8');
  if (!text.includes(`# N${i}`)) { errors++; console.error(`✗ bad heading in ${f}`); }
}
if (errors) { console.error(`check-plan-docs: ${errors} error(s)`); process.exit(1); }
console.log('✓ check-plan-docs: N001..N100 完整');
