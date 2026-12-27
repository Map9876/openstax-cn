# -*- coding: utf-8 -*-
"""D36-113 HTML-preserving EN->ZH translation engine for biology-ap-courses ch33.3-36.1.

Protects markup, links, math, figures and scientific tokens; applies structural
phrase rules + domain lexicon; preserves all block ids for align checks.
"""
import re, html as H
import d36_113_lex as L
import d36_113_dict as D

URL_RE = re.compile(r'https?://|www\.|\.(?:org|com|edu|net|gov|pdf|html|ly)(?:/|$)', re.I)
SKIP_TAGS = {'math','semantics','mrow','mi','mn','mo','msup','msub','mfrac',
             'msqrt','mroot','mtable','mtr','mtd','mfenced','mtext','annotation',
             'annotation-xml','svg','path','script','style'}

# Tokens kept in Latin script (units, notation, acronyms, species/latin names)
KEEP = set("""AP ATP ADP AMP NADH NAD FAD DNA RNA mRNA tRNA rRNA HIV AIDS PCR MHC
IgM IgG IgA IgD IgE TCR BCR FSH LH GnRH hCG IVF ICSI PGD ART SCID TSH ADH
SCID DNA V J T B I II III IV V VI VII VIII IX X XI XII a b c d e f
ppm CO2 O2 H2O pH Na K Ca Cl °C °F Hz dB nm µm mm cm m g kg mg mL L mol M
IgA IgD IgE IgG IgM ABCD ABCD""".split())

TERMS = dict(D.WORDS)
TERMS.update(L.TERMS)
PHRASES = dict(L.PHRASES)
PHRASES.update({
    "connection for ap® courses": "与 AP® 课程的衔接",
    "everyday connection for ap® courses": "与 AP® 课程的日常联系",
    "science practice connection for ap® courses": "与 AP® 课程的科学实践联系",
    "what is the basic structure of": "……的基本结构是什么",
    "what are the functions of": "……的功能有哪些",
    "how are": "……如何",
    "much of the information in this section is not within the scope for": "本节的大部分内容超出",
    "information presented and the examples highlighted in the section support": "本节呈现的信息与突出实例支持",
    "provide a transparent foundation for": "为……提供清晰的基础",
    "a learning objective merges required content with one or more of the seven science practices": "每一项学习目标都将必学内容与七项科学实践中的一项或多项相结合",
    "is defined as": "被定义为",
    "refers to": "指",
    "consists of": "由……组成",
    "is composed of": "由……组成",
    "made up of": "由……组成",
    "results in": "导致",
    "also known as": "也称为",
    "leads to": "导致",
    "caused by": "由……引起",
    "in response to": "响应",
    "in order to": "为了",
    "as a result of": "由于",
    "for example": "例如",
    "for instance": "例如",
    "such as": "例如",
    "is able to": "能够",
    "are able to": "能够",
    "there are": "存在",
    "in addition to": "除……之外",
    "is a type of": "是一种",
    "is a form of": "是一种",
    "are a type of": "是一类",
    "are a group of": "是一类",
    "is characterized by": "的特征是",
    "are characterized by": "的特征是",
    "is defined as": "被定义为",
    "is composed of": "由……组成",
    "consists of": "由……组成",
    "made up of": "由……组成",
    "results in": "导致",
    "also known as": "也称为",
    "leads to": "导致",
    "due to": "由于",
    "in response to": "响应",
    "as a result of": "由于",
    "for example": "例如",
    "for instance": "例如",
    "such as": "例如",
    "in addition": "此外",
    "on the other hand": "另一方面",
    "in contrast": "相比之下",
    "at the same time": "同时",
    "you do not need to know": "你不必掌握",
    "what is important to understand is that": "重要的是要理解",
    "is able to": "能够",
    "are able to": "能够",
    "there are": "存在",
    "there is": "存在",
})
LABELS = dict(L.PHRASES)
LABELS.update({
    "View Figure": "查看图", "View Table": "查看表",
    "Click to enlarge this image": "点击放大此图", "Click to enlarge image": "点击放大图像",
    "Go to Section": "前往节", "Image Description": "图像描述", "Credit": "来源",
    "Answer Key": "答案", "Learning Objectives": "学习目标", "Chapter Outline": "本章提纲",
    "Connection for AP® Courses": "与 AP® 课程的衔接",
    "Everyday Connection for AP® Courses": "与 AP® 课程的日常联系",
    "Science Practice Connection for AP® Courses": "与 AP® 课程的科学实践联系",
    "Link to Learning": "拓展学习", "Visual Connection": "视觉连接",
    "Everyday Connection": "日常连接", "Evolution Connection": "进化连接",
    "Career Connection": "职业连接", "Think About It": "想一想",
    "Teacher Support": "教师支持", "Check Your Understanding": "检查你的理解",
    "Interactive Link": "互动链接", "Activity": "活动", "Footnotes": "脚注",
    "Essential Knowledge": "必备知识", "Science Practice": "科学实践",
    "Learning Objective": "学习目标", "Enduring Understanding": "持久理解",
    "Big Idea": "大观念", "Figure": "图", "Table": "表",
})

