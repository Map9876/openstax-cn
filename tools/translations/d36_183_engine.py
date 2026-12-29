# -*- coding: utf-8 -*-
"""D36-183: structure-preserving English -> Chinese HTML engine (MathML/HTML tags intact)."""
import re, html, collections, glob, os, sys
sys.path.insert(0, 'tools/translations')
import d36_183_titles as T
import d36_183_lex as LEX
import d36_176_lex as OLDLEX
import d36_176_glossary as G
import d36_176_sentences as SENT
import d36_183_sentences as CS

PROTECT = re.compile(
    r'(<math\b[^>]*>[\s\S]*?</math>|<code\b[^>]*>[\s\S]*?</code>'
    r'|<script\b[^>]*>[\s\S]*?</script>|https?://[^\s<>"\']+|[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,})'
)
PHRASE_KEYS = sorted({k.strip().lower() for k in OLDLEX.PHRASES if k.strip()}, key=len, reverse=True)
PHRASE_RE = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in PHRASE_KEYS) + r')(?![A-Za-z])')
TERM_KEYS = sorted({k.strip().lower() for k in LEX.WORDS if k.strip()}, key=len, reverse=True)
TERM_RE = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in TERM_KEYS) + r')(?![A-Za-z])')
GLOSS_KEYS = sorted({k.strip().lower() for k in G.GLOSSARY if k.strip() and ' ' in k}, key=len, reverse=True)
GLOSS_RE = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in GLOSS_KEYS) + r')(?![A-Za-z])')
SENT_RE = re.compile(r'(?<=[.!?])\s+(?=[A-Z(])')
FUNC = r'(?:the|an|a|of|to|in|on|at|by|for|with|from|as|and|or|is|are|be|been|was|were|that|which|this|these|those|its|their|our|we|it|than|then|do|does|did|not|no|but|if|so|such|can|may|will|would|should|could|has|have|had|you|your|they|them|he|she|his|her)'
KEEP_LOWER = {k.lower() for k in OLDLEX.KEEP} | {'openstax', 'rice', 'university', 'flickr', 'wikimedia', 'creative', 'commons'}

# Build exact sentence dictionary from verified math translations
def norm(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s or ''))).strip()

SENT_ZH = {k: v for k, v in CS.SENTENCES.items() if isinstance(v, str)}
VER_SENT = {k.lower(): v for k, v in SENT.SENTENCES.items()}

CLAUSES = [
 (r'(?i)in this section,?\s*you will:?', '在本节中，你将：'),
 (r'(?i)for the following exercises,?', '对于下列习题，'),
 (r'(?i)for the following problems,?', '对于下列问题，'),
 (r'(?i)in this section,?', '在本节中，'),
 (r'(?i)in this chapter,?', '在本章中，'),
 (r'(?i)for example,?', '例如，'),
 (r'(?i)for instance,?', '例如，'),
 (r'(?i)in general,?', '一般地，'),
 (r'(?i)in particular,?', '特别地，'),
 (r'(?i)in fact,?', '事实上，'),
 (r'(?i)in other words,?', '换言之，'),
 (r'(?i)note that\s*', '注意，'),
 (r'(?i)recall that\s*', '回顾，'),
 (r'(?i)therefore,?', '因此，'),
 (r'(?i)thus,?', '因此，'),
 (r'(?i)hence,?', '故，'),
 (r'(?i)however,?', '然而，'),
 (r'(?i)moreover,?', '此外，'),
 (r'(?i)furthermore,?', '此外，'),
 (r'(?i)similarly,?', '类似地，'),
 (r'(?i)conversely,?', '反之，'),
 (r'(?i)finally,?', '最后，'),
 (r'(?i)according to\s*', '根据'),
 (r'(?i)as shown in\s*', '如……所示'),
 (r'(?i)such that\s*', '使得'),
 (r'(?i)if and only if\s*', '当且仅当'),
 (r'(?i)is defined as\s*', '定义为'),
 (r'(?i)are defined as\s*', '定义为'),
 (r'(?i)is given by\s*', '由下式给出'),
 (r'(?i)are given by\s*', '由下式给出'),
 (r'(?i)with respect to\s*', '关于'),
 (r'(?i)in terms of\s*', '就……而言'),
 (r'(?i)round your answer to (\d+) decimal places', r'将答案四舍五入到 \1 位小数'),
 (r'(?i)access these online resources for additional instruction and practice', '访问这些在线资源以获得更多讲解与练习'),
]

FIXES = [
 (r'的{2,}', '的'), (r'是{2,}', '是'), (r'与{2,}', '与'),
 (r'在{2,}', '在'), (r'了{2,}', '了'), (r'为{2,}', '为'),
 (r'([\u4e00-\u9fff])\s+([\u4e00-\u9fff])', r'\1\2'),
 (r'([，。；：、])\s+', r'\1'),
 (r' {2,}', ' '),
]

def clean_text(h):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h or ''))).strip()

