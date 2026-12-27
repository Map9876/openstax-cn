# -*- coding: utf-8 -*-
"""D36-105 HTML-preserving Chinese translation engine (biology-ap-courses 7.5-10.5)."""
import re, html as H
from d36_100_lex import WORDS as BASE_WORDS
from d36_100_grammar import apply_sentence, polish, PRE
from d36_100_post import preprocess, postprocess
from d36_104_headings import HEADINGS as H104, LABELS as L104
from d36_104_terms import TERMS as T104
from d36_104_dict import WORDS as W104, TERMS2
from d36_104_extra import PHRASE
from d36_104_patch import PROPER, MULTI, FIX, FIX2, ALL_PHRASE, PHRASE_KEY
from d36_104_post import polish_sentence, clean_sentence, structural_rewrite, grammar_rewrite, full_rewrite, PATCH_SENT
from d36_104_extra import PHRASE_RE
from d36_105_headings import HEADINGS, LABELS
from d36_105_terms import TERMS
from d36_105_lex import LEX
import d36_105_post as P
from d36_104_post import PATCH_RULES

URL_RE = re.compile(r'https?://|www\.|\.(org|com|edu|net|gov|pdf|html|ly)(/|$)', re.I)
SUP_SUB = {'sup','sub'}
SKIP_TAGS = {'math','semantics','mrow','mi','mn','mo','msup','msub','mfrac',
             'msqrt','mroot','mtable','mtr','mtd','mfenced','mtext','annotation',
             'annotation-xml','svg','path','script','style'}

PROTECT = {
 'ATP':'ATP','ADP':'ADP','AMP':'AMP','NADH':'NADH','NAD+':'NAD⁺','FADH2':'FADH₂',
 'FAD':'FAD','NADPH':'NADPH','CoA':'辅酶 A','CO2':'CO₂','O2':'O₂','H2O':'H₂O',
 'Pi':'Pi','P i':'Pi','DNA':'DNA','RNA':'RNA','mRNA':'mRNA','tRNA':'tRNA',
 'pH':'pH','Na+':'Na⁺','K+':'K⁺','H+':'H⁺','Ca2+':'Ca²⁺','Cl-':'Cl⁻',
 'AP':'AP®','APLO':'APLO','GTP':'GTP','GDP':'GDP','DNP':'DNP',
 'ATPase':'ATP 酶','NAD':'NAD⁺','NADP':'NADP⁺','UV':'UV','I':'I',
 'II':'II','III':'III','IV':'IV','Q':'Q','V':'V','cAMP':'cAMP','IP3':'IP₃',
 'DAG':'DAG','RuBP':'RuBP','G3P':'G3P','PGA':'PGA','CAM':'CAM','C3':'C3','C4':'C4',
 'FtsZ':'FtsZ','FtsA':'FtsA','MinC':'MinC','MinD':'MinD','MinE':'MinE',
 'CDK':'CDK','CDKs':'CDK','RTK':'RTK','RTKs':'RTK','EGF':'EGF','EGFR':'EGFR',
 'MAPK':'MAPK','ERK':'ERK','MEK':'MEK','Ras':'Ras','Raf':'Raf',
 'p53':'p53','Rb':'Rb','p21':'p21','p27':'p27','PCNA':'PCNA',
 'PDGF':'PDGF','BRCA':'BRCA','Her2':'Her2','HER2':'HER2','PSI':'光系统 I',
 'PSII':'光系统 II','PS I':'光系统 I','PS II':'光系统 II','P680':'P680','P700':'P700',
 'RuBisCO':'RuBisCO','PFK':'磷酸果糖激酶','G1':'G₁','G2':'G₂','G0':'G₀',
}
for _k, _v in list(PROTECT.items()):
    if _k.upper() != _k: PROTECT[_k.upper()] = _v

ALL = {}
for _d in (BASE_WORDS, W104, T104, TERMS2, H104, HEADINGS, TERMS, PHRASE, MULTI, PROPER):
    ALL.update(_d)
ALL.update(PROTECT)
ALL.update(LEX)

