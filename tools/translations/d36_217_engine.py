# -*- coding: utf-8 -*-
"""D36-217: structure-preserving English -> Chinese HTML engine for college-physics-ap-courses."""
import re, html, json, os, glob, collections, urllib.parse, urllib.request, time, sys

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
}
LABEL_RE = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k.rstrip()) for k in sorted(LABELS, key=len, reverse=True)) + r')(?![A-Za-z])')
FIXES = [(r'的{2,}', '的'), (r'是{2,}', '是'), (r'与{2,}', '与'), (r'在{2,}', '在'),
         (r'了{2,}', '了'), (r'为{2,}', '为'), (r'([\u4e00-\u9fff])\s+([\u4e00-\u9fff])', r'\1\2'),
         (r'([，。；：、])\s+', r'\1'), (r' {2,}', ' ')]
SENT_SPLIT = re.compile(r'(?<=[.!?])\s+(?=[A-Z0-9(\[])')

def clean(h):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h or ''))).strip()
def polish(s):
    for k, v in LABELS.items():
        s = s.replace('<span class="os-title-label">' + k + '</span>', '<span class="os-title-label">' + v + '</span>')
        s = s.replace('<span class="os-title-label" data-type="">' + k + '</span>', '<span class="os-title-label" data-type="">' + v + '</span>')
    s = re.sub(r'⟦[^⟧]*⟧', '', s)
    s = re.sub(r'\x03\d+\x04', '', s)
    for pat, rep in FIXES: s = re.sub(pat, rep, s)
    s = re.sub(r'([\u4e00-\u9fff])\.(?=\s|$)', r'\1。', s)
    s = re.sub(r'([\u4e00-\u9fff]),(?=\s|$)', r'\1，', s)
    s = re.sub(r'([，。；：])\s+', r'\1', s)
    return s.strip()

def latin4(s):
    return len(re.findall(r'[A-Za-z]{4,}', clean(s).replace('nbsp', '')))

# ---- Google translate (free gtx endpoint) with cache ----
CACHE_PATH = '/tmp/d36_217_gt_cache.json'
CACHE = json.load(open(CACHE_PATH, encoding='utf8')) if os.path.exists(CACHE_PATH) else {}
def save_cache():
    json.dump(CACHE, open(CACHE_PATH, 'w', encoding='utf8'), ensure_ascii=False)
def gt(text):
    text = text.strip()
    if not text: return ''
    if text in CACHE: return CACHE[text]
    q = urllib.parse.quote(text[:1800].encode('utf8'))
    url = 'https://translate.googleapis.com/translate_a/single?client=gtx&sl=en&tl=zh-CN&dt=t&q=' + q
    for i in range(5):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req, timeout=20) as r:
                d = json.loads(r.read().decode('utf8'))
            out = ''.join(x[0] or '' for x in d[0])
            CACHE[text] = out
            if len(CACHE) % 25 == 0: save_cache()
            return out
        except Exception as e:
            if i == 4:
                print('GT FAIL', repr(text[:80]), str(e)[:120], file=sys.stderr)
                CACHE[text] = text
                return text
            time.sleep(0.5 * (i + 1))

def gt_segment(text):
    """Translate prose segment, preserving inline HTML tags and math."""
    if not re.search(r'[A-Za-z]', text): return text
    protected = []
    def stash(m):
        protected.append(m.group(0))
        return '⟦%d⟧' % (len(protected) - 1)
    s = PROTECT.sub(stash, text)
    # Translate only prose text nodes; keep all tags and placeholders verbatim
    def tr_text(m):
        seg = m.group(0)
        if not re.search(r'[A-Za-z]{2,}', seg): return seg
        z = gt(seg.strip())
        return z.replace(' ', '')
    res = re.sub(r'(?:(?!<[^>]+>|⟦\d+⟧)[^<⟦])+', tr_text, s)
    res = re.sub(r'⟦(\d+)⟧', lambda m: protected[int(m.group(1))] if int(m.group(1)) < len(protected) else '', res)
    return polish(res)