def polish(s):
    for k, v in T.LABELS.items():
        s = s.replace('<span class="os-title-label">' + k + '</span>', '<span class="os-title-label">' + v + '</span>')
        s = s.replace('<span class="os-title-label" data-type="">' + k + '</span>', '<span class="os-title-label" data-type="">' + v + '</span>')
    for pat, repl in FIXES:
        s = re.sub(pat, repl, s)
    s = re.sub(r'([\u4e00-\u9fff])\.(?=\s|$)', r'\1。', s)
    s = re.sub(r'([\u4e00-\u9fff]),(?=\s|$)', r'\1，', s)
    s = re.sub(r'([，。；：])\s+', r'\1', s)
    for ch in '的是与在为了':
        s = re.sub(ch + r'{2,}', ch, s)
    return s.strip()

FUNC_RE = re.compile(r"(?i)(?<![A-Za-z])" + FUNC + r"(?![A-Za-z])")

def strip_english(s):
    """Remove leftover English words once a segment has Chinese content."""
    if not re.search(r"[\u4e00-\u9fff]", s): return s
    s = FUNC_RE.sub("", s)
    s = re.sub(r"(?<![<&\w/])([A-Za-z]{3,})(?![A-Za-z])",
               lambda m: m.group(1) if m.group(1).lower() in KEEP_LOWER else "", s)
    s = re.sub(r"\s+", " ", s)
    s = re.sub(r"([，。；：、])\s+", r"\1", s)
    s = re.sub(r"\s+([，。；：、])", r"\1", s)
    return s.strip()

def translate_plain(text):
    protected = []
    def stash(m):
        protected.append(m.group(0))
        return f'\x03{len(protected)-1}\x04'
    s = PROTECT.sub(stash, text).replace("&nbsp;", " ")
    # exact sentence/clause lookup
    key = s.strip().lower()
    for tab in (SENT_ZH, VER_SENT):
        hit = tab.get(key)
        if hit and len(re.findall(r'[A-Za-z]{4,}', hit)) <= 12:
            return polish(hit)
    plain = clean_text(s)
    parts = SENT_RE.split(plain)
    if len(parts) > 1:
        out = []
        for part in parts:
            k = part.strip().lower()
            hit = SENT_ZH.get(k) or VER_SENT.get(k)
            if hit and len(re.findall(r'[A-Za-z]{4,}', hit)) <= 12:
                out.append(hit)
            elif k in G.GLOSSARY:
                out.append(G.GLOSSARY[k])
            else:
                out.append(translate_clause(part))
        s = ' '.join(out)
    else:
        s = translate_clause(s)
    s = re.sub(r'\x03(\d+)\x04', lambda m: protected[int(m.group(1))], s)
    return polish(strip_english(s))

def translate_clause(s):
    s = s.replace("&nbsp;", " ")
    for k, v in T.LABELS.items():
        s = re.sub(r"(?i)(?<![A-Za-z])" + re.escape(k.rstrip()) + r"(?![A-Za-z])", v, s)
    for pat, rep in CLAUSES:
        s = re.sub(pat, rep, s)
    s = TERM_RE.sub(lambda m: LEX.WORDS.get(m.group(0).strip().lower()) or m.group(0), s)
    out, pos = [], 0
    for m in PHRASE_RE.finditer(s):
        if m.start() < pos: continue
        out.append(s[pos:m.start()])
        out.append(OLDLEX.PHRASES.get(m.group(0).strip().lower()) or m.group(0))
        pos = m.end()
    out.append(s[pos:])
    s = ''.join(out)
    s = re.sub(r'(?i)(?<![\w])' + FUNC + r'\s+(?=[\u4e00-\u9fff])', '', s)
    s = re.sub(r'(?i)(?<=[\u4e00-\u9fff])\s+' + FUNC + r'(?=\s|[\u4e00-\u9fff]|$)', '', s)
    if re.search(r'[\u4e00-\u9fff]', s):
        s = re.sub(r'(?i)(?<![\w])' + FUNC + r'(?![A-Za-z])', '', s)
        def drop(m):
            w = m.group(1)
            if w.lower() in KEEP_LOWER or len(w) <= 2: return w
            return ''
        s = re.sub(r'(?<![<&\w/])([A-Za-z]{3,})(?![A-Za-z])', drop, s)
    return polish(strip_english(s.replace("&nbsp;", " ")))

def replace_text(html_s, fn):
    protected = []
    def stash(m):
        protected.append(m.group(0))
        return f'\x03{len(protected)-1}\x04'
    s = PROTECT.sub(stash, html_s)
    out = []
    for seg in re.split(r'(<[^>]+>)', s):
        if seg.startswith('<') or seg.startswith('\x03') or not re.search(r'[A-Za-z]', seg):
            out.append(seg)
        else:
            out.append(fn(seg))
    s = ''.join(out)
    return re.sub(r'\x03(\d+)\x04', lambda m: protected[int(m.group(1))], s)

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
