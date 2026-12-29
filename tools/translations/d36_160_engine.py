# -*- coding: utf-8 -*-
"""D36-160: structure-preserving English -> Chinese HTML translator for chemistry-atoms-first-2e."""
import re, html, sys
sys.path.insert(0, 'tools/translations')
import d36_160_lex as LEX

PROTECT = re.compile(r'(<math\b[^>]*>[\s\S]*?</math>|<code\b[^>]*>[\s\S]*?</code>|<script\b[^>]*>[\s\S]*?</script>)')
TOKEN = re.compile(r'(<[^>]+>|&[A-Za-z0-9#]+;|\x01\d+\x02|[A-Za-z]+(?:[’\'-][A-Za-z]+)*[.,;:!?]?|\s+|[^<&\sA-Za-z\x01]+)')
PHRASE_KEYS = sorted({k.strip().lower() for k in LEX.PHRASES if k.strip()}, key=len, reverse=True)
PHRASE_RE = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in PHRASE_KEYS) + r')(?![A-Za-z])')
TERM_KEYS = sorted({k.strip().lower() for k in LEX.TERM if k.strip()}, key=len, reverse=True)
TERM_RE = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in TERM_KEYS) + r')(?![A-Za-z])')
_EXTRA_WORD = {
 'metals':'金属','metal':'金属','elements':'元素','element':'元素','compounds':'化合物','compound':'化合物',
 'groups':'族','group':'族','ions':'离子','ion':'离子','atoms':'原子','atom':'原子','electrons':'电子','electron':'电子',
 'protons':'质子','proton':'质子','neutrons':'中子','neutron':'中子','nuclei':'原子核','nucleus':'原子核',
 'orbitals':'轨道','orbital':'轨道','oxides':'氧化物','oxide':'氧化物','acids':'酸','acid':'酸',
 'bases':'碱','base':'碱','salts':'盐','salt':'盐','hydroxides':'氢氧化物','hydroxide':'氢氧化物',
 'carbonates':'碳酸盐','carbonate':'碳酸盐','halides':'卤化物','halide':'卤化物',
 'complexes':'配合物','complex':'配合物','ligands':'配体','ligand':'配体',
 'hydrocarbons':'烃','hydrocarbon':'烃','bonds':'键','bond':'键','molecules':'分子','molecule':'分子',
 'particles':'粒子','particle':'粒子','substances':'物质','substance':'物质',
 'properties':'性质','property':'性质','structures':'结构','structure':'结构','states':'状态','state':'状态',
 'reactions':'反应','reaction':'反应','oxidation':'氧化','reactivity':'反应活性','forms':'形成','form':'形成',
 'form':'形成','forms':'形成','contain':'含有','contains':'含有','containing':'含有','react':'反应','reacts':'反应',
 'exhibit':'表现','exhibits':'表现','produce':'产生','produces':'产生','produced':'生成的',
 'called':'称为','known':'称为','used':'使用的','use':'用途','uses':'用途','called':'称为',
 'stable':'稳定的','unstable':'不稳定的','radioactive':'放射性的','nuclear':'核的','covalent':'共价的',
 'ionic':'离子的','organic':'有机的','inorganic':'无机的','alkali':'碱','alkaline':'碱土',
 'representative':'主族的','transition':'过渡的','outer':'外层的','outermost':'最外层的',
 'common':'常见的','typical':'典型的','variety':'多种多样','wide':'广泛的','many':'许多',
 'some':'一些','most':'大多数','all':'所有','other':'其他','another':'另一','two':'两个','one':'一个',
 'first':'第一','second':'第二','third':'第三','only':'仅','more':'更','less':'较','very':'很',
 'readily':'容易地','easily':'容易地','usually':'通常','generally':'一般','often':'常常',
 'typically':'典型地','strongly':'强地','weakly':'弱地','highly':'高度地',
 'because':'因为','although':'尽管','which':'其','that':'其','where':'其中','while':'而',
 'than':'比','into':'成为','during':'在……期间','including':'包括','such':'这样的',
 'electron':'电子','electronegative':'电负性强的','positive':'正的','negative':'负的',
 'charge':'电荷','charged':'带电的','size':'尺寸','radius':'半径','energy':'能','number':'数',
 'mass':'质量','shell':'电子层','level':'能级','type':'类型','kind':'种类','example':'例',
 'following':'下列','above':'上述','below':'下述','main':'主要的','major':'主要的',
 'based':'基于','depend':'取决于','depends':'取决于','determine':'确定','describe':'描述',
 'energy':'能','radiation':'辐射','decay':'衰变','half':'半','life':'寿命','bonded':'键合的',
 'attached':'连接的','containing':'含有','derived':'衍生的','resulting':'所得的',
 'periodicity':'周期性','halogens':'卤素','noble':'稀有的','nonmetal':'非金属','nonmetals':'非金属',
 'metalloids':'类金属','metalloid':'类金属','semiconductors':'半导体','semiconductor':'半导体',
 'reactive':'活泼的','inert':'惰性的','acidic':'酸性的','basic':'碱性的','alkaline':'碱性的',
 'soluble':'可溶的','insoluble':'不溶的','gaseous':'气态的','solid':'固体','liquid':'液体','gas':'气体',
 'aqueous':'水溶液的','atoms':'原子','moles':'摩尔','mole':'摩尔','molar':'摩尔的','valent':'价的',
 'carbonyl':'羰基','carboxyl':'羧基','hydroxyl':'羟基','functional':'官能的','attached':'连接的',
 'unpaired':'未成对的','paired':'成对的','spin':'自旋','field':'场','splitting':'分裂','color':'颜色',
 'absorbed':'吸收的','emitted':'发射的','exposure':'照射','dose':'剂量','effect':'效应','effects':'效应',
 'damage':'损伤','cell':'细胞','cells':'细胞','tissue':'组织','body':'机体','health':'健康',
 'reaction':'反应','product':'产物','products':'产物','reactants':'反应物','reactant':'反应物',
 'seconds':'秒','second':'秒','years':'年','year':'年','hours':'小时','minutes':'分',
 'isotopes':'同位素','isotope':'同位素','nuclides':'核素','nuclide':'核素','alpha':'α','beta':'β','gamma':'γ',
}
for _k, _v in _EXTRA_WORD.items(): LEX.WORD.setdefault(_k, _v)
WORD_KEYS = sorted({k.strip().lower() for k in LEX.WORD if k.strip()}, key=len, reverse=True)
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