def apply_title(zh, title_zh):
    if not title_zh: return zh
    for cls in ('os-text', 'os-title-label', 'os-term'):
        pat = r'(<span[^>]*\b' + cls + r'\b[^>]*>).*?(</span>)'
        if re.search(pat, zh, flags=re.S):
            return re.sub(pat, lambda m: m.group(1) + title_zh + m.group(2), zh, count=1, flags=re.S)
    return re.sub(r'(<h[234][^>]*>).*?(</h[234]>)', lambda m: m.group(1) + title_zh + m.group(2), zh, count=1, flags=re.S)

def localize_attrs(zh):
    def tr_val(val):
        if not val or not re.search(r'[A-Za-z]{3,}', val): return val
        if val.startswith(('http://', 'https://')): return val
        if val.startswith('Click to enlarge image of '):
            return '点击放大：' + gt(val[len('Click to enlarge image of '):])
        if val.startswith('Go to '):
            return '转至' + gt(val[6:])
        if val.startswith('View '):
            return '查看' + gt(val[5:])
        return gt(val)
    for attr in ('data-alt', 'alt', 'aria-label'):
        zh = re.sub(r'(\b' + attr + r'=")([^"]*)"',
                    lambda m: m.group(1) + html.escape(tr_val(html.unescape(m.group(2))), quote=True) + '"', zh)
    return zh

def translate_caption(zh, en=None):
    # Translate caption from source EN (preserving inline math), or reuse existing translation
    if en is not None:
        m = re.search(r'(<figcaption\b[^>]*>[\s\S]*?<span class="os-caption">)([\s\S]*?)(</span>)', en, re.S)
        if m:
            zh = re.sub(r'(<figcaption\b[^>]*>[\s\S]*?<span class="os-caption">)([\s\S]*?)(</span>)',
                        lambda x: x.group(1) + gt_segment(m.group(2)) + x.group(3), zh, count=1, flags=re.S)
        return zh
    # translate figcaption content but keep numbers/labels
    def tr(m):
        a, cap, c = m.group(1), m.group(2), m.group(3)
        return a + gt_segment(cap) + c
    zh = re.sub(r'(<figcaption\b[^>]*>[\s\S]*?<span class="os-caption">)([\s\S]*?)(</span>)', tr, zh)
    zh = re.sub(r'<span class="os-title-label">Figure <\/span>', '<span class="os-title-label">图 </span>', zh)
    zh = re.sub(r'<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>', zh)
    zh = re.sub(r'<span class="os-title-label">Table <\/span>', '<span class="os-title-label">表 </span>', zh)
    return zh

def translate_block(b, title_zh=''):
    en, bid, tag = b['en'], b['id'], b['tag']
    plain = clean(en)
    if bid.startswith('title-') or (tag == 'h2' and 'data-type="document-title"' in en):
        return apply_title(en, title_zh)
    if tag in ('h2', 'h3', 'h4'):
        if plain in LABELS: return apply_title(en, LABELS[plain])
        return apply_title(en, gt_segment(plain))
    if 'os-figure' in en or 'figcaption' in en or 'os-caption' in en:
        return translate_caption(localize_attrs(en), en)
    zh = gt_segment(en)
    zh = localize_attrs(zh)
    zh = translate_caption(zh, en)
    return polish(zh)

def apply_title(zh, title_zh):
    if not title_zh: return zh
    for cls in ('os-text', 'os-title-label', 'os-term'):
        pat = r'(<span[^>]*\b' + cls + r'\b[^>]*>).*?(</span>)'
        if re.search(pat, zh, flags=re.S):
            return re.sub(pat, lambda m: m.group(1) + title_zh + m.group(2), zh, count=1, flags=re.S)
    return re.sub(r'(<h[234][^>]*>).*?(</h[234]>)', lambda m: m.group(1) + title_zh + m.group(2), zh, count=1, flags=re.S)

