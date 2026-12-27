# -*- coding: utf-8 -*-
"""D36-101 HTML-preserving Chinese translation engine for biology ch42.3-45.7."""
import re, html as H
from d36_101_headings import HEADINGS, LABELS
from d36_101_terms import TERMS
from d36_101_extra import EXTRA
from d36_101_patch import PATCH
from d36_100_grammar import apply_sentence, polish, PRE
from d36_100_post import preprocess, postprocess, PHRASE, PHRASE_RE
from d36_100_lex import WORDS

URL_RE = re.compile(r'https?://|www\.|\.(org|com|edu|net|gov|pdf|html|ly)(/|$)', re.I)
SKIP_TAGS = {'math','semantics','mrow','mi','mn','mo','msup','msub','mfrac',
             'msqrt','mroot','mtable','mtr','mtd','mfenced','mtext','annotation',
             'annotation-xml','svg','path','script','style'}
PROPER = {'USA':'美国', 'U.S.':'美国', 'UK':'英国', 'UN':'联合国',
          'DNA':'DNA', 'RNA':'RNA', 'ATP':'ATP', 'HIV':'HIV', 'AIDS':'AIDS',
          'IRS':'IRS', 'NOAA':'NOAA', 'USDA':'USDA', 'USFWS':'USFWS', 'NPS':'NPS',
          'NASA':'NASA', 'CDC':'CDC', 'NIH':'NIH', 'USGS':'USGS', 'PBS':'PBS',
          'IVF':'体外受精', 'ICSI':'卵胞质内单精子注射', 'IUD':'宫内节育器',
          'FSH':'促卵泡激素', 'LH':'黄体生成素', 'GnRH':'促性腺激素释放激素',
          'hCG':'人绒毛膜促性腺激素', 'MHC':'主要组织相容性复合体',
          'CO':'CO', 'CO2':'CO₂', 'O2':'O₂', 'pH':'pH'}

ALL = {}
ALL.update(WORDS)
ALL.update(EXTRA)
ALL.update(PATCH)
ALL.update(TERMS)
ALL.update(PHRASE)
ALL.update(HEADINGS)
ALL.update(PROPER)
for k, v in HEADINGS.items():
    ALL[k] = v
for k, v in TERMS.items():
    ALL[k] = v
for k, v in PHRASE.items():
    ALL[k] = v
KEY = sorted([k for k in ALL if re.search(r'[A-Za-z]', k)], key=lambda k: (-len(k.split()), -len(k), k))

def _bound(s, i, j):
    left = s[i-1] if i > 0 else ' '
    right = s[j] if j < len(s) else ' '
    return not (left.isalnum() or right.isalnum())

def match_tokens(s):
    out, i, n = [], 0, len(s)
    while i < n:
        c = s[i]
        if c.isalnum() or c in "’'-":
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
            while j < n and (s[j].isalnum() or s[j] in "’'-"):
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
    lead = s[:len(s)-len(s.lstrip())]
    tail = s[len(s.rstrip()):]
    core = s.strip()
    t = core
    lp = PHRASE_RE.search(t)
    if lp and lp.start() == 0:
        t = PHRASE[lp.group(0).lower()] + t[lp.end():]
    t = apply_sentence(t)
    t = preprocess(t)
    if re.search(r'[\u4e00-\u9fff]', t) and not re.search(r'[A-Za-z]{2}', t):
        return lead + t + tail
    for pat, rep in PRE:
        t = re.sub(pat, rep, t, count=1, flags=re.I)
    z = match_tokens(t)
    z = polish(z)
    z = postprocess(z)
    z = re.sub(r'\b(?:is|are|the|a|an|of|by|in|to|and|or|with|for|on|as|that|which|from|at)\b(?=\s|[，。；：、？！])', '', z)
    z = re.sub(r'(?<=[\u4e00-\u9fff])\s+(?=[\u4e00-\u9fff])', '', z)
    z = re.sub(r'\s+([，。；：、！？）])', r'\1', z)
    z = re.sub(r'([，。；：、！？）])\1+', r'\1', z)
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
    return LABELS.get(label.strip(), tr_text(label))

def tr_heading(en):
    t = clean(en)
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
    if '<span class="os-title-label">' in inner:
        return re.sub(r'(<span class="os-title-label">)([^<]*)(</span>)',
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