PHRASE_SORTED = sorted(PHRASES.items(), key=lambda kv: -len(kv[0]))
KEY = sorted([k for k in TERMS if re.search(r'[A-Za-z]', k)],
             key=lambda k: (-len(k.split()), -len(k), k))
KEY_MAP = {k.lower(): v for k, v in TERMS.items()}
LABEL_MAP = {k.lower(): v for k, v in LABELS.items()}

ARTIFACTS = [
    ('在……中血液', '在血液中'), ('在……中循环', '在循环中'), ('在……中  circulation', '在循环中'),
    ('结果在……中', '导致'), ('发生在……中', '存在于'), ('在……中  gastric', '在胃液中'),
    ('也已知的作为', '也称为'), ('你做不需要', '你不需要'), ('至 know', '掌握'),
    ('至 understand', '理解'), ('什么是重要的', '重要的是'),
    ('当……时抗体', '当抗体'), ('当……时', '当'),
    ('该抗体是', '抗体是'), ('当……时抗体', '当抗体'),
    ('……是什么', '是什么'), ('……有哪些', '有哪些'),
    ('在……下', '在……条件下'), ('的 的', '的'), ('与与', '与'),
    ('通过通过', '通过'), ('在……中在……中', '在……中'),
    ('被 称为', '称为'), ('是 是', '是'),
]

SENT_RULES = [
    (r'^What is the (.+?)\?$', lambda m: '什么是' + tr_text(m.group(1)) + '？'),
    (r'^What is an? (.+?)\?$', lambda m: '什么是' + tr_text(m.group(1)) + '？'),
    (r'^What are the (.+?)\?$', lambda m: '……有哪些' + tr_text(m.group(1)) + '？'),
    (r'^What are (.+?)\?$', lambda m: tr_text(m.group(1)) + '有哪些？'),
    (r'^How (?:do|does) (.+?)\?$', lambda m: tr_text(m.group(1)) + '如何？'),
    (r'^How (?:can|is|are) (.+?)\?$', lambda m: tr_text(m.group(1)) + '如何？'),
    (r'^Why (?:do|does|is|are) (.+?)\?$', lambda m: '为什么' + tr_text(m.group(1)) + '？'),
    (r'^Which of the following (.+?)\?$', lambda m: '以下哪项' + tr_text(m.group(1)) + '？'),
    (r'^Where (.+?)\?$', lambda m: tr_text(m.group(1)) + '在哪里？'),
]


def clean(h):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h)).strip()


def tr_question(s):
    """Translate short questions/objectives by clause-level English->Chinese rewriting."""
    s = re.sub(r'\s+', ' ', s.replace('\xa0', ' ')).strip()
    s = re.sub(r'<sup>®</sup>', '®', s)
    low = s.lower()
    # split into clauses on conjunctions, keeping delimiter
    parts = re.split(r'(\band\b|\bor\b|\bbut\b|\bwhile\b|\bhowever\b|[,;])', s, flags=re.I)
    out = []
    for seg in parts:
        if re.fullmatch(r'(?:and|or|but|while|however|[,;])', seg, re.I):
            out.append('，' if seg != 'or' else '或')
            continue
        z = _tr_clause(seg)
        out.append(z)
    z = ''.join(out)
    z = re.sub(r'\s+', '', z)
    z = re.sub(r'([，。；：、！？])\1+', r'\1', z)
    z = z.replace('?？', '？').replace('：?', '？').replace('？:', '？')
    return z if not re.search(r'[A-Za-z]{4,}', z) else None