TOK_PHRASE = {}
for k in PHRASE_KEY:
    toks = [w.lower() for w in re.findall(r"[A-Za-z][A-Za-z0-9+₂’'\-]*|[0-9]+", k)]
    if toks: TOK_PHRASE[tuple(toks)] = ALL_PHRASE[k]
# 新增词组
EXTRA_PHRASES = {
 'by the end of this section, you will be able to': '学完本节后，你将能够：',
 'by the end of this chapter, you will be able to': '学完本章后，你将能够：',
 'in this section, you will explore the following question': '在本节中，你将探索以下问题：',
 'in this section, you will explore the following questions': '在本节中，你将探索以下问题：',
 'in this section you will explore the following questions': '在本节中，你将探索以下问题：',
 'information presented and the examples highlighted in the section support concepts': '本节呈现的信息与突出实例支持以下概念',
 'the learning objectives listed in the curriculum framework': '课程框架中列出的学习目标',
 'a learning objective merges required content with one or more of the seven science practices': '学习目标将必学内容与七项科学实践中的一项或多项相结合',
 'as shown in the table': '如表所示',
 'as shown in tables': '如表所示',
 'the ap® biology curriculum framework': 'AP® 生物学课程框架',
 'ap® biology curriculum framework': 'AP® 生物学课程框架',
 'the ap® exam': 'AP® 考试',
 'for the ap® exam': '用于 AP® 考试',
 'teacher support': '教师支持',
 'link to learning': '拓展学习',
 'evolution connection': '演化联系',
 'everyday connection': '生活联系',
 'career connection': '职业联系',
 'visual connection': '视觉联系',
 'science practice connection': '科学实践联系',
 'scientific method connection': '科学方法联系',
 'connection for ap® courses': '与 AP® 课程的联系',
 'the electron transport chain': '电子传递链',
 'the citric acid cycle': '柠檬酸循环',
 'the calvin cycle': '卡尔文循环',
 'the light-dependent reactions': '光依赖反应',
 'the light-dependent reaction': '光依赖反应',
 'the light-independent reactions': '光非依赖反应',
 'the cell cycle': '细胞周期',
 'the cell division': '细胞分裂',
 'the cell membrane': '细胞膜',
 'the plasma membrane': '质膜',
 'the inner mitochondrial membrane': '线粒体内膜',
 'the outer mitochondrial membrane': '线粒体外膜',
 'the mitochondrial matrix': '线粒体基质',
 'the intermembrane space': '膜间隙',
 'the thylakoid membrane': '类囊体膜',
 'the stroma': '基质',
 'the nucleus': '细胞核',
 'the cytoplasm': '细胞质',
 'the cytosol': '细胞质基质',
 'the chloroplast': '叶绿体',
 'the mitochondrion': '线粒体',
 'the mitochondria': '线粒体',
 'the concentration gradient': '浓度梯度',
 'the electrochemical gradient': '电化学梯度',
 'the proton gradient': '质子梯度',
 'the cell wall': '细胞壁',
 'the extracellular matrix': '细胞外基质',
 'the cytoskeleton': '细胞骨架',
 'the spindle': '纺锤体',
 'the mitotic spindle': '有丝分裂纺锤体',
 'the nuclear envelope': '核膜',
 'the plasma membrane of the target cell': '靶细胞的质膜',
 'the target cell': '靶细胞',
 'the signal molecule': '信号分子',
 'the signal transduction pathway': '信号转导通路',
 'the receptor': '受体',
 'the ligand': '配体',
 'the enzyme': '酶',
 'the substrate': '底物',
 'the molecule': '分子',
 'the protein': '蛋白质',
 'the reaction': '反应',
 'the energy': '能量',
 'the cell': '细胞',
 'the solution': '溶液',
 'the environment': '环境',
 'the membrane': '膜',
 'the organism': '生物体',
 'the sun': '太阳',
 'sunlight': '阳光',
 'solar energy': '太阳能',
 'free energy': '自由能',
 'carbon dioxide': '二氧化碳',
 'oxygen gas': '氧气',
 'water molecules': '水分子',
 'glucose molecules': '葡萄糖分子',
 'phosphorylation': '磷酸化',
 'dephosphorylation': '去磷酸化',
 'signal transduction': '信号转导',
 'cell signaling': '细胞信号传导',
 'cell communication': '细胞通讯',
 'gene expression': '基因表达',
 'programmed cell death': '程序性细胞死亡',
 'quorum sensing': '群体感应',
 'binary fission': '二分裂',
 'cell division': '细胞分裂',
 'cell cycle': '细胞周期',
 'interphase': '分裂间期',
 'mitotic phase': '有丝分裂期',
 'cytokinesis': '胞质分裂',
 'photosynthesis': '光合作用',
 'cellular respiration': '细胞呼吸',
 'fermentation': '发酵',
 'aerobic respiration': '需氧呼吸',
 'anaerobic cellular respiration': '厌氧细胞呼吸',
 'alcohol fermentation': '酒精发酵',
 'lactic acid fermentation': '乳酸发酵',
 'the calvin cycle': '卡尔文循环',
 'the photosynthesis': '光合作用',
 'the fermentation': '发酵',
 'the respiration': '呼吸作用',
 'the signal': '信号',
 'the response': '应答',
 'the cell growth': '细胞生长',
 'the cell death': '细胞死亡',
 'the checkpoints': '检查点',
 'regulator molecules': '调控分子',
 'growth factors': '生长因子',
 'second messengers': '第二信使',
 'cyclin-dependent kinases': '细胞周期蛋白依赖性激酶',
 'tumor suppressor genes': '抑癌基因',
 'proto-oncogenes': '原癌基因',
}
for k, v in EXTRA_PHRASES.items():
    toks = [w.lower() for w in re.findall(r"[A-Za-z][A-Za-z0-9+₂’'\-]*|[0-9]+", k)]
    if toks: TOK_PHRASE[tuple(toks)] = v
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
            out.append(best[0]); i += best[1]; continue
        out.append(toks[i]); i += 1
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
                    best = key; break
            if best:
                out.append(ALL[best]); i += len(best); continue
            j = i + 1
            while j < n and (s[j].isalnum() or s[j] in "’'-+₂"): j += 1
            w = s[i:j]
            out.append(ALL.get(w, ALL.get(w.lower(), ALL.get(w.capitalize(), w))))
            i = j; continue
        out.append(c); i += 1
    return ''.join(out)

