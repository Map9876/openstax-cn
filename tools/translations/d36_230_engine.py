# -*- coding: utf-8 -*-
"""D36-230: structure-preserving English -> Chinese HTML engine for college-physics-ap-courses-2e."""
import re, html, json, os, time, threading, urllib.request
from concurrent.futures import ThreadPoolExecutor

PROTECT = re.compile(
    r'(<math\b[^>]*>[\s\S]*?</math>|<code\b[^>]*>[\s\S]*?</code>'
    r'|<script\b[^>]*>[\s\S]*?</script>|https?://[^\s<>"\']+|[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,})'
)
LABELS = {
    'Figure ': '图 ', 'Figure': '图 ', 'Table ': '表 ', 'Table': '表 ',
    'Example': '例', 'Solution': '解', 'Analysis': '分析', 'Try It': '试一试',
    'Learning Objectives': '学习目标', 'Key Terms': '关键术语', 'Key Equations': '关键方程',
    'Key Concepts': '关键概念', 'Chapter Review': '章节复习', 'Review Exercises': '复习题',
    'Practice Test': '练习测验', 'Exercises': '练习', 'Section Summary': '本节小结',
    'Glossary': '术语表', 'Conceptual Questions': '概念题', 'Problems & Exercises': '习题与练习',
    'Test Prep for AP® Courses': 'AP® 课程备考', 'Connection for AP® Courses': 'AP® 课程联系',
    'Take-Home Experiment': '课外实验', 'PhET Explorations': 'PhET 探索',
    'Misconception Alert': '常见误解提示', 'Applying the Science Practices': '科学实践应用',
    'Integrating Concepts': '概念整合', 'Integrated Concepts': '概念整合',
    'Glossary of Key Symbols and Notation': '关键符号与记号表',
    'Extended Topic': '拓展专题', 'Strategy and Solution': '策略与解答', 'Discussion': '讨论',
    'Checking Your Understanding': '检验你的理解', 'Unreasonable Results': '不合理的结果',
}
FIXES = [(r'的{2,}', '的'), (r'是{2,}', '是'), (r'与{2,}', '与'), (r'在{2,}', '在'),
         (r'了{2,}', '了'), (r'为{2,}', '为'), (r'和{2,}', '和'),
         (r'([\u4e00-\u9fff])\s+([\u4e00-\u9fff])', r'\1\2'),
         (r'([，。；：、])\s+', r'\1'), (r' {2,}', ' ')]
CACHE_PATH = '/tmp/d36_230_mt_cache.json'
CACHE = json.load(open(CACHE_PATH, encoding='utf8')) if os.path.exists(CACHE_PATH) else {}
CACHE_LOCK = threading.Lock()
MT_URL = 'https://fanyi.sogou.com/api/transpc/hunyuan/translate'

def save_cache():
    with CACHE_LOCK:
        json.dump(CACHE, open(CACHE_PATH, 'w', encoding='utf8'), ensure_ascii=False)

def clean(h):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h or ''))).strip()

def polish(s):
    for k, v in LABELS.items():
        s = s.replace('<span class="os-title-label">' + k + '</span>', '<span class="os-title-label">' + v + '</span>')
        s = s.replace('<span class="os-title-label" data-type="">' + k + '</span>', '<span class="os-title-label" data-type="">' + v + '</span>')
    s = re.sub(r'⟦[^⟧]*⟧', '', s)
    s = re.sub(r'\x03\d+\x04', '', s)
    for pat, rep in FIXES:
        s = re.sub(pat, rep, s)
    s = re.sub(r'([\u4e00-\u9fff])\.(?=\s|$)', r'\1。', s)
    s = re.sub(r'([\u4e00-\u9fff]),(?=\s|$)', r'\1，', s)
    s = re.sub(r'([，。；：])\s+', r'\1', s)
    return s.strip()

def latin4(s):
    return len(re.findall(r'[A-Za-z]{4,}', clean(s).replace('nbsp', '')))

def split_sentences(text):
    parts = re.split(r'(?<=[.!?])\s+(?=[A-Z0-9(\[“"])', text)
    out = []
    for p in parts:
        while len(p) > 450:
            cut = max(p.rfind(' ', 0, 450), p.rfind(', ', 0, 450))
            if cut < 120: cut = 450
            out.append(p[:cut])
            p = p[cut:].lstrip()
        if p: out.append(p)
    return out

def mt(text):
    text = text.strip()
    if not text or not re.search(r'[A-Za-z]{2,}', text): return text
    with CACHE_LOCK:
        if text in CACHE: return CACHE[text]
    for attempt in range(4):
        try:
            body = json.dumps({'text': text[:900], 'from_lang': 'en', 'to_lang': 'zh-CHS'}).encode('utf8')
            req = urllib.request.Request(MT_URL, data=body, headers={
                'Content-Type': 'application/json', 'User-Agent': 'Mozilla/5.0',
                'Referer': 'https://fanyi.sogou.com/'})
            with urllib.request.urlopen(req, timeout=35) as r:
                d = json.loads(r.read().decode('utf8'))
            out = (d.get('data') or {}).get('content', '')
            if out and re.search(r'[\u4e00-\u9fff]', out):
                with CACHE_LOCK: CACHE[text] = out
                return out
        except Exception:
            pass
        time.sleep(0.3 * (attempt + 1))
    with CACHE_LOCK: CACHE[text] = text
    return text