def _tr_clause(s):
    s = s.strip()
    if not s: return ''
    low = s.lower().rstrip('?')
    # "What is/are ..."
    m = re.match(r'^(?:what|which) is (?:an? )?(?:the )?(.+)$', s, re.I)
    if m:
        b = _phrase(m.group(1)).rstrip('?？')
        return '什么是' + b + '？' if not b.endswith('是什么') else b + '？'
    m = re.match(r'^(?:what|which) are (?:the )?(.+)$', s, re.I)
    if m:
        b = _phrase(m.group(1)).rstrip('?？')
        return b + '有哪些？' if not b.endswith('有哪些') else b + '？'
    m = re.match(r'^how (?:do|does|can|is|are) (.+)$', s, re.I)
    if m:
        body = _phrase(m.group(1)).rstrip('?？')
        m2 = re.match(r'^(.+?) (?:by|through|using|with|in) (.+)$', m.group(1), re.I)
        if m2 and len(m2.group(1)) < 40:
            return _phrase(m2.group(2)) + '如何使' + _phrase(m2.group(1)) + '？'
        return body + '如何？' if not body.endswith('如何') else body + '？'
    m = re.match(r'^why (?:do|does|is|are) (.+)$', s, re.I)
    if m: return '为什么' + _phrase(m.group(1)).rstrip('?？') + '？'
    m = re.match(r'^which of the following (.+)$', s, re.I)
    if m: return '以下哪项' + _phrase(m.group(1)).rstrip('?？') + '？'
    m = re.match(r'^where (.+)$', s, re.I)
    if m: return _phrase(m.group(1)).rstrip('?？') + '在哪里？'
    return _phrase(s)


def _tr_np(en):
    """Translate a noun phrase with simple adjective+noun reordering."""
    s = re.sub(r'^(?:the|a|an|of|in|by|for|to|from|with|as|that|which|is|are|be)\s+', '', en.strip(), flags=re.I)
    toks = re.findall(r"[A-Za-z][A-Za-z'’-]*|[0-9]+|[^A-Za-z0-9'’-]+", s)
    words = [t for t in toks if re.search(r'[A-Za-z]', t)]
    low = [w.lower() for w in words]
    # find head noun: last non-adjective word
    ADJ = {'basic','structure','main','major','different','specific','human','animal','plant',
           'male','female','external','internal','immune','adaptive','innate','cellular',
           'humoral','three','two','five','four','first','second','third','new','old',
           'sexual','asexual','genetic','genetically','identical','unique','common',
           'typical','important','primary','secondary','mucosal','systemic','local',
           'global',' abiotic','biotic','terrestrial','aquatic','marine','freshwater',
           'tropical','temperate','boreal','arctic','northern','southern','subtropical'}
    if len(words) >= 2 and low[-1] not in ADJ:
        head = words[-1]
        mods = words[:-1]
        zh_mods = ''.join(KEY_MAP.get(w.lower(), w) for w in mods)
        zh_head = KEY_MAP.get(head.lower(), head)
        return zh_mods + '的' + zh_head if re.search(r'[\u4e00-\u9fff]', zh_mods) else zh_mods + zh_head
    return ''.join(KEY_MAP.get(w.lower(), w) for w in words)


def _phrase(s):
    """Translate a clause using phrase rules + glossary, avoiding word-by-word artifacts."""
    tokens = []
    def stash(m):
        tokens.append(m.group(0))
        return f'\x00{len(tokens)-1}\x00'
    t = re.sub(r'\b\d+(?:\.\d+)?\b', stash, s)
    t = match_phrases(t)
    t = match_terms(t)
    def unstash(m):
        v = tokens[int(m.group(1))]
        return KEY_MAP.get(v.lower(), v)
    t = re.sub(r'\x00(\d+)\x00', unstash, t)
    return t


def _bound(s, i, j):
    left = s[i-1] if i > 0 else ' '
    right = s[j] if j < len(s) else ' '
    return not (left.isalnum() or right.isalnum())


def match_terms(s):
    """Longest-first term replacement with ASCII word boundaries."""
    out, i, n = [], 0, len(s)
    while i < n:
        c = s[i]
        if c.isalnum() or c in "’'-+₂":
            best = None
            for k in KEY:
                Lk = len(k)
                if Lk <= n - i and s[i:i+Lk].lower() == k.lower() and _bound(s, i, i+Lk):
                    best = k; break
            if best:
                out.append(TERMS[best]); i += len(best); continue
            j = i + 1
            while j < n and (s[j].isalnum() or s[j] in "’'-+₂"): j += 1
            w = s[i:j]
            out.append(KEY_MAP.get(w.lower(), w))
            i = j; continue
        out.append(c); i += 1
    return ''.join(out)


