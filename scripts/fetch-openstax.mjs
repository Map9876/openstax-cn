// 抓取 OpenStax 页面并生成段落级数据；供 NPC 接班批量翻译使用
// 用法: node scripts/fetch-openstax.mjs <book> <slug>
import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';

const [book, slug] = process.argv.slice(2);
if (!book || !slug) { console.error('usage: fetch-openstax.mjs <book> <slug>'); process.exit(1); }
const url = `https://openstax.org/books/${book}/pages/${slug}`;
const tmp = `/tmp/openstax-${book}-${slug}.html`;
let ok = false;
for (let attempt = 0; attempt < 4 && !ok; attempt++) {
  execFileSync('curl', ['-sL', '--max-time', '40', url, '-o', tmp], { stdio: 'inherit' });
  ok = fs.readFileSync(tmp, 'utf8').includes('<main class="page-content"');
  if (!ok) execFileSync('sleep', ['1']);
}
if (!ok) { console.error('failed to fetch ' + url); process.exit(1); }
const html = fs.readFileSync(tmp, 'utf8');
// 抽取 PRELOADED_STATE 的 abstract
const m = html.match(/window\.__PRELOADED_STATE__\s*=\s*/);
if (m) {
  const start = m.index + m[0].length;
  let depth = 0, inStr = false, esc = false, end = start;
  for (let i = start; i < html.length; i++) {
    const c = html[i];
    if (inStr) { if (esc) esc = false; else if (c === '\\') esc = true; else if (c === '"') inStr = false; }
    else { if (c === '"') inStr = true; else if (c === '{') depth++; else if (c === '}') { depth--; if (!depth) { end = i + 1; break; } } }
  }
  const state = JSON.parse(html.slice(start, end));
  const ab = state?.content?.page?.abstract || '';
  const parts = [...ab.matchAll(/<(p|ul)\b[^>]*>([\s\S]*?)<\/\1>/g)];
  const clean = (h) => h.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
  const blocks = parts.map(([, tag, inner], i) => {
    const lis = [...inner.matchAll(/<li[^>]*>([\s\S]*?)<\/li>/g)].map((x) => x[1].trim());
    const en = tag === 'ul' ? '<ul>' + lis.map((x) => `<li>${x}</li>`).join('') + '</ul>' : `<p>${clean(inner)}</p>`;
    return { id: `abstract-${i + 1}`, tag, en, zh: '', text_en: clean(inner), text_zh: '' };
  });
  if (blocks.length) {
    const dir = path.join('data/abstracts', book);
    fs.mkdirSync(dir, { recursive: true });
    fs.writeFileSync(path.join(dir, `${slug}.json`), JSON.stringify(blocks, null, 2));
  }
}
const isComposite = /data-type="composite-page"/.test(html);
execFileSync('node', [isComposite ? 'scripts/parse-composite.mjs' : 'scripts/build-page-data.mjs', book, slug, tmp], { stdio: 'inherit' });
