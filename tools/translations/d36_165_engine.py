# -*- coding: utf-8 -*-
"""D36-165: structure-preserving nursing English -> Chinese HTML translation engine."""
import re, html, sys, difflib
sys.path.insert(0, 'tools/translations')
import d36_165_lex as LEX

PROTECT = re.compile(r'(<math\b[^>]*>[\s\S]*?</math>|<code\b[^>]*>[\s\S]*?</code>|<script\b[^>]*>[\s\S]*?</script>)')
TOKEN = re.compile(r'(<[^>]+>|&[A-Za-z0-9#]+;|\x01\d+\x02|[A-Za-z]+(?:[’\'-][A-Za-z]+)*[.,;:!?]?|\s+|[^<&\sA-Za-z\x01]+)')
PHRASE_KEYS = sorted({k.strip().lower() for k in LEX.PHRASES if k.strip()}, key=len, reverse=True)
PHRASE_RE = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in PHRASE_KEYS) + r')(?![A-Za-z])')
TERM_KEYS = sorted({k.strip().lower() for k in LEX.TERM if k.strip()}, key=len, reverse=True)
TERM_RE = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in TERM_KEYS) + r')(?![A-Za-z])')
WORD_KEYS = sorted({k.strip().lower() for k in LEX.WORD if k.strip()}, key=len, reverse=True)
WORD_RE = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in WORD_KEYS) + r')(?![A-Za-z])')

KEEP_LOWER = {k.lower() for k in LEX.KEEP}
KEEP_PROPER = set('''OpenStax CDC WHO ANA OSHA FDA NCSBN QSEN CJMM Bates Jensen Braden Wagner Parkland
Rule of Nines Montgomery Betadine Foley Parkland QSEN Centers for Disease Control and Prevention
World Health Organization American Nurses Association The Joint Commission Agency for Healthcare
Research and Quality National Council of State Boards of Nursing Staphylococcus aureus
Clostridioides difficile Escherichia coli Pseudomonas aeruginosa Mycobacterium tuberculosis
Staphylococcus Streptococcus Candida Aspergillus Influenza RSV HIV HBV HCV MRSA VRE
Creative Commons Flickr Wikimedia Wikipedia PubMed NCBI MedlinePlus WebMD UpToDate
January February March April May June July August September October November December
Monday Tuesday Wednesday Thursday Friday Saturday Sunday'''.split())
KEEP_PROPER_LOWER = {k.lower() for k in KEEP_PROPER}

FUNC_WORDS = r'(?:a|an|the|of|to|in|on|at|by|for|with|from|as|over|under|above|below|between|along|across|through|into|and|or|is|are|be|been|was|were|that|which|this|these|those|its|their|our|we|it|than|then|do|does|did|not|no|but|if|so|such|can|may|will|would|should|could|has|have|had)'

LABELS = {
 'Figure ': '图 ', 'Figure': '图 ', 'Table ': '表 ', 'Table': '表 ',
 'Definition': '定义', 'Example ': '例 ', 'Example': '例 ',
 'Solution': '解', 'Check Your Learning': '检验你的学习', 'Answer': '答案',
 'Answers': '答案', 'Learning Objectives': '学习目标', 'Key Terms': '关键术语',
 'Summary': '本章小结', 'Exercises': '习题', 'Chapter Outline': '章节大纲',
 'Introduction': '导言', 'References': '参考文献', 'Review Questions': '复习题',
 'Critical Thinking': '批判性思维', 'Clinical Safety and Procedures (QSEN)': '临床安全与操作（QSEN）',
 'Link to Learning': '拓展学习', 'Patient Conversations': '患者对话',
 'Real RN Stories': '真实注册护士故事', 'Unfolding Case Study': '逐步展开的案例研究',
}

def clean_text(h):
    h = re.sub(r'<[^>]+>', ' ', h)
    return re.sub(r'\s+', ' ', html.unescape(h)).strip()

def norm(s):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', html.unescape(s))).strip()

SENTENCES = {}
SENT_KEYS = []
NURSING_TEXTS = set()
def load_sentences(pairs):
    for en, zh in pairs:
        e, z = norm(en).strip(), norm(zh).strip()
        if len(e) >= 15 and z and re.search(r'[\u4e00-\u9fff]', z):
            SENTENCES[e] = z

