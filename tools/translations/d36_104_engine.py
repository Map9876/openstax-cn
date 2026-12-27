# -*- coding: utf-8 -*-
"""D36-104 HTML-preserving Chinese translation engine (biology-ap-courses 4.5-7.4)."""
import re, html as H
from d36_100_lex import WORDS as BASE_WORDS
from d36_100_grammar import apply_sentence, polish, PRE
from d36_100_post import preprocess, postprocess
from d36_104_headings import HEADINGS, LABELS
from d36_104_terms import TERMS
from d36_104_dict import WORDS as EXTRA_WORDS, TERMS2
from d36_104_post import polish_sentence, clean_sentence, structural_rewrite, grammar_rewrite, full_rewrite, PATCH_SENT
from d36_104_extra import PHRASE, PHRASE_RE
from d36_104_patch import PROPER, MULTI, FIX, ALL_PHRASE, PHRASE_KEY, FIX2

URL_RE = re.compile(r'https?://|www\.|\.(org|com|edu|net|gov|pdf|html|ly)(/|$)', re.I)
SUP_SUB = {'sup','sub'}
SKIP_TAGS = {'math','semantics','mrow','mi','mn','mo','msup','msub','mfrac',
             'msqrt','mroot','mtable','mtr','mtd','mfenced','mtext','annotation',
             'annotation-xml','svg','path','script','style',}
# 保护常见生物化学分子式与课程缩写不被拆成单字母
PROTECT = {
 'ATP':'ATP','ADP':'ADP','AMP':'AMP','NADH':'NADH','NAD+':'NAD⁺','FADH2':'FADH₂',
 'FAD':'FAD','NADPH':'NADPH','CoA':'辅酶 A','CO2':'CO₂','O2':'O₂','H2O':'H₂O',
 'Pi':'Pi','P i':'Pi','DNA':'DNA','RNA':'RNA','mRNA':'mRNA','tRNA':'tRNA',
 'pH':'pH','Na+':'Na⁺','K+':'K⁺','H+':'H⁺','Ca2+':'Ca²⁺','Cl-':'Cl⁻',
 'AP':'AP®','APLO':'APLO','ATPase':'ATP 酶','NAD':'NAD⁺',
 'GTP':'GTP','DNP':'DNP','LDL':'LDL','HDL':'HDL','UV':'UV',
 'I':'I','II':'II','III':'III','IV':'IV','V':'V','Q':'Q',
}
for _k, _v in list(PROTECT.items()):
 if _k.upper()!=_k: PROTECT[_k.upper()]=_v
ALL = {}
ALL.update(BASE_WORDS)
ALL.update(EXTRA_WORDS)
ALL.update(TERMS)
ALL.update(TERMS2)
ALL.update(HEADINGS)
ALL.update(PHRASE)
ALL.update(MULTI)
ALL.update(PROPER)

# Multi-word phrase table compiled by token sequence
TOK_PHRASE = {}
for k in PHRASE_KEY:
    toks = [w.lower() for w in re.findall(r"[A-Za-z][A-Za-z0-9+₂’'\-]*|[0-9]+", k)]
    if toks:
        TOK_PHRASE[tuple(toks)] = ALL_PHRASE[k]
MAX_PHRASE = max((len(k) for k in TOK_PHRASE), default=0)

KEY = sorted([k for k in ALL if re.search(r'[A-Za-z]', k)], key=lambda k: (-len(k.split()), -len(k), k))

def _bound(s, i, j):
    left = s[i-1] if i > 0 else ' '
    right = s[j] if j < len(s) else ' '
    return not (left.isalnum() or right.isalnum())

def match_phrase(s):
    toks = re.findall(r"[A-Za-z][A-Za-z0-9+₂’'\-]*|[0-9]+|[^A-Za-z0-9+₂’'\-]+", s)
    low = [t.lower() for t in toks]
    out, i, n = [], 0, len(toks)
    while i < n:
        best = None
        for L in range(min(MAX_PHRASE, n - i), 0, -1):
            key = tuple(low[i:i+L])
            if key in TOK_PHRASE:
                best = (TOK_PHRASE[key], L)
                break
        if best:
            out.append(best[0])
            i += best[1]
            continue
        out.append(toks[i])
        i += 1
    return ''.join(out)

def match_tokens(s):
    out, i, n = [], 0, len(s)
    while i < n:
        c = s[i]
        if c.isalnum() or c in "’'-+₂":
            best = None
            for key in KEY:
                L = len(key)
                if L <= n - i and s[i:i+L].lower() == key.lower() and _bound(s, i, i+L):
                    best = key
                    break
            if best:
                out.append(ALL[best])
                i += len(best)
                continue
            j = i + 1
            while j < n and (s[j].isalnum() or s[j] in "’'-+₂"):
                j += 1
            w = s[i:j]
            out.append(ALL.get(w, ALL.get(w.lower(), ALL.get(w.capitalize(), w))))
            i = j
            continue
        out.append(c)
        i += 1
    return ''.join(out)

def tr_text(s, skip_math=False):
    if not s or not s.strip():
        return s
    if URL_RE.search(s) or skip_math or not re.search(r'[A-Za-z]{2}', s):
        return s
    # 纯化学分子式/缩写/数字表格单元保持原样
    if re.fullmatch(r"[\d.,+\-–±/()%²₃⁺⁻\s]{1,90}", s):
        return s
    lead = s[:len(s)-len(s.lstrip())]
    tail = s[len(s.rstrip()):]
    core = full_rewrite(PATCH_SENT(s.strip()))
    t = polish_sentence(core)
    t = structural_rewrite(t)
    lp = PHRASE_RE.search(t)
    if lp and lp.start() == 0:
        t = PHRASE[lp.group(0).lower()] + t[lp.end():]
    t = apply_sentence(t)
    t = preprocess(t)
    for pat, rep in PRE:
        t = re.sub(pat, rep, t, count=1, flags=re.I)
    z = match_phrase(t)
    z = match_tokens(z)
    z = polish(z)
    z = postprocess(z)
    for pat, rep in FIX:
        z = re.sub(pat, rep, z)
    for pat, rep in FIX2:
        z = re.sub(pat, rep, z, flags=re.I)
    z = clean_sentence(z).replace('AP®®', 'AP®').replace('AP ®','AP®')
    return lead + z + tail

