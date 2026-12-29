# -*- coding: utf-8 -*-
"""D36-167: structure-preserving English -> Chinese HTML translation engine."""
import re, html, sys
sys.path.insert(0, 'tools/translations')
import d36_168_lex as LEX
import d36_168_titles as T

PROTECT = re.compile(
    r'(<math\b[^>]*>[\s\S]*?</math>|<code\b[^>]*>[\s\S]*?</code>|<script\b[^>]*>[\s\S]*?</script>'
    r'|https?://[^\s<>"\']+|[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,})'
)
TOKEN = re.compile(r'(<[^>]+>|&[A-Za-z0-9#]+;|\x01\d+\x02|[A-Za-z]+(?:[’\'-][A-Za-z]+)*[.,;:!?]?|\s+|[^<&\sA-Za-z\x01]+)')

def _keys(table):
    return sorted({k.strip().lower() for k in table if k.strip() and re.search(r'[A-Za-z]', k)}, key=len, reverse=True)

PHRASE_KEYS = _keys(LEX.PHRASES)
TERM_KEYS = _keys(LEX.TERM)
PHRASE_MAP = {k.strip().lower(): v for k, v in LEX.PHRASES.items() if k.strip() and re.search(r'[A-Za-z]', k)}
TERM_MAP = {k.strip().lower(): v for k, v in LEX.TERM.items() if k.strip() and re.search(r'[A-Za-z]', k)}
WORD_MAP = {k: v for k, v in TERM_MAP.items() if v and re.fullmatch(r"[A-Za-z][A-Za-z’'-]*", k)}
PHRASE_RE = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in PHRASE_KEYS) + r')(?![A-Za-z])')
TERM_RE = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in TERM_KEYS) + r')(?![A-Za-z])')
WORD_RE = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in WORD_MAP) + r')(?![A-Za-z])')

KEEP_LOWER = {k.lower() for k in LEX.KEEP}
FUNC = (r'(?:a|an|the|of|to|in|on|at|by|for|with|from|as|over|under|above|below|between|along|across|through|into|'
        r'and|or|is|are|be|been|was|were|that|which|this|these|those|its|their|our|we|it|than|then|do|does|did|not|'
        r'no|but|if|so|such|can|may|will|would|should|could|has|have|had|also|when|where|while|very|more|most|other|'
        r'each|all|any|some|only|both|during|before|after|about|using|used|use|one|two|three|four|five|first|next)')

CLAUSES = [
    (r'(?i)by the end of this section,?\s*you will be able to:?', '学完本节后，你将能够：'),
    (r'(?i)in addition,?\s*', '此外，'),
    (r'(?i)for example,?\s*', '例如，'),
    (r'(?i)for instance,?\s*', '例如，'),
    (r'(?i)in general,?\s*', '一般地，'),
    (r'(?i)in this section,?\s*', '在本节中，'),
    (r'(?i)in this chapter,?\s*', '在本章中，'),
    (r'(?i)however,?\s*', '然而，'),
    (r'(?i)therefore,?\s*', '因此，'),
    (r'(?i)thus,?\s*', '因此，'),
    (r'(?i)additionally,?\s*', '此外，'),
    (r'(?i)moreover,?\s*', '此外，'),
    (r'(?i)furthermore,?\s*', '此外，'),
    (r'(?i)similarly,?\s*', '类似地，'),
    (r'(?i)finally,?\s*', '最后，'),
    (r'(?i)note that\s*', '注意，'),
    (r'(?i)recall that\s*', '回顾，'),
    (r'(?i)according to\s*', '根据'),
    (r'(?i)based on\s*', '基于'),
    (r'(?i)in order to\s*', '为了'),
    (r'(?i)prior to\s*', '在……之前'),
    (r'(?i)as a result of\s*', '由于'),
    (r'(?i)due to\s*', '由于'),
    (r'(?i)with regard to\s*', '关于'),
    (r'(?i)in terms of\s*', '就……而言'),
    (r'(?i)is defined as\s*', '定义为'),
    (r'(?i)are defined as\s*', '定义为'),
    (r'(?i)is used to\s*', '用于'),
    (r'(?i)are used to\s*', '用于'),
    (r'(?i)should be\s*', '应当'),
    (r'(?i)must be\s*', '必须'),
    (r'(?i)such as\s*', '例如'),
    (r'(?i)to prevent\s*', '以预防'),
    (r'(?i)to promote\s*', '以促进'),
    (r'(?i)to maintain\s*', '以维持'),
    (r'(?i)to ensure\s*', '以确保'),
    (r'(?i)is important to\s*', '重要的是'),
    (r'(?i)it is important that\s*', '重要的是'),
    (r'(?i)if the\s*', '如果'),
    (r'(?i)when the\s*', '当'),
]