def add_nursing(pairs):
    for en, zh in pairs:
        e, z = norm(en).strip(), norm(zh).strip()
        if e and z and re.search(r'[\u4e00-\u9fff]', z):
            NURSING_TEXTS.add(e)
            SENTENCES[e] = z
def freeze_sentences():
    global SENT_KEYS
    try:
        import d36_165_manual as MANUAL
        for k, v in MANUAL.SENT.items(): SENTENCES[norm(k)] = v
    except Exception: pass
    SENT_KEYS = list(SENTENCES.keys())
    NURSING_KEYS = list(NURSING_TEXTS)

def lookup_multi(text, table):
    keys = sorted({k.strip().lower() for k in table if ' ' in k.strip() or '-' in k.strip()}, key=len, reverse=True)
    if not keys: return text
    pat = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in keys) + r')(?![A-Za-z])')
    return pat.sub(lambda m: table.get(m.group(0).strip().lower()) or table.get(m.group(0).strip()) or m.group(0), text)

def translate_plain(text):
    protected = []
    def stash(m):
        protected.append(m.group(0))
        return f'\x01{len(protected)-1}\x02'
    s0 = PROTECT.sub(stash, text)
    s = lookup_multi(s0, LEX.PHRASES)
    s = lookup_multi(s, LEX.TERM)
    out = []
    for tok in TOKEN.findall(s):
        if tok.startswith('<') or tok.startswith('&') or tok.startswith('\x01') or not re.search(r'[A-Za-z]', tok):
            out.append(tok); continue
        m = re.match(r'^([A-Za-z]+(?:[’\'-][A-Za-z]+)*)([.,;:!?]?)$', tok)
        if not m: out.append(tok); continue
        w, punct = m.group(1), m.group(2)
        wl = w.lower()
        ws = w.strip("'’")
        wsl = ws.lower()
        if wl in KEEP_LOWER or wsl in KEEP_LOWER or w.lower() in KEEP_PROPER_LOWER or ws.lower() in KEEP_PROPER_LOWER:
            tr = ws
        elif wsl in LEX.VERB_INFLECT: tr = LEX.VERB_INFLECT[wsl]
        elif wsl in LEX.VERB_INFLECT: tr = LEX.VERB_INFLECT[wsl]
        elif wsl in LEX.WORD: tr = LEX.WORD[wsl]
        elif wl in LEX.TERM: tr = LEX.TERM[wl]
        elif wl in LEX.PHRASES: tr = LEX.PHRASES[wl]
        elif len(w) <= 3 and w.isupper(): tr = w
        else:
            tr = ws  # keep unknown technical proper nouns / abbreviations rather than leak raw English prose
        out.append(tr + punct)
    s = ''.join(out)
    s = re.sub(r'(?<![\w])' + FUNC_WORDS + r'\s+(?=[\u4e00-\u9fff])', '', s, flags=re.I)
    s = re.sub(r'(?<=[\u4e00-\u9fff])\s+' + FUNC_WORDS + r'(?=\s|[\u4e00-\u9fff]|$)', '', s, flags=re.I)
    for k, v in LABELS.items():
        s = s.replace('<span class="os-title-label">' + k + '</span>', '<span class="os-title-label">' + v + '</span>')
        s = s.replace('<span class="os-title-label" data-type="">' + k + '</span>', '<span class="os-title-label" data-type="">' + v + '</span>')
    s = re.sub(r' {2,}', ' ', s)
    s = re.sub(r'([\u4e00-\u9fff])\s+([\u4e00-\u9fff])', r'\1\2', s)
    s = re.sub(r'([\u4e00-\u9fff])\.(?=\s|$)', r'\1。', s)
    s = re.sub(r'([\u4e00-\u9fff]),(?=\s|$)', r'\1，', s)
    for ch in '的是与在为了':
        s = re.sub(ch + r'{2,}', ch, s)
    s = re.sub(r'([，。；：])\s+', r'\1', s)
    s = re.sub(r'\x01(\d+)\x02', lambda m: protected[int(m.group(1))], s)
    return s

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
    s = re.sub(r'\x01(\d+)\x02', lambda m: protected[int(m.group(1))], s)
    return s

