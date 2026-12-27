# -*- coding: utf-8 -*-
"""D36-099 translation engine: HTML-preserving, phrase-first Chinese localization."""
import re, html as H
from d36_099_dict import HEADINGS, TERMS, PHRASES
from d36_099_lex import WORDS
from d36_099_grammar import apply_sentence, polish
import d36_099_fill
import d36_099_more
from d36_099_post import purify
from d36_099_wrap import wrap
import d36_099_final

URL_RE = re.compile(r'https?://|www\.|\.(org|com|edu|net|gov|pdf|html|ly)(/|$)', re.I)
SKIP_TAGS = {'math','semantics','mrow','mi','mn','mo','msup','msub','mfrac',
             'msqrt','mroot','mtable','mtr','mtd','mfenced','mtext','annotation',
             'annotation-xml','svg','path','script','style'}

LABELS = {
 'Figure ': '图 ', 'Visual Connection': '视觉关联', 'Link to Learning': '拓展链接',
 'Evolution Connection': '演化关联', 'Career Connection': '职业链接',
 'Scientific Method Connection': '科学方法链接', 'Everyday Connection': '生活联系',
 'Art Connection': '图像关联',
}

# 通用语序与功能词改写（在词典替换之前）
PRE = [
 (r'^By the end of this section, you will be able to:', '学完本节后，你将能够：'),
 (r'^By the end of this chapter, you will be able to:', '学完本章后，你将能够：'),
 (r'^Which of the following is not (.+?)\?', r'以下哪项不是\1？'),
 (r'^Which of the following (.+?)\?', r'以下哪项\1？'),
 (r'^What is the (.+?)\?', r'\1是什么？'),
 (r'^What are the (.+?)\?', r'\1有哪些？'),
 (r'^Why is (.+?)\?', r'为什么\1？'),
 (r'^How does (.+?)\?', r'\1如何？'),
 (r'^Define (.+?)\.', r'定义\1。'),
 (r'^Explain (.+?)\.', r'解释\1。'),
 (r'^Describe (.+?)\.', r'描述\1。'),
 (r'^Compare and contrast (.+?) and (.+?)\.', r'比较\1与\2的异同。'),
 (r'^Compare (.+?) with (.+?)\.', r'比较\1与\2。'),
 (r'^Distinguish between (.+?) and (.+?)\.', r'区分\1与\2。'),
 (r'^Discuss (.+?)\.', r'讨论\1。'),
 (r'^Identify (.+?)\.', r'指出\1。'),
 (r'^List (.+?)\.', r'列出\1。'),
 (r'^True or false: (.+?)\.', r'判断正误：\1。'),
 (r'\bfor example\b', '例如'),
 (r'\bsuch as\b', '例如'),
 (r'\bin fact\b', '事实上'),
 (r'\bin addition\b', '此外'),
 (r'\bin other words\b', '换句话说'),
 (r'\bas a result\b', '因此'),
 (r'\bon the other hand\b', '另一方面'),
 (r'\bat the same time\b', '同时'),
 (r'\bin contrast\b', '相比之下'),
 (r'\bby contrast\b', '相比之下'),
 (r'\bin general\b', '一般而言'),
 (r'\bin particular\b', '尤其'),
 (r'\bon average\b', '平均而言'),
 (r'\bIt is important to (note|remember|understand) that\b', '需要注意的是'),
 (r'\bthe following\b', '下列'),
 (r'\bis called\b', '称为'),
 (r'\bare called\b', '称为'),
 (r'\bis known as\b', '称为'),
 (r'\bare known as\b', '称为'),
 (r'\breferred to as\b', '称为'),
 (r'\bis defined as\b', '定义为'),
 (r'\bconsists of\b', '由……组成'),
 (r'\bcomposed of\b', '由……组成'),
 (r'\bmade up of\b', '由……组成'),
 (r'\bis composed of\b', '由……组成'),
 (r'\bresult(s)? in\b', '导致'),
 (r'\blead(s)? to\b', '导致'),
 (r'\bdue to\b', '由于'),
 (r'\bbecause of\b', '由于'),
 (r'\bas well as\b', '以及'),
 (r'\bin order to\b', '以'),
 (r'\binstead of\b', '而非'),
 (r'\brather than\b', '而非'),
 (r'\bmore than\b', '多于'),
 (r'\bless than\b', '少于'),
 (r'\bat least\b', '至少'),
 (r'\bat most\b', '至多'),
 (r'\bup to\b', '多达'),
 (r'\bone of the\b', '……之一'),
 (r'\bboth .+? and .+?\b', None),  # placeholder, removed below
]
PRE = [(p, r) for p, r in PRE if r is not None]

