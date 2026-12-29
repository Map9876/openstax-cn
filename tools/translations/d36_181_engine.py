# -*- coding: utf-8 -*-
"""D36-181: 结构保留的英译中引擎（保留 MathML/HTML 标签与公式）。"""
import re, html
import d36_181_terms as T

MATH = re.compile(r'(<math\b[^>]*>[\s\S]*?</math>|<code\b[^>]*>[\s\S]*?</code>|https?://[^\s<>"\']+|[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,})')
TOKEN = re.compile(r'(<[^>]+>|&[A-Za-z0-9#]+;|\x03\d+\x04|[A-Za-z]+(?:[’\'-][A-Za-z]+)*[.,;:!?]?|\s+|[^<&\sA-Za-z\x01]+)')
PH_KEYS = sorted({k.strip().lower() for k in T.PHRASES if k.strip()}, key=len, reverse=True)
PH_RE = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in PH_KEYS) + r')(?![A-Za-z])')
W_KEYS = sorted({k.strip().lower() for k in T.WORDS if k.strip()}, key=len, reverse=True)
W_RE = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in W_KEYS) + r')(?![A-Za-z])')
FUNC = re.compile(r'(?i)(?<![A-Za-z])(the|an|a|of|to|in|on|at|by|for|with|from|as|and|or|is|are|be|been|was|were|that|which|this|these|those|its|their|our|we|it|than|then|do|does|did|not|but|if|so|such|can|may|will|would|should|could|has|have|had|you|your|they|them|he|she|his|her|there|here|also|when|where|what|why|how|who|whom)(?![A-Za-z])')
KEEP = set('''a b c d e f g h i j k l m n p q r s t u v w x y z
A B C D E F G H I J K L M N P Q R S T U V W X Y Z
f g h F G H R P C V T k m n p q r s t u v w
log ln exp sin cos tan lim max min
dx dy dt dr df dA dV dn dm
x-axis y-axis x- y- n- m- k- b- a-
OpenStax Rice University Flickr Wikimedia Creative Commons CC BY
USD HTTP URL PDF API pH'''.split())

def clean_text(h):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h or ''))).strip()

def polish(s):
    for k, v in T.LABELS.items():
        s = s.replace('<span class="os-title-label">' + k + '</span>', '<span class="os-title-label">' + v + '</span>')
        s = s.replace('<span class="os-title-label" data-type="">' + k + '</span>', '<span class="os-title-label" data-type="">' + v + '</span>')
    s = re.sub(r'([\u4e00-\u9fff])\s+([\u4e00-\u9fff])', r'\1\2', s)
    s = re.sub(r'([\u4e00-\u9fff])\.(?=\s|$)', r'\1。', s)
    s = re.sub(r'([\u4e00-\u9fff]),(?=\s|$)', r'\1，', s)
    s = re.sub(r'([，。；：、])\s+', r'\1', s)
    s = re.sub(r'\s+([，。；：、])', r'\1', s)
    s = re.sub(r' {2,}', ' ', s)
    s = re.sub(r'(?<=[：：]):', '', s)
    for ch in '的是与在为了':
        s = re.sub(ch + r'{2,}', ch, s)
    return s.strip()

def translate_plain(text):
    if not text or not re.search(r'[A-Za-z]', text):
        return text
    protected = []
    def stash(m):
        protected.append(m.group(0))
        return '\x03%d\x04' % (len(protected) - 1)
    s = MATH.sub(stash, text)
    # 短语替换（按长度优先，单次遍历）
    out, pos = [], 0
    for m in PH_RE.finditer(s):
        if m.start() < pos: continue
        out.append(s[pos:m.start()])
        k = m.group(0).strip().lower().rstrip('，,')
        out.append(T.PHRASES.get(k) or T.PHRASES.get(m.group(0).strip().lower()) or m.group(0))
        pos = m.end()
    out.append(s[pos:])
    s = ''.join(out)
    # 逐词替换
    out, pos = [], 0
    for m in W_RE.finditer(s):
        if m.start() < pos: continue
        out.append(s[pos:m.start()])
        w = m.group(0)
        tail = ''
        mm = re.match(r'^(.*?)([.,;:!?]?)$', w)
        core, tail = mm.group(1), mm.group(2)
        zh = T.WORDS.get(core.lower())
        if zh is None:
            zh = T.WORDS.get(w.lower())
            if zh is not None: tail = ''
        out.append((zh if zh is not None else w) + tail)
        pos = m.end()
    out.append(s[pos:])
    s = ''.join(out)
    # 删除中文语境中残留的英文虚词
    if re.search(r'[\u4e00-\u9fff]', s):
        s = FUNC.sub('', s)
    s = polish(s)
    s = re.sub(r'(?<=[：：]):', '', s)
    return re.sub(r'\x03(\d+)\x04', lambda m: protected[int(m.group(1))] if int(m.group(1)) < len(protected) else '', s)

def translate_html(en):
    protected = []
    def stash(m):
        protected.append(m.group(0))
        return '\x03%d\x04' % (len(protected) - 1)
    s = MATH.sub(stash, en)
    out = []
    for seg in re.split(r'(<[^>]+>)', s):
        if seg.startswith('<') or seg.startswith('\x03') or not re.search(r'[A-Za-z]', seg):
            out.append(seg)
        else:
            out.append(translate_plain(seg))
    s = ''.join(out)
    s = re.sub(r'\x03(\d+)\x04', lambda m: protected[int(m.group(1))] if int(m.group(1)) < len(protected) else '', s)
    return polish(s)

def localize_attrs(zh):
    def tr_val(val):
        if not val or not re.search(r'[A-Za-z]{3,}', val): return val
        if val.startswith(('http://', 'https://')): return val
        if val.startswith('Click to enlarge image of '):
            return '点击放大：' + translate_plain(val[len('Click to enlarge image of '):])
        if val.startswith('Go to '):
            return '转至' + translate_plain(val[6:])
        return translate_plain(val)
    for attr in ('data-alt', 'alt', 'aria-label'):
        zh = re.sub(r'(\b' + attr + r'=")([^"]*)"',
                    lambda m: m.group(1) + html.escape(tr_val(html.unescape(m.group(2))), quote=True) + '"', zh)
    return zh

def apply_title(zh, title_zh):
    if not title_zh: return zh
    for cls in ('os-text', 'os-title-label', 'os-term'):
        pat = r'(<span[^>]*\b' + cls + r'\b[^>]*>).*?(</span>)'
        if re.search(pat, zh, flags=re.S):
            return re.sub(pat, lambda m: m.group(1) + title_zh + m.group(2), zh, count=1, flags=re.S)
    return re.sub(r'(<h[234][^>]*>).*?(</h[234]>)', lambda m: m.group(1) + title_zh + m.group(2), zh, count=1, flags=re.S)