def _apply_multiword(text):
    keys = sorted({k.strip().lower() for k in LEX.TERM if ' ' in k.strip() or '-' in k.strip()}, key=len, reverse=True)
    if not keys: return text
    pat = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in keys) + r')(?![A-Za-z])')
    return pat.sub(lambda m: LEX.TERM.get(m.group(0).strip().lower()) or LEX.TERM.get(m.group(0).strip()) or m.group(0), text)

def translate_plain(text):
    text = re.sub(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in sorted(LEX.PHRASES, key=len, reverse=True) if ' ' in k.strip()) + r')(?![A-Za-z])', lambda m: LEX.PHRASES.get(m.group(0).strip().lower()) or LEX.PHRASES.get(m.group(0).strip()) or m.group(0), text)
    text = _apply_multiword(text)
    out = []
    pos = 0
    for m in PHRASE_RE.finditer(text):
        if m.start() < pos: continue
        out.append(text[pos:m.start()])
        key = m.group(0)
        val = LEX.PHRASES.get(key.lower()) or LEX.PHRASES.get(key) or LEX.PHRASES.get(key.strip().lower())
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
        if (low in KEEP_LOWER or low in KEEP_PROPER_LOWER or low.isdigit()
                or core in LEX.TERM or core.lower() in LEX.TERM): return w
        val = LEX.TERM.get(low) or LEX.TERM.get(core)
        if val is None: return w
        return val + w[len(core):]
    s = TERM_RE.sub(term_repl, s)
    def word_repl(m):
        w = m.group(0)
        core = w.rstrip('.,;:!?')
        low = core.lower()
        if low in KEEP_LOWER or low in KEEP_PROPER_LOWER or low.isdigit(): return w
        val = LEX.WORD.get(low) or LEX.WORD.get(core)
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

# D36-160: full-sentence dictionary translation for blocks not covered by corpus reuse
import difflib as _difflib