def mt_batch(texts):
    todo = []
    with CACHE_LOCK:
        for t in texts:
            if t in CACHE: continue
            for s in split_sentences(t):
                if s not in CACHE and s not in todo: todo.append(s)
    if todo:
        with ThreadPoolExecutor(max_workers=12) as ex:
            list(ex.map(mt, todo))
    def rebuild(t):
        with CACHE_LOCK:
            if t in CACHE: return CACHE[t]
            return ''.join(CACHE.get(s, s) for s in split_sentences(t))
    return [rebuild(t) for t in texts]

def stash_protect(s):
    protected = []
    def stash(m):
        protected.append(m.group(0))
        return '\x03%d\x04' % (len(protected) - 1)
    return PROTECT.sub(stash, s), protected

def restore_protect(s, protected):
    return re.sub(r'\x03(\d+)\x04', lambda m: protected[int(m.group(1))] if int(m.group(1)) < len(protected) else '', s)

def collect_segments(block):
    en = block['en']
    s, protected = stash_protect(en)
    s = re.sub(r'\s(?:data-alt|alt|aria-label|title|href|data-page-slug|content)="[^"]*"', '⬚', s)
    segs = []
    for x in re.split(r'(<[^>]+>)', s):
        if x.startswith('<') or x.startswith('⬚') or not re.search(r'[A-Za-z]{2,}', x):
            continue
        segs.append(re.sub(r'\s+', ' ', x).strip())
    return segs

def translate_chunk(text):
    out = []
    prose = []
    for x in re.split(r'(<[^>]+>)', text):
        if x.startswith('<') or not re.search(r'[A-Za-z]{2,}', x):
            out.append(x)
        else:
            prose.append(x)
            out.append(None)
    trs = mt_batch(prose)
    it = iter(trs)
    return ''.join(next(it) if v is None else v for v in out)

def localize_attrs(zh, attr_translations):
    def repl(m):
        key, val = m.group(1), m.group(2)
        return key + attr_translations.get(val, val) + '"'
    return re.sub(r'(\b(?:data-alt|alt|aria-label)=")([^"]*)"', repl, zh)

def apply_title(zh, title_zh):
    if not title_zh: return zh
    for cls in ('os-text', 'os-title-label', 'os-term'):
        pat = r'(<span[^>]*\b' + cls + r'\b[^>]*>).*?(</span>)'
        if re.search(pat, zh, flags=re.S):
            return re.sub(pat, lambda m: m.group(1) + title_zh + m.group(2), zh, count=1, flags=re.S)
    return re.sub(r'(<h[234][^>]*>).*?(</h[234]>)', lambda m: m.group(1) + title_zh + m.group(2), zh, count=1, flags=re.S)

def translate_caption(zh, en):
    m = re.search(r'(<figcaption\b[^>]*>[\s\S]*?<span class="os-caption">)([\s\S]*?)(</span>)', en, re.S)
    if m:
        cap = translate_chunk(re.sub(r'\s+', ' ', m.group(2)).strip())
        zh = re.sub(r'(<figcaption\b[^>]*>[\s\S]*?<span class="os-caption">)([\s\S]*?)(</span>)',
                    lambda x: x.group(1) + cap + x.group(3), zh, count=1, flags=re.S)
    zh = zh.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
    zh = zh.replace('<span class="os-title-label">Figure</span>', '<span class="os-title-label">图</span>')
    zh = zh.replace('<span class="os-title-label">Table </span>', '<span class="os-title-label">表 </span>')
    zh = zh.replace('aria-label="View Table ', 'aria-label="查看表 ')
    return zh

def translate_block(b, title_zh='', special=''):
    en, bid, tag = b['en'], b['id'], b['tag']
    plain = clean(en)
    if bid.startswith('title-') or (tag == 'h2' and 'data-type="document-title"' in en):
        return apply_title(en, title_zh)
    if tag in ('h2', 'h3', 'h4'):
        if plain in LABELS: return apply_title(en, LABELS[plain])
        if special: return apply_title(en, special)
        return apply_title(en, translate_chunk(plain))
    s, protected = stash_protect(en)
    pieces = re.split(r'(<(?:/)?(?:p|li|h[234]|div|dt|dd|td|th|tr|ul|ol|dl|table|tbody|thead|strong|em|span|a|sub|sup|figure|figcaption)\b[^>]*>)', s)
    out = []
    buf = []
    def flush():
        if not buf: return
        chunk = ''.join(buf)
        buf.clear()
        if re.search(r'[A-Za-z]{2,}', chunk):
            out.append(translate_chunk(chunk))
        else:
            out.append(chunk)
    for c in pieces:
        if c.startswith('<') or not re.search(r'[A-Za-z]', c):
            flush()
            out.append(c)
        else:
            buf.append(c)
    flush()
    zh = ''.join(out)
    zh = restore_protect(zh, protected)
    return polish(zh)