TEXT_FIX = [
 (r'\bAP®®\b', 'AP®'), (r'\bAP ®\b', 'AP®'), (r'AP®Courses', 'AP® 课程'),
 (r'NAD⁺\+', 'NAD⁺'), (r'NADP⁺\+', 'NADP⁺'),
 (r'2\.\.2', '2.A.2'), (r'表与二 columns', '表含两列'),
 (r'\bthe\s+', ''), (r'\ba\s+', ''), (r'\ban\s+', ''),
 (r'在此节，', '在本节中，'), (r'在此节', '在本节中'),
 (r'由于所示在表', '如表所示'), (r'由于所示在中 tables', '如表所示'),
 (r'由于所示在 tables', '如表所示'),
 (r'由于曾是此前 stated', '如前所述'), (r'如前 stated', '如前所述'),
 (r'由于我们 learned', '如我们所知'), (r'由于我们 explored', '如我们所探讨的'),
 (r'由于我们将探索', '我们将在后续章节探讨'),
 (r'由于与人们', '与人类一样'),
 (r'低于需氧的 conditions', '在有氧条件下'),
 (r'低于无氧的 conditions', '在无氧条件下'),
 (r'在无氧 conditions', '在无氧条件下'),
 (r'在有氧 conditions', '在有氧条件下'),
 (r'oxygen 是 not 现存', '没有氧气'),
 (r'氧不是现存的', '没有氧气'),
 (r'氧是不可获得的', '没有氧气'),
 (r'……是什么根本的差异在之间', '……有何根本区别'),
 (r'……是什么 relevance 的', '……与……有何关联'),
 (r'……如何植物吸收能量从阳光', '植物如何吸收阳光中的能量'),
 (r'……如何', '……如何'),
 (r'……是什么', '……是什么'),
 (r'……有哪些', '……有哪些'),
 (r'当……时', '当……时'),
]

