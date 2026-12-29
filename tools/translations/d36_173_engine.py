# -*- coding: utf-8 -*-
"""D36-173: structure-preserving English -> Chinese HTML translation engine."""
import re, html, sys
sys.path.insert(0, 'tools/translations')
import d36_172_core as CORE
import d36_172_titles as T172
import d36_172_terms as G172
import d36_172_more as M172
import d36_173_titles as T
import d36_173_terms as G


PROTECT = re.compile(
    r'(<math\b[^>]*>[\s\S]*?</math>|<code\b[^>]*>[\s\S]*?</code>|<script\b[^>]*>[\s\S]*?</script>'
    r'|https?://[^\s<>"\']+|[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,})'
)
TOKEN = re.compile(r'(<[^>]+>|&[A-Za-z0-9#]+;|\x01\d+\x02|[A-Za-z]+(?:[’\'-][A-Za-z]+)*[.,;:!?]?|\s+|[^<&\sA-Za-z\x01]+)')

PHRASE = {}
TERM = {}
for src in (CORE.FUNC, CORE.WORDS, CORE.EXTRA, CORE.MORE, G172.TERMS, M172.WORDS):
    for k, v in src.items():
        if not isinstance(v, str) or not re.search(r'[\u4e00-\u9fff]', v):
            continue
        if ' ' in k: PHRASE[k.strip().lower()] = v
        else: TERM[k.strip().lower()] = v
for k, v in G.TERMS.items():
    if ' ' in k: PHRASE[k.strip().lower()] = v
    else: TERM[k.strip().lower()] = v
for k, v in G.PHRASES.items():
    PHRASE[k.strip().lower()] = v

KEEP = {k.lower() for k in CORE.KEEP}
KEEP.update({'pubmed', 'statpearls', 'ncbi', 'nih', 'cdc', 'who', 'fda', 'hipaa',
             'mmhg', 'bpm', 'meq', 'ml', 'mg', 'mcg', 'kg', 'na', 'k', 'ca', 'cl',
             'o2', 'co2', 'ph', 'adl', 'ppe', 'rn', 'lpn', 'cna', 'ehr', 'emr',
             'sbar', 'qsen', 'pqrstu', 'cage', 'cwms', 'ecg', 'ekg', 'dvt', 'jvd',
             'otc', 'copd', 'gcs', 'csf', 'ra', 'atp', 'paco2', 'pao2', 'spo2',
             'tbi', 'cva', 'tia', 'cjmm', 'cti', 'ctis', 'cbc', 'bmp', 'cmp',
             'bun', 'egfr', 'abg', 'pt', 'inr', 'aptt', 'lft', 'tsh', 'hba1c',
             'gerd', 'osa', 'sle', 'djd', 'mmse', 'snellen', 'pnd', 'tlc'})

MODIFIERS = ('neurological', 'cognitive', 'abdominal', 'spinal', 'clinical', 'physical', 'common', 'primary', 'secondary', 'acute', 'chronic')

def _keys(table):
    return sorted({k.strip().lower() for k in table if k.strip() and re.search(r'[A-Za-z]', k)}, key=len, reverse=True)

PHRASE_KEYS = _keys(PHRASE)
TERM_KEYS = _keys(TERM)
PHRASE_RE = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in PHRASE_KEYS) + r')(?![A-Za-z])')
TERM_RE = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in TERM_KEYS) + r')(?![A-Za-z])')