def match_phrases(s):
    """Phrase replacement before token matching (protects already-Chinese text)."""
    out, i, n = [], 0, len(s)
    while i < n:
        best = None
        for k, v in PHRASE_SORTED:
            if s[i:i+len(k)].lower() == k.lower():
                best = (v, len(k)); break
        if best:
            out.append(best[0]); i += best[1]; continue
        out.append(s[i]); i += 1
    return ''.join(out)


def tr_text(s, skip_math=False):
    if not s or not s.strip(): return s
    if URL_RE.search(s) or skip_math or not re.search(r'[A-Za-z]{2}', s): return s
    if re.fullmatch(r'[\d.,+\-–±/()%²₃⁺⁻\s]{1,90}', s): return s
    lead = s[:len(s)-len(s.lstrip())]
    tail = s[len(s.rstrip()):]
    core = s.strip()

    if len(core) < 240:
        qz = tr_question(core)
        if qz: return lead + qz + tail

    tokens = []
    def stash(m):
        tokens.append(m.group(0))
        return f'\x00{len(tokens)-1}\x00'
    # Protect entities, numeric+units, pure numbers, uppercase acronyms, Latin binomials/keep tokens
    t = re.sub(r'&[a-zA-Z0-9#]+;', stash, core)
    t = re.sub(r'\b\d+(?:\.\d+)?\s*(?:%|°C|°F|Hz|dB|nm|µm|mm|cm|m|g|kg|mg|mL|L|mol|M|mM|µM|ppm|mmHg|mg/dL|mmol/L|g/dL|cal|kcal|J|kJ|W|V|mV|Pa|kPa|atm|ft|mi|km|acres?|pounds?|inches?|feet|foot|yards?|miles?|s|min|h|d)\b', stash, t, flags=re.I)
    t = re.sub(r'\b\d+(?:\.\d+)?\b', stash, t)
    t = re.sub(r'\b[A-Z]{2,}(?:-[A-Z0-9]+)?\b', lambda m: stash(m) if m.group(0) not in KEEP else stash(m), t)
    t = re.sub(r'\b(?:[A-Z][a-z]+)?[A-Z][A-Za-z0-9]*(?:-[A-Za-z]+)*\b',
               lambda m: stash(m) if m.group(0) in KEEP else m.group(0), t)

    # Multiword phrases first (on raw English), then longest-first terms
    z = match_phrases(t)
    z = match_terms(z)
    # Resolve common inflectional forms not in lexicon
    def lemma(w):
        lw = w.lower()
        if lw in KEY_MAP: return KEY_MAP[lw]
        for suf_len, suf in ((3,'ies'), (3,'ing'), (2,'ed'), (2,'es'), (1,'s')):
            if lw.endswith(suf) and len(lw) > suf_len + 2:
                stem = lw[:-suf_len]
                if suf == 'ies': stem += 'y'
                elif suf == 'ing' and stem.endswith('t'): stem += 't'
                elif suf == 'ed' and stem.endswith('l'): stem += 'l'
                if stem in KEY_MAP: return KEY_MAP[stem]
        return w
    z = re.sub(r"[A-Za-z][A-Za-z’'-]*", lambda m: lemma(m.group(0)), z)
    # Restore tokens (translate most of them via glossary if present)
    def unstash(m):
        v = tokens[int(m.group(1))]
        if v.startswith('&') or re.match(r'^\d', v): return v
        return KEY_MAP.get(v.lower(), v)
    z = re.sub(r'\x00(\d+)\x00', unstash, z)
    z = z.replace('\x00', '')

    # Cleanup common artifacts
    for a, b in ARTIFACTS:
        z = z.replace(a, b)
    z = z.replace('AP®®', 'AP®').replace('AP ®', 'AP®')
    z = z.replace('……是什么的', '是什么').replace('……有哪些的', '有哪些')
    z = re.sub(r'([，。；：、！？,.;:])\1+', r'\1', z)
    z = re.sub(r'(?<=[\u4e00-\u9fff]) +(?=[\u4e00-\u9fff])', '', z)
    z = re.sub(r' +([，。；：、！？])', r'\1', z)
    z = re.sub(r'([，。；：、！？]) +', r'\1', z)
    z = re.sub(r'\s*\.\s*$', '。', z) if re.search(r'[\u4e00-\u9fff]', z) else z
    return lead + z + tail