def tr_text(s, skip_math=False):
    if not s or not s.strip(): return s
    if URL_RE.search(s) or skip_math or not re.search(r'[A-Za-z]{2}', s): return s
    if re.fullmatch(r"[\d.,+\-–±/()%²₃⁺⁻\s]{1,90}", s): return s
    lead = s[:len(s)-len(s.lstrip())]
    tail = s[len(s.rstrip()):]
    core = P.apply_sentences(s.strip())
    core = P.pre_patch(core)
    core = full_rewrite(core)
    for pat, rep in PATCH_RULES:
        core = re.sub(pat, rep, core, flags=re.I)
    t = polish_sentence(core)
    t = structural_rewrite(t)
    lp = PHRASE_RE.search(t)
    if lp and lp.start() == 0:
        t = PHRASE[lp.group(0).lower()] + t[lp.end():]
    t = apply_sentence(t)
    t = preprocess(t)
    for pat, rep in PRE:
        t = re.sub(pat, rep, t, count=1, flags=re.I)
    z = P.apply_sentences(t)
    z = match_phrase(z)
    z = match_tokens(z)
    z = match_phrase(z)
    z = polish(z)
    z = postprocess(z)
    for pat, rep in FIX: z = re.sub(pat, rep, z)
    for pat, rep in FIX2: z = re.sub(pat, rep, z, flags=re.I)
    for pat, rep in TEXT_FIX: z = re.sub(pat, rep, z, flags=re.I)
    z = clean_sentence(z).replace('AP®®', 'AP®').replace('AP ®', 'AP®')
    z = re.sub(r'(?<=[\u4e00-\u9fff]) +(?=[\u4e00-\u9fff])', '', z)
    z = re.sub(r' +([，。；：、！？])', r'\1', z)
    z = re.sub(r'([，。；：、！？]) +', r'\1', z)
    return lead + z + tail

def tr_attr_val(v):
    if not v or URL_RE.search(v) or not re.search(r'[A-Za-z]{2}', v): return v
    z = tr_text(v)
    return H.escape(z[:600], quote=True)

def tr_html(h):
    parts = re.split(r'(<[^>]+>)', h)
    out, math_depth = [], 0
    for p in parts:
        if not p: continue
        if p.startswith('<'):
            m = re.match(r'^<\s*/?\s*([a-zA-Z0-9-]+)', p)
            tag = m.group(1).lower() if m else ''
            if tag in SUP_SUB:
                p = re.sub(r'>([^<]*)<', '>\1<', p)
                out.append(p); continue
            if tag in SKIP_TAGS:
                if p.startswith('</'): math_depth = max(0, math_depth - 1)
                elif not p.endswith('/>'): math_depth += 1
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
    t = clean(en).replace('\xa0', ' ').replace('&nbsp;', ' ')
    tm = re.sub(r'\s+', ' ', t).strip()
    if tm in HEADINGS: return HEADINGS[tm]
    if tm in LABELS: return LABELS[tm]
    m = re.match(r'^(\d+(?:\.\d+)?)\s+([\s\S]+)$', tm)
    if m:
        num, rest = m.group(1), m.group(2).strip()
        if rest in HEADINGS: return num + ' ' + HEADINGS[rest]
        if rest in TERMS: return num + ' ' + TERMS[rest]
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
    if not m: return tr_html(en)
    inner = m.group(2)
    if 'os-title-label' in inner or 'os-subtitle-label' in inner:
        return re.sub(r'(<span class="os-(?:title|subtitle)-label">)([^<]*)(</span>)',
                      lambda x: x.group(1) + tr_label(x.group(2)) + x.group(3), m.group(1) + inner + m.group(3))
    if '<span class="os-number">' in inner or 'os-text' in inner:
        num = re.search(r'<span class="os-number">([\s\S]*?)</span>', inner)
        div = re.search(r'<span class="os-divider">([\s\S]*?)</span>', inner)
        head = m.group(1)
        if num: head += '<span class="os-number">' + num.group(1) + '</span>'
        if div: head += '<span class="os-divider">' + div.group(1) + '</span>'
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
