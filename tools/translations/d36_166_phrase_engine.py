# -*- coding: utf-8 -*-
"""D36-166 phrase-based Chinese translator: preserves HTML tags/attributes/math/URLs."""
import re, html, sys
sys.path.insert(0, 'tools/translations')
import d36_166_phrase as P

PROTECT = re.compile(r'(<math\b[^>]*>[\s\S]*?</math>|<code\b[^>]*>[\s\S]*?</code>|<script\b[^>]*>[\s\S]*?</script>|https?://[^\s<>"\']+|[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,})')
KEYS = sorted({k.strip() for k in P.P if k.strip() and re.search(r'[A-Za-z]', k)}, key=len, reverse=True)
PAT = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in KEYS) + r')(?![A-Za-z])')

def clean_text(h):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h))).strip()

def translate_plain(text):
    protected = []
    def stash(m):
        protected.append(m.group(0))
        return f'\x01{len(protected)-1}\x02'
    s = PROTECT.sub(stash, text)
    # Replace prioritized English phrases with Chinese
    s = PAT.sub(lambda m: P.P.get(m.group(1)) or next((v for k, v in P.P.items() if k.lower() == m.group(1).lower()), m.group(1)), s)
    # Strip common leftover English connectors whose Chinese neighbors are already present
    s = re.sub(r'(?i)(?<![A-Za-z])(?:the|a|an|of|to|in|on|at|by|for|with|from|and|or|is|are|be|that|which|this|these|those|as)(?![A-Za-z])\s*', '', s)
    s = re.sub(r'([\u4e00-\u9fff])\s+([\u4e00-\u9fff])', r'\1\2', s)
    s = re.sub(r' {2,}', ' ', s)
    s = re.sub(r'([，。；：、])\s+', r'\1', s)
    s = s.replace('""', '”')
    for ch in '的是与在为了': s = re.sub(ch + r'{2,}', ch, s)
    s = re.sub(r'\x01(\d+)\x02', lambda m: protected[int(m.group(1))] if int(m.group(1)) < len(protected) else '', s)
    return s.strip()

def translate_html(en):
    protected = []
    def stash(m):
        protected.append(m.group(0))
        return f'\x01{len(protected)-1}\x02'
    s0 = PROTECT.sub(stash, en)
    out = []
    for seg in re.split(r'(<[^>]+>)', s0):
        if seg.startswith('<') or seg.startswith('\x01') or not re.search(r'[A-Za-z]{2,}', seg):
            out.append(seg)
        else:
            out.append(translate_plain(seg))
    s = ''.join(out)
    s = re.sub(r'\x01(\d+)\x02', lambda m: protected[int(m.group(1))] if int(m.group(1)) < len(protected) else '', s)
    return s

def localize_attrs(zh):
    def tr_val(val):
        if not val or not re.search(r'[A-Za-z]{3,}', val): return val
        if val.startswith('Click to enlarge image of '):
            return '点击放大：' + translate_plain(val[len('Click to enlarge image of '):])
        if val.startswith('View '): return '查看' + translate_plain(val[5:])
        if val.startswith('Go to http'): return '转至' + val[6:]
        if val.startswith('转至') or val.startswith('查看'): return val
        return translate_plain(val)
    for attr in ('data-alt', 'alt', 'aria-label'):
        zh = re.sub(r'(\b' + attr + r'=")([^"]*)"',
                    lambda m: m.group(1) + html.escape(tr_val(html.unescape(m.group(2))), quote=True) + '"', zh)
    return zh

def localize_caption(zh, dst_ch=''):
    def repl(m):
        cap = html.unescape(m.group(2))
        out = translate_plain(cap)
        if dst_ch:
            out = re.sub(r'\b图\s*(\d+)\.(\d+)', lambda x: '图 ' + dst_ch + '.' + x.group(2), out)
        return m.group(1) + out + m.group(3)
    return re.sub(r'(<figcaption\b[^>]*>[\s\S]*?<span class="os-caption">)([\s\S]*?)(</span>)', repl, zh)
