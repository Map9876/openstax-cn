# -*- coding: utf-8 -*-
"""D36-158: structure-preserving English -> Chinese HTML translator for chemistry-atoms-first-2e."""
import re, html, sys
sys.path.insert(0, 'tools/translations')
import d36_158_lex as LEX

PROTECT = re.compile(r'(<math\b[^>]*>[\s\S]*?</math>|<code\b[^>]*>[\s\S]*?</code>|<script\b[^>]*>[\s\S]*?</script>)')
TOKEN = re.compile(r'(<[^>]+>|&[A-Za-z0-9#]+;|\x01\d+\x02|[A-Za-z]+(?:[’\'-][A-Za-z]+)*[.,;:!?]?|\s+|[^<&\sA-Za-z\x01]+)')
PHRASE_KEYS = sorted((k for k in LEX.PHRASES if k.strip()), key=len, reverse=True)
PHRASE_RE = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in PHRASE_KEYS) + r')(?![A-Za-z])')
TERM_KEYS = sorted(LEX.TERM, key=len, reverse=True)
TERM_RE = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in TERM_KEYS) + r')(?![A-Za-z])')
WORD_KEYS = sorted(LEX.WORD, key=len, reverse=True)
WORD_RE = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in WORD_KEYS) + r')(?![A-Za-z])')

KEEP = set('''x y z t r s u v w a b c d e f g h i j k l m n p q A B C D E F G H I J K L M N O P Q R S T U V W X Y Z
dx dy dz dt dr ds dA dV du dv df dG dH dS dE dT dP dQ Kc Kp Ka Kb Ksp Kw Qc Qp Qsp
pH pOH pKa pKb pKw IC UTC CAS PDF OER mol atm L mL g kg kJ J K C F Hz
sin cos tan ln log exp lim max min delta Delta alpha beta gamma theta lambda mu sigma pi'''.split())
KEEP_LOWER = {k.lower() for k in KEEP}
KEEP_PROPER = set('''OpenStax Rice MIT UCLA CC BY NC SA OER Commons Flickr Wikimedia USFWS
Le Chatelier Châtelier Brønsted Bronsted Lowry Gibbs Clausius Boltzmann Arrhenius Henderson Hasselbalch
Lewis Arrhenius Hess Boyle Charles Avogadro Dalton Raoult Henry Tyndall Ohm Kepler Newton
Phenolphthalein NaOH HCl H2O NaCl KCl NH3 CH3COOH H2SO4 HNO3 CO2 O2 H2 N2
Wikimedia Commons Wikipedia Creative Commons'''.split())
KEEP_PROPER_LOWER = {k.lower() for k in KEEP_PROPER}

FUNC_WORDS = r'(?:a|an|the|of|to|in|on|at|by|for|with|from|as|over|under|above|below|between|along|across|through|into|and|or|is|are|be|been|was|were|that|which|this|these|those|its|their|our|we|it|than|then|do|does|did|not|no|but|if|so|such|can|may|will|would|should|could|has|have|had)'

LABELS = {
 'Figure ': '图 ', 'Figure': '图 ', 'Table ': '表 ', 'Table': '表 ',
 'Definition': '定义', 'Example ': '例 ', 'Example': '例 ',
 'Solution': '解', 'Check Your Learning': '检验你的学习', 'Answer': '答案',
 'Answers': '答案', 'Learning Objectives': '学习目标', 'Key Terms': '关键术语',
 'Key Equations': '关键方程', 'Summary': '本章小结', 'Exercises': '习题',
 'Chapter Outline': '章节大纲', 'Introduction': '引言',
}

def clean_text(h):
    h = re.sub(r'<[^>]+>', ' ', h)
    return re.sub(r'\s+', ' ', html.unescape(h)).strip()

def translate_plain(text):
    out = []
    pos = 0
    for m in PHRASE_RE.finditer(text):
        if m.start() < pos: continue
        out.append(text[pos:m.start()])
        key = m.group(0)
        val = LEX.PHRASES.get(key.lower()) or LEX.PHRASES.get(key)
        if val is None:
            out.append(key); pos = m.end(); continue
        out.append(val); pos = m.end()
    out.append(text[pos:])
    s = ''.join(out)
    # translate technical multiword terms first
    def term_repl(m):
        w = m.group(0)
        core = w.rstrip('.,;:!?')
        low = core.lower()
        if low in KEEP_LOWER or low in KEEP_PROPER_LOWER or low.isdigit(): return w
        val = LEX.TERM.get(low)
        if val is None: return w
        return val + w[len(core):]
    s = TERM_RE.sub(term_repl, s)
    def word_repl(m):
        w = m.group(0)
        core = w.rstrip('.,;:!?')
        low = core.lower()
        if low in KEEP_LOWER or low in KEEP_PROPER_LOWER or low.isdigit(): return w
        val = LEX.WORD.get(low)
        if val is None: return w
        return val + w[len(core):]
    s = WORD_RE.sub(word_repl, s)
    return s

def translate_html(en):
    protected = []
    def stash(m):
        protected.append(m.group(0))
        return f'\x01{len(protected)-1}\x02'
    s = PROTECT.sub(stash, en)
    out = []
    for m in TOKEN.finditer(s):
        tok = m.group(0)
        if tok.startswith('<') or tok.startswith('&') or (tok.startswith('\x01') and tok.endswith('\x02')):
            out.append(tok)
        elif tok.strip() and re.search(r'[A-Za-z]', tok):
            lead = len(tok) - len(tok.lstrip())
            trail = len(tok) - len(tok.rstrip())
            core = tok.strip()
            tail = ''
            if core and core[-1] in '.,;:!?':
                tail = core[-1]; core = core[:-1]
            tr = translate_plain(core)
            out.append(' ' * lead + tr + tail + ' ' * trail)
        else:
            out.append(tok)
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

def apply_title(zh, title_zh):
    if not title_zh: return zh
    if '<span class="os-text">' in zh:
        return re.sub(r'(<span[^>]*\bos-text\b[^>]*>).*?(</span>)',
                      lambda m: m.group(1) + title_zh + m.group(2), zh, count=1, flags=re.S)
    if '<span class="os-title-label">' in zh:
        return re.sub(r'(<span[^>]*\bos-title-label\b[^>]*>).*?(</span>)',
                      lambda m: m.group(1) + title_zh + m.group(2), zh, count=1, flags=re.S)
    if '<span class="os-term">' in zh:
        return re.sub(r'(<span[^>]*\bos-term\b[^>]*>).*?(</span>)',
                      lambda m: m.group(1) + title_zh + m.group(2), zh, count=1, flags=re.S)
    return re.sub(r'(<h[234][^>]*>).*?(</h[234]>)',
                  lambda m: m.group(1) + title_zh + m.group(2), zh, count=1, flags=re.S)