# 中文后置修饰整理
POST = [
 (r'是否是否','是否'), (r'是否是','是'), (r'是否不','不'),
 (r'如何许多','多少'), (r'如何多','有多少'), (r'如何远','有多远'),
 (r'如何大','有多大'), (r'如何长','有多长'), (r'如何我们','我们如何'),
 (r'至测量','以测量'), (r'至计算','以计算'), (r'至确定','以确定'),
 (r'至解释','以解释'), (r'至观察','以观察'), (r'至发现','以发现'),
 (r'至测试','以检验'), (r'至获得','以获得'), (r'至保持','以保持'),
 (r'至使','以使'), (r'至产生','以产生'), (r'至传递','以传递'),
 (r'被使用至','被用于'), (r'需要至','需要'), (r'能够至','能够'),
 (r'使用至','用于'), (r'导致至','导致'), (r'相似至','类似于'),
 (r'相关至','与……相关'), (r'贡献至','有助于'),
 (r'于在','在'), (r'于与','与'), (r'在在','在'), (r'与与','与'),
 (r'是是','是'), (r'为为','为'), (r'至至','至'), (r'由由','由'),
 (r'的的','的'), (r'于于','于'), (r'与与','与'), (r'和和','和'),
 (r'是位于','位于'), (r'是由','由'), (r'是可见于','可见于'),
 (r'的该','的'), (r'一另一','另一个'), (r'一相同','相同'),
 (r'大约约','约'), (r'是约','约为'), (r'  +',' '),
 (r'([，。；：、！？）])\1+', r'\1'),
 (r'（\s+', '（'), (r'\s+）', '）'),
 (r'([一-鿿]) ([，。；：！？])', r'\1\2'),
]

KEY_ALL = {}
KEY_ALL.update(WORDS)
KEY_ALL.update(TERMS)
for k, v in PHRASES.items():
    KEY_ALL[k] = v
SORTED_KEYS = sorted([k for k in KEY_ALL if re.search(r'[A-Za-z]', k)],
                     key=lambda k: (-len(k.split()), -len(k), k))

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
            for key in SORTED_KEYS:
                L = len(key)
                if L <= n - i and s[i:i+L].lower() == key.lower() and _bound(s, i, i+L):
                    best = key
                    break
            if best:
                out.append(KEY_ALL[best])
                i += len(best)
                continue
            j = i + 1
            while j < n and (s[j].isalnum() or s[j] in "’'-"):
                j += 1
            w = s[i:j]
            out.append(KEY_ALL.get(w, KEY_ALL.get(w.lower(), KEY_ALL.get(w.capitalize(), w))))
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
    t = apply_sentence(core)
    if re.search(r'[\u4e00-\u9fff]', t) and not re.search(r'[A-Za-z]{2}', t):
        return lead + t + tail
    for pat, rep in PRE:
        t = re.sub(pat, rep, t, count=1, flags=re.I)
    z = match_tokens(t)
    z = polish(z)
    z = purify(z)
    z = wrap(z)
    z = d36_099_final.tidy(z)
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
            # localize aria-label and alt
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
    return LABELS.get(label, tr_text(label))

def tr_heading(en):
    t = clean(en)
    tm = re.sub(r'\s+', ' ', t).strip()
    # title with os-number handling
    m = re.match(r'^(\d+(?:\.\d+)?)\s+([\s\S]+)$', tm)
    if m and tm not in HEADINGS:
        num, rest = m.group(1), m.group(2).strip()
        zh = HEADINGS.get(tm)
        if zh:
            return zh
        zh_rest = HEADINGS.get(rest, tr_text(rest))
        return num + ' ' + zh_rest
    if tm in HEADINGS:
        return HEADINGS[tm]
    return tr_text(t)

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
        zh = TERMS.get(term, tr_text(term))
        return m.group(1) + zh + m.group(3)
    z = re.sub(r'(<dt>)([\s\S]*?)(</dt>)', dt, en)
    return re.sub(r'(<dd\b[^>]*>)([\s\S]*?)(</dd>)',
                  lambda m: m.group(1) + tr_html(m.group(2)) + m.group(3), z)

def tr_table(en):
    return tr_html(en)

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
        body = zh
        if ' ' in zh and re.match(r'^\d+(\.\d+)?\s', zh):
            body = zh.split(' ', 1)[1]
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
    if tag == 'table':
        return tr_table(en)
    if 'os-figure' in en and tag == 'div':
        return tr_figure(en)
    if tag == 'ul' and 'os-chapter-objectives' in en:
        return tr_html(en)
    return tr_html(en)
