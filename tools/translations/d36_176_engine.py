# -*- coding: utf-8 -*-
"""D36-176: structure-preserving English -> Chinese HTML engine for college-algebra."""
import re, html, sys
sys.path.insert(0, 'tools/translations')
import d36_176_lex as LEX
import d36_176_titles as T
import d36_176_glossary as G
import d36_176_sentences as S

PROTECT = re.compile(
    r'(<math\b[^>]*>[\s\S]*?</math>|<code\b[^>]*>[\s\S]*?</code>'
    r'|<script\b[^>]*>[\s\S]*?</script>|https?://[^\s<>"\']+|[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,})'
)
TOKEN = re.compile(r'(<[^>]+>|&[A-Za-z0-9#]+;|\x03\d+\x04|[A-Za-z]+(?:[’\'-][A-Za-z]+)*[.,;:!?]?|\s+|[^<&\sA-Za-z\x01]+)')
PHRASE_KEYS = sorted({k.strip().lower() for k in LEX.PHRASES if k.strip()}, key=len, reverse=True)
PHRASE_RE = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in PHRASE_KEYS) + r')(?![A-Za-z])')
TERM_KEYS = sorted({k.strip().lower() for k in LEX.TERM if k.strip()}, key=len, reverse=True)
GLOSS_KEYS = sorted({k.strip().lower() for k in G.GLOSSARY if k.strip() and ' ' in k}, key=len, reverse=True)
GLOSS_RE = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in GLOSS_KEYS) + r')(?![A-Za-z])')
TERM_RE = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in TERM_KEYS) + r')(?![A-Za-z])')
SENT_RE = re.compile(r'(?<=[.!?])\s+(?=[A-Z])')
KEEP_LOWER = {k.lower() for k in LEX.KEEP}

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

def translate_plain(text):
    protected = []
    def stash(m):
        protected.append(m.group(0))
        return f'\x03{len(protected)-1}\x04'
    s = PROTECT.sub(stash, text)
    for pat, rep in CLAUSES:
        s = re.sub(pat, rep, s)
    # Glossary multiword substitution
    s = GLOSS_RE.sub(lambda m: G.GLOSSARY.get(m.group(0).strip().lower()) or m.group(0), s)
    # Phrase substitution
    # Exact sentence lookup from verified math corpus
    def usable(src, dst):
        if not dst: return False
        w = set(re.findall(r'[A-Za-z]{4,}', src.lower()))
        if not w: return True
        # reject wrong-sentence corpus hits with little lexical overlap
        return len(w & set(re.findall(r'[A-Za-z]{4,}', dst.lower()))) >= min(2, len(w))
    hit = S.SENTENCES.get(s.strip().lower())
    if usable(s, hit): return polish(hit)
    # Sentence/clause-level lookup on plain text
    plain = clean_text(s)
    parts = SENT_RE.split(plain)
    if len(parts) > 1 or not S.SENTENCES.get(plain.strip().lower()):
        out = []
        any_hit = False
        for part in parts:
            key = part.strip().lower()
            sv = S.SENTENCES.get(key)
            if usable(part, sv):
                out.append(sv); any_hit = True
            else:
                # try comma-separated clauses
                subs = [x.strip().lower() for x in re.split(r',\s*', part) if len(x.strip()) > 8]
                hit_any = False
                pieces = []
                for sk in subs:
                    cv = S.SENTENCES.get(sk)
                    if usable(sk, cv):
                        pieces.append(cv); hit_any = True
                    else:
                        pieces.append('')
                if hit_any and sum(1 for p in pieces if p) >= max(1, len(pieces)//2):
                    out.append('，'.join(x for x in pieces if x)); any_hit = True
                else:
                    out.append(part.strip())
        if any_hit:
            return polish(' '.join(out))
    out, pos = [], 0
    for m in PHRASE_RE.finditer(s):
        if m.start() < pos: continue
        out.append(s[pos:m.start()])
        k = m.group(0).strip().lower()
        out.append(LEX.PHRASES.get(k) or m.group(0))
        pos = m.end()
    out.append(s[pos:])
    s = ''.join(out)
    # Remove English function words adjacent to Chinese
    FUNC = r'(?:the|an|a|of|to|in|on|at|by|for|with|from|as|and|or|is|are|be|been|was|were|that|which|this|these|those|its|their|our|we|it|than|then|do|does|did|not|no|but|if|so|such|can|may|will|would|should|could|has|have|had|you|your|they|them|he|she|his|her)'
    s = re.sub(r'(?i)(?<![\w])' + FUNC + r'\s+(?=[\u4e00-\u9fff])', '', s)
    s = re.sub(r'(?i)(?<=[\u4e00-\u9fff])\s+' + FUNC + r'(?=\s|[\u4e00-\u9fff]|$)', '', s)
    s = TERM_RE.sub(lambda m: LEX.TERM.get(m.group(0).strip().lower()) or m.group(0), s)
    # Strip remaining common function words when sentence already has Chinese
    if re.search(r'[\u4e00-\u9fff]', s):
        s = re.sub(r'(?i)(?<![\w])' + FUNC + r'(?![A-Za-z])', '', s)
    # Drop untranslated lowercase Latin words inside Chinese context
    if re.search(r'[\u4e00-\u9fff]', s):
        def drop(m):
            w = m.group(1)
            if w.lower() in KEEP_LOWER or len(w) <= 2: return w
            return ''
        s = re.sub(r'(?<![<&\w/])([A-Za-z]{3,})(?![A-Za-z])', drop, s)
    s = polish(s)
    s = re.sub(r'\x03(\d+)\x04', lambda m: protected[int(m.group(1))] if int(m.group(1)) < len(protected) else '', s)
    return s

def translate_html(en):
    protected = []
    def stash(m):
        protected.append(m.group(0))
        return f'\x03{len(protected)-1}\x04'
    s = PROTECT.sub(stash, en)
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
