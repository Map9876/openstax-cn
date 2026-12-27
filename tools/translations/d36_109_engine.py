# -*- coding: utf-8 -*-
"""D36-109 HTML-preserving Chinese translation engine (biology-ap-courses 20.3–23.5)."""
import re, html as H
from d36_100_lex import WORDS as BASE_WORDS
from d36_100_grammar import apply_sentence, polish, PRE
from d36_100_post import preprocess, postprocess
from d36_104_headings import HEADINGS as H104, LABELS as L104
from d36_104_terms import TERMS as T104
from d36_104_dict import WORDS as W104, TERMS2
from d36_104_extra import PHRASE as P104
from d36_104_patch import PROPER, MULTI, FIX as F104, FIX2 as F2_104, ALL_PHRASE, PHRASE_KEY
from d36_104_post import polish_sentence, clean_sentence, structural_rewrite, full_rewrite, PATCH_RULES
from d36_104_extra import PHRASE_RE
from d36_105_headings import HEADINGS as H105, LABELS as L105
from d36_105_terms import TERMS as T105
from d36_105_lex import LEX as LEX105
from d36_105_polish import KEEP as KEEP105
from d36_109_headings import HEADINGS, LABELS
from d36_109_terms import TERMS
from d36_109_lex import LEX
from d36_109_terms2 import TERMS2
from d36_109_questions import QUESTIONS
from d36_109_phrases import PHRASES
import d36_109_post as P
from d36_105_post import apply_sentences as _apply_sentences

URL_RE = re.compile(r'https?://|www\.|\.(org|com|edu|net|gov|pdf|html|ly)(/|$)', re.I)
SUP_SUB = {'sup','sub'}
SKIP_TAGS = {'math','semantics','mrow','mi','mn','mo','msup','msub','mfrac',
             'msqrt','mroot','mtable','mtr','mtd','mfenced','mtext','annotation',
             'annotation-xml','svg','path','script','style'}

PROTECT = {
 'ATP':'ATP','ADP':'ADP','AMP':'AMP','NADH':'NADH','NAD+':'NAD⁺','FADH2':'FADH₂',
 'FAD':'FAD','NADPH':'NADPH','CoA':'辅酶 A','CO2':'CO₂','O2':'O₂','H2O':'H₂O',
 'Pi':'Pi','DNA':'DNA','RNA':'RNA','mRNA':'mRNA','tRNA':'tRNA','rRNA':'rRNA',
 'pH':'pH','Na+':'Na⁺','K+':'K⁺','H+':'H⁺','Ca2+':'Ca²⁺','Cl-':'Cl⁻',
 'AP':'AP®','APLO':'APLO','GTP':'GTP','GDP':'GDP','UV':'UV','I':'I','II':'II',
 'III':'III','IV':'IV','V':'V','VI':'VI','VII':'VII','Q':'Q','cAMP':'cAMP',
 'ATPase':'ATP 酶','NAD':'NAD⁺','NADP':'NADP⁺','HIV':'HIV','AIDS':'AIDS',
 'DNA':'DNA','dsDNA':'dsDNA','ssDNA':'ssDNA','dsRNA':'dsRNA','ssRNA':'ssRNA',
 'AZT':'AZT','MRSA':'MRSA','CA-MRSA':'CA-MRSA','HGT':'HGT','GTA':'GTA',
 'VBNC':'VBNC','BSE':'BSE','CJD':'CJD','vCJD':'vCJD','TMV':'TMV','HPV':'HPV',
 'HSV':'HSV','CD4':'CD4','PCR':'PCR','HAART':'HAART','CDC':'CDC','NASA':'NASA',
 'USGS':'USGS','MPa':'MPa','N2':'N₂','N2O':'N₂O','NH3':'NH₃','NH4':'NH₄⁺',
 'PrP':'PrP','S-layer':'S 层','O157':'O157','IGF-1':'IGF-1','XCT':'XCT',
 'SD':'SD','LDH-A':'LDH-A','P1':'P1','P2':'P2','P3':'P3',
 'I':'I','II':'II','III':'III','IV':'IV','V':'V','VI':'VI','VII':'VII',
}
for _k, _v in list(PROTECT.items()):
    if _k.upper() != _k: PROTECT[_k.upper()] = _v