FIXES = [
    (r'的{2,}', '的'), (r'是{2,}', '是'), (r'与{2,}', '与'),
    (r'在{2,}', '在'), (r'了{2,}', '了'), (r'为{2,}', '为'),
    (r'([\u4e00-\u9fff])\s+([\u4e00-\u9fff])', r'\1\2'),
    (r'([，。；：、])\s+', r'\1'),
    (r' {2,}', ' '),
    (r'([\u4e00-\u9fff])\.(?=\s|$)', r'\1。'),
    (r'([\u4e00-\u9fff]),(?=\s|$)', r'\1，'),
]

def clean_text(h):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h))).strip()

def norm(s):
    return clean_text(s)

def polish(s):
    for pat, repl in CLAUSES:
        s = re.sub(pat, repl, s)
    s = re.sub(r'(?<![\w])' + FUNC + r'\s+(?=[\u4e00-\u9fff])', '', s, flags=re.I)
    s = re.sub(r'(?<=[\u4e00-\u9fff])\s+' + FUNC + r'(?=\s|[\u4e00-\u9fff]|$)', '', s, flags=re.I)
    for k, v in T.LABELS.items():
        s = s.replace('<span class="os-title-label">' + k + '</span>',
                      '<span class="os-title-label">' + v + '</span>')
        s = s.replace('<span class="os-title-label" data-type="">' + k + '</span>',
                      '<span class="os-title-label" data-type="">' + v + '</span>')
    for pat, repl in FIXES:
        s = re.sub(pat, repl, s)
    for ch in '的是与在为了':
        s = re.sub(ch + r'{2,}', ch, s)
    return s.strip()

def _subst(text, regex, table):
    def _val(v):
        if isinstance(v, tuple):
            return v[0]
        return v
    return regex.sub(lambda m: _val(table.get(m.group(1).strip().lower())) or m.group(1), text)

def translate_plain(text):
    protected = []
    def stash(m):
        protected.append(m.group(0))
        return f'\x01{len(protected)-1}\x02'
    s = re.sub(r'="([^"]*)"', lambda m: '="' + m.group(1) + '"', text)
    s = PROTECT.sub(stash, s)
    s = _subst(s, PHRASE_RE, PHRASE_MAP)
    s = _subst(s, TERM_RE, TERM_MAP)
    s = _subst(s, WORD_RE, WORD_MAP)
    out = []
    for tok in TOKEN.findall(s):
        if tok.startswith('<') or tok.startswith('&') or tok.startswith('\x01') or not re.search(r'[A-Za-z]', tok):
            out.append(tok)
            continue
        m = re.match(r'^([A-Za-z]+(?:[’\'-][A-Za-z]+)*)([.,;:!?]?)$', tok)
        if not m:
            out.append(tok)
            continue
        w, punct = m.group(1), m.group(2)
        ws = w.strip("'’")
        wl = w.lower(); wsl = ws.lower()
        if wl in KEEP_LOWER or wsl in KEEP_LOWER:
            tr = ws
        elif wsl in TERM_MAP and TERM_MAP[wsl]:
            tr = TERM_MAP[wsl] if isinstance(TERM_MAP[wsl], str) else TERM_MAP[wsl][0]
        elif wl in TERM_MAP and TERM_MAP[wl]:
            tr = TERM_MAP[wl] if isinstance(TERM_MAP[wl], str) else TERM_MAP[wl][0]
        elif len(w) <= 3 and w.isupper():
            tr = w
        else:
            tr = ws
        out.append(tr + punct)
    s = ''.join(out)
    s = s.replace('=""', '="\x00"').replace('""', '”').replace('="\x00"', '=""')
    s = polish(s)
    s = re.sub(r'([，。；：])\s+', r'\1', s)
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
        if not val or not re.search(r'[A-Za-z]{3,}', val):
            return val
        if val.startswith('Click to enlarge image of '):
            return '点击放大：' + translate_plain(val[len('Click to enlarge image of '):])
        if val.startswith('View '):
            return '查看' + translate_plain(val[5:])
        if val.startswith('Go to https://') or val.startswith('Go to http://'):
            return '转至' + val[6:]
        if val.startswith(('转至', '查看', '点击放大')):
            return val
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

def apply_title(zh, title_zh):
    if not title_zh:
        return zh
    for cls in ('os-text', 'os-title-label', 'os-term'):
        pat = r'(<span[^>]*\b' + cls + r'\b[^>]*>).*?(</span>)'
        if re.search(pat, zh, re.S):
            return re.sub(pat, lambda m: m.group(1) + html.escape(title_zh) + m.group(2), zh, count=1, flags=re.S)
    return re.sub(r'(<h[234][^>]*>).*?(</h[234])',
                  lambda m: m.group(1) + html.escape(title_zh) + m.group(2), zh, count=1, flags=re.S)