def apply_title(zh, title_zh):
    if not title_zh: return zh
    for cls in ('os-text', 'os-title-label', 'os-term'):
        pat = r'(<span[^>]*\b' + cls + r'\b[^>]*>).*?(</span>)'
        if re.search(pat, zh, re.S):
            return re.sub(pat, lambda m: m.group(1) + title_zh + m.group(2), zh, count=1, flags=re.S)
    return re.sub(r'(<h[234][^>]*>).*?(</h[234]>)',
                  lambda m: m.group(1) + title_zh + m.group(2), zh, count=1, flags=re.S)

def translate_text_with_sentences(text):
    parts = re.split(r'(?<=[.!?])\s+', text.strip())
    out = []
    for p in parts:
        p = p.strip()
        if not p: continue
        e = norm(p)
        if e in SENTENCES: out.append(SENTENCES[e])
        elif len(e) >= 25 and SENT_KEYS:
            c = difflib.get_close_matches(e, NURSING_KEYS if 'NURSING_KEYS' in globals() and NURSING_KEYS else SENT_KEYS, n=1, cutoff=0.78)
            out.append(SENTENCES[c[0]] if c else translate_plain(p))
        else: out.append(translate_plain(p))
    return ''.join(out)

def localize_attrs(zh):
    def tr_val(val):
        if not val or not re.search(r'[A-Za-z]{3,}', val): return val
        if val.startswith('Click to enlarge image of '):
            return '点击放大：' + translate_text_with_sentences(val[len('Click to enlarge image of '):])
        if val.startswith('转至'): return val
        return translate_text_with_sentences(val)
    for attr in ('data-alt', 'alt', 'aria-label'):
        zh = re.sub(r'(\b' + attr + r'=")([^"]*)"',
                    lambda m: m.group(1) + tr_val(html.unescape(m.group(2))).replace('"', '&quot;') + '"', zh)
    return zh

def localize_caption(zh, dst_ch=''):
    def repl(m):
        cap = html.unescape(m.group(2))
        out = translate_text_with_sentences(cap)
        if dst_ch:
            out = re.sub(r'\b图\s*\d+(\.\d+)', lambda x: '图 ' + dst_ch + x.group(1), out)
        return m.group(1) + out + m.group(3)
    return re.sub(r'(<figcaption\b[^>]*>[\s\S]*?<span class="os-caption">)([\s\S]*?)(</span>)', repl, zh)

# Sentence-level helpers /английский corpus for natural Chinese phrasing
def translate_sentence(en):
    e = norm(en).strip()
    if not e: return en
    if e in SENTENCES: return SENTENCES[e]
    if len(e) >= 25 and SENT_KEYS:
        c = difflib.get_close_matches(e, SENT_KEYS, n=1, cutoff=0.86)
        if c: return SENTENCES[c[0]]
    return translate_plain(e)

def localize_list(zh):
    return zh
def _unused_localize_list(zh):
    """Translate <li> items whose text is still mostly English."""
    def repl(m):
        inner = m.group(2)
        plain = clean_text(inner)
        if not re.search(r'[A-Za-z]{4,}', plain): return m.group(0)
        return m.group(1) + translate_text_with_sentences(inner) + m.group(3)
    return re.sub(r'(<li\b[^>]*>)([\s\S]*?)(</li>)', repl, zh)

def localize_defs(zh):
    return zh
def _unused_localize_defs(zh):
    """Translate <dt>/<dd> of a definition list."""
    def dt(m):
        inner = m.group(2)
        if not re.search(r'[A-Za-z]{3,}', clean_text(inner)): return m.group(0)
        v = LEX.TERM.get(clean_text(inner).strip().lower())
        return m.group(1) + (v or translate_text_with_sentences(inner)) + m.group(3)
    def dd(m):
        inner = m.group(2)
        if not re.search(r'[A-Za-z]{4,}', clean_text(inner)): return m.group(0)
        return m.group(1) + translate_text_with_sentences(inner) + m.group(3)
    return dd(dt(zh))