def localize_attrs(zh):
    def tr_val(val):
        if not val or not re.search(r'[A-Za-z]{3,}', val): return val
        if val.startswith(('http://', 'https://')): return val
        if val.startswith('Click to enlarge image of '):
            return '点击放大：' + gt(val[len('Click to enlarge image of '):])
        if val.startswith('Go to '):
            return '转至' + gt(val[6:])
        if val.startswith('View '):
            return '查看' + gt(val[5:])
        return gt(val)
    for attr in ('data-alt', 'alt', 'aria-label'):
        zh = re.sub(r'(\b' + attr + r'=")([^"]*)"',
                    lambda m: m.group(1) + html.escape(tr_val(html.unescape(m.group(2))), quote=True) + '"', zh)
    return zh

def translate_caption(zh, en=None):
    # Translate caption from source EN (preserving inline math), or reuse existing translation
    if en is not None:
        m = re.search(r'(<figcaption\b[^>]*>[\s\S]*?<span class="os-caption">)([\s\S]*?)(</span>)', en, re.S)
        if m:
            zh = re.sub(r'(<figcaption\b[^>]*>[\s\S]*?<span class="os-caption">)([\s\S]*?)(</span>)',
                        lambda x: x.group(1) + gt_segment(m.group(2)) + x.group(3), zh, count=1, flags=re.S)
        return zh
    # translate figcaption content but keep numbers/labels
    def tr(m):
        a, cap, c = m.group(1), m.group(2), m.group(3)
        return a + gt_segment(cap) + c
    zh = re.sub(r'(<figcaption\b[^>]*>[\s\S]*?<span class="os-caption">)([\s\S]*?)(</span>)', tr, zh)
    zh = re.sub(r'<span class="os-title-label">Figure <\/span>', '<span class="os-title-label">图 </span>', zh)
    zh = re.sub(r'<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>', zh)
    zh = re.sub(r'<span class="os-title-label">Table <\/span>', '<span class="os-title-label">表 </span>', zh)
    return zh

def translate_block(b, title_zh=''):
    en, bid, tag = b['en'], b['id'], b['tag']
    plain = clean(en)
    if bid.startswith('title-') or (tag == 'h2' and 'data-type="document-title"' in en):
        return apply_title(en, title_zh)
    if tag in ('h2', 'h3', 'h4'):
        if plain in LABELS: return apply_title(en, LABELS[plain])
        return apply_title(en, gt_segment(plain))
    if 'os-figure' in en or 'figcaption' in en or 'os-caption' in en:
        return translate_caption(localize_attrs(en), en)
    # Normal prose / lists / tables / equations / exercises
    protected = []
    def stash(m):
        protected.append(m.group(0))
        return '\x03%d\x04' % (len(protected) - 1)
    s = PROTECT.sub(stash, en)
    # chunk by blocks of lines to avoid huge requests; split on top-level tags
    chunks = re.split(r'(<(?:/)?(?:p|li|h[234]|div|dt|dd|td|th|tr|ul|ol|dl|table|tbody|thead|strong|em|span|a|sub|sup|figure|figcaption)\b[^>]*>)', s)
    out = []
    buf = []
    def flush():
        if not buf: return
        chunk = ''.join(buf)
        buf.clear()
        if re.search(r'[A-Za-z]{2,}', chunk):
            out.append(gt_segment(chunk))
        else:
            out.append(chunk)
    for c in chunks:
        if c.startswith('<') or not re.search(r'[A-Za-z]', c):
            flush()
            out.append(c)
        else:
            buf.append(c)
    flush()
    zh = ''.join(out)
    zh = re.sub(r'\x03(\d+)\x04', lambda m: protected[int(m.group(1))], zh)
    zh = localize_attrs(zh)
    zh = translate_caption(zh, en)
    return polish(zh)