def _norm(s):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', html.unescape(s))).strip()

SENTENCES = {}
def load_sentences(pairs):
    """pairs: iterable of (english_sentence, chinese_sentence)"""
    for en, zh in pairs:
        e = _norm(en).strip()
        z = _norm(zh).strip()
        if len(e) >= 15 and z and re.search(r'[\u4e00-\u9fff]', z):
            SENTENCES[_norm(e)] = z
SENT_KEYS = []
def freeze_sentences():
    global SENT_KEYS
    SENT_KEYS = list(SENTENCES.keys())

def translate_sentence(en):
    e = _norm(en).strip()
    if not e: return en
    if e in SENTENCES: return SENTENCES[e]
    if len(e) >= 25 and SENT_KEYS:
        c = _difflib.get_close_matches(e, SENT_KEYS, n=1, cutoff=0.86)
        if c: return SENTENCES[c[0]]
    return translate_plain(e)

def translate_text_phrasewise(text):
    """Phrase-first translation for long unmatched prose segments (better coverage than word-by-word)."""
    out = []
    pos = 0
    for m in PHRASE_RE.finditer(text):
        if m.start() < pos: continue
        out.append(translate_plain(text[pos:m.start()]))
        key = m.group(0)
        val = LEX.PHRASES.get(key.lower()) or LEX.PHRASES.get(key) or LEX.PHRASES.get(key.strip().lower())
        out.append(val if val is not None else translate_plain(key))
        pos = m.end()
    out.append(translate_plain(text[pos:]))
    s = ''.join(out)
    s = re.sub(r'(?<![\w])' + FUNC_WORDS + r'\s+(?=[\u4e00-\u9fff])', '', s, flags=re.I)
    s = re.sub(r'(?<=[\u4e00-\u9fff])\s+' + FUNC_WORDS + r'(?=\s|[\u4e00-\u9fff]|$)', '', s, flags=re.I)
    s = re.sub(r'([\u4e00-\u9fff])\s+([\u4e00-\u9fff])', r'\1\2', s)
    s = re.sub(r'([\u4e00-\u9fff])\. (?=\s|$)', r'\1。', s)
    return s

def translate_text_with_sentences(text):
    """Translate an English string sentence by sentence, preserving punctuation."""
    parts = re.split(r'(?<=[.!?])\s+', text.strip())
    out = []
    for p in parts:
        p = p.strip()
        if not p: continue
        e = _norm(p)
        if e in SENTENCES:
            out.append(SENTENCES[e])
        elif len(e) >= 25 and SENT_KEYS:
            c = _difflib.get_close_matches(e, SENT_KEYS, n=1, cutoff=0.82)
            if c: out.append(SENTENCES[c[0]])
            else: out.append(translate_text_phrasewise(p) if len(e) > 60 else translate_sentence(e))
        else:
            out.append(translate_text_phrasewise(p) if len(e) > 60 else translate_sentence(e))
    return ''.join(out)

def localize_attrs(zh):
    """Translate figure caption / alt / aria-label strings inside a translated HTML block."""
    def tr_val(val):
        if not val or not re.search(r'[A-Za-z]{3,}', val): return val
        if val.startswith('Click to enlarge image of '):
            return '点击放大：' + translate_text_with_sentences(val[len('Click to enlarge image of '):])
        return translate_text_with_sentences(val)
    for attr in ('data-alt', 'alt', 'aria-label'):
        zh = re.sub(r'(\b' + attr + r'=")([^"]*)"',
                    lambda m: m.group(1) + tr_val(html.unescape(m.group(2))).replace('"', '&quot;') + '"', zh)
    return zh

def localize_caption(zh, dst_ch):
    """Replace an untranslated os-caption with sentence translation and renumber figure."""
    def repl(m):
        a, cap, b = m.group(1), m.group(2), m.group(3)
        out = translate_text_with_sentences(html.unescape(cap))
        if dst_ch:
            out = re.sub(r'\b(图|表)\s*\d+(\.\d+)', lambda x: x.group(1) + ' ' + dst_ch + x.group(2), out)
        return a + out + b
    return re.sub(r'(<figcaption\b[^>]*>[\s\S]*?<span class="os-caption">)([\s\S]*?)(</span>)', repl, zh)