CLAUSES = [
    (r'(?i)by the end of this section,?\s*you will be able to:?', '学完本节后，你将能够：'),
    (r'(?i)end of this section', '学完本节后'),
    (r'(?i)by the end of this chapter,?\s*you will be able to:?', '学完本章后，你将能够：'),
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
    (r'(?i)may be categorized as\s*', '可分为'),
    (r'(?i)to prevent\s*', '以预防'),
    (r'(?i)to promote\s*', '以促进'),
    (r'(?i)to maintain\s*', '以维持'),
    (r'(?i)to ensure\s*', '以确保'),
    (r'(?i)is important to\s*', '重要的是'),
    (r'(?i)it is important that\s*', '重要的是'),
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

def polish(s):
    for k, v in T.LABELS.items():
        s = s.replace('<span class="os-title-label">' + k + '</span>',
                      '<span class="os-title-label">' + v + '</span>')
    for pat, repl in FIXES:
        s = re.sub(pat, repl, s)
    for ch in '的是与在为了':
        s = re.sub(ch + r'{2,}', ch, s)
    s = re.sub(r'(?<=[\u4e00-\u9fff]),\s+', '，', s)
    s = re.sub(r'\s+([，。；：、])', r'\1', s)
    s = re.sub(r'(?<![\u4e00-\u9fff])的(?=[\u4e00-\u9fff])', '', s)
    return s.strip()

def translate_plain(text):
    protected = []
    def stash(m):
        protected.append(m.group(0))
        return f'\x01{len(protected)-1}\x02'
    s = PROTECT.sub(stash, text)
    # Apply high-priority sentence patterns before stop-word stripping
    for pat, rep in CLAUSES:
        s = re.sub(pat, rep, s)
    STOP = r'(?i)(?<![A-Za-z])(?:the|an|a|of|to|in|on|at|by|for|with|from|as|and|or|that|which|is|are|be|been|was|were|it|its|their|his|her|she|he|they|them|this|these|those|do|does|did|not|no|can|may|will|would|should|could|has|have|had|who|whom|whose|my|our|your|you|me|we)(?![A-Za-z])'
    while True:
        t = re.sub(STOP, ' ', s)
        if t == s: break
        s = t
    s = PHRASE_RE.sub(lambda m: PHRASE.get(m.group(1).strip().lower()) or m.group(1), s)
    s = polish(s)
    s = TERM_RE.sub(lambda m: TERM.get(m.group(1).strip().lower()) or m.group(1), s)
    s = re.sub(r'(?i)(?<![A-Za-z])(?:the|an|a|of|to|in|on|at|by|for|with|from|as|and|or|that|which|is|are|be|been|was|were|it|its|their|his|her|she|he|they|them|this|these|those|do|does|did|not|no|can|may|will|would|should|could|has|have|had|who|whom|whose|my|our|your|you|me|we)(?![A-Za-z])', ' ', s)
    while True:
        t = re.sub(STOP, ' ', s)
        if t == s: break
        s = t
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
        if wl in KEEP or wsl in KEEP:
            tr = ws
        elif wsl in TERM and TERM[wsl]:
            tr = TERM[wsl]
        elif wl in TERM and TERM[wl]:
            tr = TERM[wl]
        elif len(w) <= 3 and w.isupper():
            tr = w
        elif re.search(r'[\u4e00-\u9fff]', s):
            tr = ''
        else:
            tr = ws
            if re.search(r'[\u4e00-\u9fff]', s):
                wl2 = wl.rstrip('s')
                hit = TERM.get(wl2)
                if not hit:
                    for mod in MODIFIERS:
                        if wl2.startswith(mod) and wl2[len(mod):] in TERM:
                            hit = TERM[wl2[len(mod):]]
                            break
                if hit: tr = hit if isinstance(hit, str) else hit[0]
                else: tr = ''
        out.append(tr + punct)
    s = ''.join(out)
    s = re.sub(r'\(([^()]*?)\s*&\s*([^()]*?)\s*,?\s*(\d{4}[a-z]?)\)',
               lambda m: '(' + m.group(1).strip() + ' & ' + m.group(2).strip() + ', ' + m.group(3) + ')', s)
    s = re.sub(r'\(\s*&\s*,\s*(\d{4}[a-z]?)\)', r'(作者等, \1)', s)
    s = re.sub(r'(?<=[\u4e00-\u9fff]), (?=[\u4e00-\u9fff])', '，', s)
    s = re.sub(r'(?<=[\u4e00-\u9fff]),\s+', '，', s)
    s = re.sub(r'(?<=[\u4e00-\u9fff])\s+(?=[，。；：、,.!?])', '', s)
    s = polish(s)
    s = re.sub(r'(?<=[\u4e00-\u9fff]),\s+', '，', s)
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
    s = re.sub(r'\(([^()]*?)\s*&\s*([^()]*?)\s*,?\s*(\d{4}[a-z]?)\)',
               lambda m: '(' + m.group(1).strip() + ' & ' + m.group(2).strip() + ', ' + m.group(3) + ')', s)
    s = re.sub(r'\(\s*&\s*,\s*(\d{4}[a-z]?)\)', r'(作者等, \1)', s)
    s = re.sub(r'(?<=[\u4e00-\u9fff]), (?=[\u4e00-\u9fff])', '，', s)
    s = re.sub(r'\x01(\d+)\x02', lambda m: protected[int(m.group(1))] if int(m.group(1)) < len(protected) else '', s)
    return s

def localize_attrs(zh):
    def tr_val(val):
        if not val or not re.search(r'[A-Za-z]{3,}', val):
            return val
        if val.startswith('https://') or val.startswith('http://'):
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

def localize_caption(zh):
    def repl(m):
        return m.group(1) + translate_plain(html.unescape(m.group(2))) + m.group(3)
    return re.sub(r'(<figcaption\b[^>]*>[\s\S]*?<span class="os-caption">)([\s\S]*?)(</span>)', repl, zh)