ALL = {}
for _d in (BASE_WORDS, W104, T104, TERMS2, H104, H105, T105, LEX105,
           HEADINGS, TERMS, TERMS2, LEX, P104, PHRASES, MULTI, PROPER):
    ALL.update(_d)
ALL.update(PROTECT)
ALL.update(KEEP105 and {} or {})
ALL.update({k: k for k in KEEP105 if k not in ALL})

TOK_PHRASE = {}
for k in PHRASE_KEY:
    toks = [w.lower() for w in re.findall(r"[A-Za-z][A-Za-z0-9+₂’'\-]*|[0-9]+", k)]
    if toks: TOK_PHRASE[tuple(toks)] = ALL_PHRASE[k]
for k, v in PHRASES.items():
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
 (r'在此节，', '在本节中，'), (r'在此节', '在本节中'),
 (r'由于所示在表', '如表所示'), (r'由于所示在中 tables', '如表所示'),
 (r'由于所示在 tables', '如表所示'),
 (r'由于曾是此前 stated', '如前所述'), (r'如前 stated', '如前所述'),
 (r'由于我们 learned', '如我们所知'), (r'由于我们 explored', '如我们所探讨的'),
 (r'低于需氧的 conditions', '在有氧条件下'), (r'低于无氧的 conditions', '在无氧条件下'),
 (r'在无氧 conditions', '在无氧条件下'), (r'在有氧 conditions', '在有氧条件下'),
 (r'oxygen 是 not 现存', '没有氧气'), (r'氧不是现存的', '没有氧气'),
 (r'氧是不可获得的', '没有氧气'),
 (r'……是什么根本的差异在之间', '……有何根本区别'),
 (r'……是什么 relevance 的', '……与……有何关联'),
 (r'……如何植物吸收能量从阳光', '植物如何吸收阳光中的能量'),
]

def tr_text(s, skip_math=False):
    if not s or not s.strip(): return s
    if URL_RE.search(s) or skip_math or not re.search(r'[A-Za-z]{2}', s): return s
    if re.fullmatch(r"[\d.,+\-–±/()%²₃⁺⁻\s]{1,90}", s): return s
    lead = s[:len(s)-len(s.lstrip())]
    tail = s[len(s.rstrip()):]
    core = _apply_sentences(s.strip())
    core = full_rewrite(core)
    for pat, rep in PATCH_RULES:
        core = re.sub(pat, rep, core, flags=re.I)
    t = polish_sentence(core)
    t = structural_rewrite(t)
    lp = PHRASE_RE.search(t)
    if lp and lp.start() == 0:
        t = P104[lp.group(0).lower()] + t[lp.end():]
    t = apply_sentence(t)
    t = preprocess(t)
    for pat, rep in PRE:
        t = re.sub(pat, rep, t, count=1, flags=re.I)
    z = _apply_sentences(t)
    z = match_phrase(z)
    z = match_tokens(z)
    z = match_phrase(z)
    z = polish(z)
    z = postprocess(z)
    for pat, rep in F104: z = re.sub(pat, rep, z)
    for pat, rep in F2_104: z = re.sub(pat, rep, z, flags=re.I)
    for pat, rep in TEXT_FIX: z = re.sub(pat, rep, z, flags=re.I)
    for a, b in POST_FIX:
        if a != b: z = z.replace(a, b)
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
    t = label.strip().replace('\xa0', ' ').replace('&nbsp;', ' ')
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