def tr_attr_val(v):
    if not v or URL_RE.search(v) or not re.search(r'[A-Za-z]{2}', v):
        return v
    z = tr_text(v)
    return H.escape(z[:600], quote=True)

def tr_html(h):
    parts = re.split(r'(<[^>]+>)', h)
    out = []
    math_depth = 0
    for p in parts:
        if not p:
            continue
        if p.startswith('<'):
            m = re.match(r'^<\s*/?\s*([a-zA-Z0-9-]+)', p)
            tag = m.group(1).lower() if m else ''
            if tag in SUP_SUB:
                p = re.sub(r'>([^<]*)<', '>\1<', p)
                out.append(p)
                continue
            if tag in SKIP_TAGS:
                if p.startswith('</'):
                    math_depth = max(0, math_depth - 1)
                elif not p.endswith('/>'):
                    math_depth += 1
            def repl_attr(am):
                name, val = am.group(1), am.group(2)
                if name in ('alt','data-alt','data-summary','aria-label') and not URL_RE.search(val):
                    return f'{name}="{tr_attr_val(val)}"'
                return am.group(0)
            p = re.sub(r'\b(alt|data-alt|data-summary|aria-label)="([^"]*)"', repl_attr, p)
            out.append(p)
        else:
            out.append(tr_text(p, math_depth > 0) if re.search(r'[A-Za-z]{2}', p) and not URL_RE.search(p) else p)
    return ''.join(out)

def clean(h):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h)).strip()

def tr_label(label):
    t = label.strip()
    return LABELS.get(t, HEADINGS.get(t, tr_text(t)))

def tr_heading(en):
    t = clean(en).replace('\xa0', ' ')
    tm = re.sub(r'\s+', ' ', t).strip()
    if tm in HEADINGS:
        return HEADINGS[tm]
    m = re.match(r'^(\d+(?:\.\d+)?)\s+([\s\S]+)$', tm)
    if m:
        num, rest = m.group(1), m.group(2).strip()
        if tm in TERMS:
            return num + ' ' + TERMS[tm]
        if rest in HEADINGS:
            return num + ' ' + HEADINGS[rest]
        if rest in TERMS:
            return num + ' ' + TERMS[rest]
        return num + ' ' + tr_text(rest)
    return tr_text(tm)

def tr_figure(en):
    z = en
    z = re.sub(r'(<span class="os-title-label">)([^<]*)(</span>)',
               lambda m: m.group(1) + tr_label(m.group(2)) + m.group(3), z)
    z = re.sub(r'(<span class="os-caption">)([\s\S]*?)(</span>\s*</figcaption>)',
               lambda m: m.group(1) + tr_html(m.group(2)) + m.group(3), z, count=1)
    return tr_html(z)

def tr_dl(en):
    def dt(m):
        term = clean(m.group(2))
        zh = TERMS.get(term, HEADINGS.get(term, tr_text(term)))
        return m.group(1) + zh + m.group(3)
    z = re.sub(r'(<dt>)([\s\S]*?)(</dt>)', dt, en)
    return re.sub(r'(<dd\b[^>]*>)([\s\S]*?)(</dd>)',
                  lambda m: m.group(1) + tr_html(m.group(2)) + m.group(3), z)

def text_node(en, zh):
    m = re.match(r'^(<h[234][^>]*>)([\s\S]*)(</h[234]>)$', en.strip())
    if not m:
        return tr_html(en)
    inner = m.group(2)
    if 'os-title-label' in inner or 'os-subtitle-label' in inner:
        return re.sub(r'(<span class="os-(?:title|subtitle)-label">)([^<]*)(</span>)',
                      lambda x: x.group(1) + tr_label(x.group(2)) + x.group(3), m.group(1) + inner + m.group(3))
    if '<span class="os-number">' in inner:
        num = re.search(r'<span class="os-number">([\s\S]*?)</span>', inner)
        div = re.search(r'<span class="os-divider">([\s\S]*?)</span>', inner)
        head = m.group(1)
        if num:
            head += '<span class="os-number">' + num.group(1) + '</span>'
        if div:
            head += '<span class="os-divider">' + div.group(1) + '</span>'
        body = re.sub(r'^\d+(?:\.\d+)?\s*', '', zh)
        return head + '<span class="os-text">' + body + '</span>' + m.group(3)
    return m.group(1) + zh + m.group(3)

def translate_block(b, title_zh):
    bid, en, tag = b['id'], b['en'], b['tag']
    if bid.startswith('title-'):
        return text_node(en, title_zh)
    if bid.startswith('page_') and bid.endswith('_titlecreatedbycookbook'):
        return re.sub(r'(<span[^>]*class="os-text"[^>]*>)([\s\S]*?)(</span>)',
                      lambda x: x.group(1) + (title_zh.split(' ', 1)[1] if ' ' in title_zh else title_zh) + x.group(3), en)
    if tag in ('h2', 'h3', 'h4'):
        return text_node(en, tr_heading(en))
    if tag == 'dl':
        return tr_dl(en)
    if 'os-figure' in en and tag == 'div':
        return tr_figure(en)
    return tr_html(en)