def tr_attr_val(v):
    if not v or URL_RE.search(v) or not re.search(r'[A-Za-z]{2}', v): return v
    lv = v.strip().lower()
    if lv in LABEL_MAP: return H.escape(LABEL_MAP[lv], quote=True)
    z = tr_text(v)
    return H.escape(z[:600], quote=True)


def tr_html(h):
    """Translate text nodes and accessibility/caption attributes, keep all tags verbatim."""
    parts = re.split(r'(<[^>]+>)', h)
    out, math_depth = [], 0
    for p in parts:
        if not p: continue
        if p.startswith('<'):
            m = re.match(r'^<\s*/?\s*([a-zA-Z0-9-]+)', p)
            tag = m.group(1).lower() if m else ''
            if tag in SKIP_TAGS:
                if p.startswith('</'): math_depth = max(0, math_depth - 1)
                elif not p.endswith('/>'): math_depth += 1
                out.append(p); continue
            def repl_attr(am):
                name, val = am.group(1), am.group(2)
                if name in ('alt', 'data-alt', 'data-summary', 'aria-label') and not URL_RE.search(val):
                    return f'{name}="{tr_attr_val(val)}"'
                return am.group(0)
            out.append(re.sub(r'\b(alt|data-alt|data-summary|aria-label)="([^"]*)"', repl_attr, p))
        else:
            out.append(tr_text(p, math_depth > 0) if re.search(r'[A-Za-z]{2}', p) and not URL_RE.search(p) else p)
    return ''.join(out)


def tr_label(label):
    t = label.strip().replace('\xa0', ' ').replace('&nbsp;', ' ')
    return LABEL_MAP.get(t.lower(), tr_text(t))


def tr_heading(en):
    t = clean(en).replace('\xa0', ' ').replace('&nbsp;', ' ')
    tm = re.sub(r'\s+', ' ', t).strip()
    if tm.lower() in LABEL_MAP: return LABEL_MAP[tm.lower()]
    m = re.match(r'^(\d+(?:\.\d+)?)\s+([\s\S]+)$', tm)
    if m:
        num, rest = m.group(1), m.group(2).strip()
        return num + ' ' + (LABEL_MAP.get(rest.lower()) or TERMS.get(rest) or tr_text(rest))
    return tr_text(tm)


def text_node(en, zh):
    m = re.match(r'^(<h[234][^>]*>)([\s\S]*)(</h[234]>)$', en.strip())
    if not m: return tr_html(en)
    inner = m.group(2)
    if 'os-title-label' in inner or 'os-subtitle-label' in inner:
        return re.sub(r'(<span class="os-(?:title|subtitle)-label">)([^<]*)(</span>)',
                      lambda x: x.group(1) + tr_label(x.group(2)) + x.group(3),
                      m.group(1) + inner + m.group(3))
    if '<span class="os-number">' in inner or 'os-text' in inner:
        num = re.search(r'<span class="os-number">([\s\S]*?)</span>', inner)
        div = re.search(r'<span class="os-divider">([\s\S]*?)</span>', inner)
        head = m.group(1)
        if num: head += '<span class="os-number">' + num.group(1) + '</span>'
        if div: head += '<span class="os-divider">' + div.group(1) + '</span>'
        body = re.sub(r'^\d+(?:\.\d+)?\s*', '', zh)
        return head + '<span class="os-text">' + H.escape(body) + '</span>' + m.group(3)
    return m.group(1) + zh + m.group(3)


def tr_dl(en):
    def dt(m):
        term = clean(m.group(2))
        return m.group(1) + (TERMS.get(term, tr_text(term))) + m.group(3)
    z = re.sub(r'(<dt>)([\s\S]*?)(</dt>)', dt, en)
    return re.sub(r'(<dd\b[^>]*>)([\s\S]*?)(</dd>)',
                  lambda m: m.group(1) + tr_html(m.group(2)) + m.group(3), z)


def tr_figure(en):
    z = re.sub(r'(<span class="os-title-label">)([^<]*)(</span>)',
               lambda m: m.group(1) + tr_label(m.group(2)) + m.group(3), en)
    z = re.sub(r'(<span class="os-caption">)([\s\S]*?)(</span>\s*</figcaption>)',
               lambda m: m.group(1) + tr_html(m.group(2)) + m.group(3), z, count=1)
    return tr_html(z)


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