# ---- D36-109 后处理：清理常见逐词硬译残留、修复中文语序 ----
POST_FIX = [
 ('……是什么', '……是什么'), ('……有哪些', '……有哪些'), ('……如何', '……如何'),
 ('……与……有何区别', '……与……有何区别'), ('……与……之间的关系', '……与……之间的关系'),
 ('……有何根本区别', '……有何根本区别'),
 ('水平地', '水平'), ('垂直地', '垂直'),
 ('在……之中', '在……之中'), ('在……之间', '在……之间'),
 ('具有揭示的', '揭示了'), ('具有引起的', '引起了'), ('具有造成的', '造成了'),
 ('具有导致的', '导致了'), ('具有显示的', '显示了'), ('具有提出的', '提出了'),
 ('具有发现的', '发现了'), ('具有产生的', '产生了'), ('具有定义的', '定义了'),
 ('具有成为的', '已成为'), ('具有曾是的', '曾是'),
 ('具有', '具有'),
 ('曾是有的', '曾有'), ('曾是有序的', '曾按……归类'),
 ('是有序的进入', '被归入'), ('有序的进入', '归入'),
 ('去通过其自身的', '经历了其自身的'),
 ('做功至', '致力于'), ('使能够它们至', '使它们能够'),
 ('至制造', '以建立'), ('至图谱', '以绘制'), ('至说明', '以阐明'),
 ('至指出', '以鉴定'), ('至确定', '以确定'), ('至组织', '以组织'),
 ('至修复', '以修复'), ('至形成', '以形成'), ('至构建', '以构建'),
 ('第一使用的通过', '最早由'), ('使用的通过', '由……使用的'),
 ('大多数常见的模型使用的如今', '当今最常用的模型'),
 ('一些至提示', '一些人提出'), ('引起的一些至提示', '促使一些人提出'),
 ('作为意味着以确定', '以确定'), ('作为意味着', '以'),
 ('来自', '来自'), ('从分离', '来自独立的'),
 ('分裂进入', '分裂为'), ('进入不同的新的', '为不同的新'),
 ('二part', '两部分'), ('科学的 names', '科学名称'), ('物种 names', '种名'),
 ('何处', '处'), ('节在', '节点位于'),
 ('……者', '……'), ('……的', '……的'),
 ('在……情况下', '在……情况下'),
 ('为何', '为何'), ('如何是', '如何是'),
 ('曾是有序的', '曾被归入'),
 ('改由', '改由'),
 ('该帮助', '有助于'), ('该使能够', '使能够'), ('该具有', '具有'),
 ('该是', '是'), ('该能够', '能够'), ('该可以', '可以'), ('该曾', '曾'),
 ('是更多的', '更'), ('是较少的', '较少'), ('是相似的', '相似'),
 ('是能够', '能够'), ('是可能的', '可能'), ('是必要的', '必要'),
 ('是位于', '位于'), ('是由', '由'), ('是可见于', '可见于'),
 ('是称为', '称为'), ('是被', '被'), ('是', '是'),
 ('与……相关', '与……相关'),
 ('……被用来', '……被用于'),
 ('更多的紧密地与', '更紧密地与'), ('更紧密地与……相关', '与……亲缘关系更近'),
 ('认为关于该下一步时间', '下次当你'), ('认为关于', '思考'),
 ('下一步时间', '下次'), ('A mushroom', '蘑菇'),
 ('作为信息关于', '随着关于'), ('序列生长', '序列数据增加'),
 ('更近的至绘制', '更接近绘制'),
 ('全部生命在上地球', '地球上全部生命'),
 ('在上地球', '在地球上'), ('在上', '在……上'),
 ('之中生物体', '在生物之间'), ('之中原核生物', '在原核生物中'),
 ('之间生物体', '生物之间'), ('之间物种', '物种之间'),
 ('……的之间', '……之间'), ('的之间', '之间'),
 ('从根祖先', '与根部祖先'), ('显著地从', '显著偏离'),
 ('具有不分化', '未显著分化'),
 ('由……引起', '由……引起'),
 ('通过趋同的演化', '通过趋同演化'),
 ('不由于相同的演化的途径', '而非源于相同的演化路径'),
 ('由于长的由于', '只要'), ('由于所示在表', '如表所示'),
 ('由于此', '因此'), ('由于存在', '由于存在'),
 ('由于', '由于'),
 ('以更多', '以更'),
 ('平平', '平平'),
 ('数是', '数为'),
 ('自……', '自……'),
 ('随着', '随着'),
 ('所有', '所有'),
 ('各个', '各个'),
 ('作为', '作为'),
]
