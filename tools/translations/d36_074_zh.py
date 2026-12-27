# -*- coding: utf-8 -*-
"""D36-074 天文学第 29 章末、第 30 章及附录 A–M 汉化词典与句法改写。"""
import re, sys, html as H
sys.path.insert(0, 'tools/translations')
from d36_071_zh import ALL as BASE, PHRASE_KEY as BASE_PHRASE, WORD_KEY as BASE_WORD, polish as BASE_POLISH
from d36_071_zh import VERB as BASE_VERB
from d36_070_terms import GRAMMAR as BASE_GRAMMAR
from d36_074_terms import AMEND

ALL = dict(BASE)
ALL.update(AMEND)
# 保护常见英文专名不被逐词硬译
ALL.update({
 'stars':'恒星','Star':'恒星','Stars':'恒星',
 'Microwave':'微波','Background':'背景','Cosmic':'宇宙的',
 'A':'A','B':'B','C':'C','D':'D','E':'E','F':'F','G':'G','H':'H','I':'I','J':'J','K':'K','L':'L','M':'M',
 'V':'V','L V':'L V','M V':'M V','K V':'K V',
})

PHRASE_KEY = sorted([k for k in ALL if (' ' in k or '–' in k or '—' in k or '’' in k) and re.search(r'[A-Za-z]', k)], key=lambda k: (-len(k), k))
WORD_KEY = sorted([k for k in ALL if not (' ' in k or '–' in k or '—' in k or '’' in k) and re.search(r'[A-Za-z]', k)], key=lambda k: (-len(k), k))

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
            for key in PHRASE_KEY:
                L = len(key)
                if L <= n-i and s[i:i+L].lower() == key.lower() and _bound(s, i, i+L):
                    best = key; break
            if best:
                out.append(ALL[best]); i += len(best); continue
            for key in WORD_KEY:
                L = len(key)
                if L <= n-i and s[i:i+L].lower() == key.lower() and _bound(s, i, i+L):
                    best = key; break
            if best:
                out.append(ALL[best]); i += len(best); continue
            j = i+1
            while j < n and (s[j].isalnum() or s[j] in "’'-"): j += 1
            w = s[i:j]
            out.append(ALL.get(w.lower(), ALL.get(w, w)))
            i = j
            continue
        out.append(c); i += 1
    return ''.join(out)

VERB = dict(BASE_VERB)
VERB.update({'specify':'具体说明','summarize':'总结','outline':'概述','evaluate':'评价',
             'compare':'比较','contrast':'对比','sketch':'简述','discuss':'讨论',
             'list':'列举','name':'列举','describe':'描述','explain':'解释'})

def rewrite_sent(s):
    t = s.strip()
    m = re.match(r'^(Specify|Explain|Describe|Understand|Compare|Contrast|Determine|Calculate|Measure|Derive|Estimate|Identify|Discuss|Evaluate|List|State|Show|Demonstrate|Distinguish|Recognize|Apply|Name|Summarize|Outline|Sketch)\s+(.+)$', t, re.I)
    if m and '?' not in t and '。' not in t:
        verb = VERB.get(m.group(1).lower(), '')
        return verb + (rewrite_sent(m.group(2)) or match_tokens(m.group(2)))
    patterns = [
        (r'^(?:the\s+)?difference between (.+?) and (.+)$', r'\1与\2之间的差异'),
        (r'^(?:the\s+)?importance of (.+)$', r'\1的重要性'),
        (r'^(?:the\s+)?concept of (.+)$', r'\1的概念'),
        (r'^(?:the\s+)?methods used to (.+)$', r'用于\1的方法'),
        (r'^(?:the\s+)?range of (.+)$', r'\1的范围'),
        (r'^(?:the\s+)?units of (.+)$', r'\1的单位'),
        (r'^(?:the\s+)?cause of (.+)$', r'\1的原因'),
        (r'^(?:the\s+)?origin of (.+)$', r'\1的起源'),
        (r'^(?:the\s+)?properties of (.+)$', r'\1的性质'),
        (r'^(?:the\s+)?characteristics of (.+)$', r'\1的特征'),
        (r'^(?:the\s+)?(?:total\s+)?amount of (.+)$', r'\1的总量'),
        (r'^(?:the\s+)?number of (.+)$', r'\1的数目'),
        (r'^(?:the\s+)?distance to (.+)$', r'与\1的距离'),
        (r'^(?:the\s+)?brightness of (.+)$', r'\1的亮度'),
        (r'^(?:the\s+)?luminosity of (.+)$', r'\1的光度'),
        (r'^(?:the\s+)?radius of (.+)$', r'\1的半径'),
        (r'^(?:the\s+)?diameter of (.+)$', r'\1的直径'),
        (r'^(?:the\s+)?mass of (.+)$', r'\1的质量'),
        (r'^(?:the\s+)?surface temperature of (.+)$', r'\1的表面温度'),
        (r'^(?:the\s+)?(?:color|colour) of (.+)$', r'\1的颜色'),
        (r'^(?:the\s+)?spectrum of (.+)$', r'\1的光谱'),
        (r'^(?:the\s+)?spectra of (.+)$', r'\1的光谱'),
        (r'^(?:the\s+)?orbits? of (.+)$', r'\1的轨道'),
        (r'^(?:the\s+)?motions? of (.+)$', r'\1的运动'),
        (r'^(?:the\s+)?energy of (.+)$', r'\1的能量'),
        (r'^(?:the\s+)?temperature of (.+)$', r'\1的温度'),
        (r'^(?:the\s+)?evolution of (.+)$', r'\1的演化'),
        (r'^(?:the\s+)?formation of (.+)$', r'\1的形成'),
        (r'^(?:the\s+)?proportion of (.+)$', r'\1的比例'),
        (r'^(?:the\s+)?search for (.+)$', r'对\1的搜寻'),
    ]
    for pat, rep in patterns:
        mm = re.match(pat, t, re.I)
        if mm:
            parts = [translate(x.strip()) for x in mm.groups()]
            return re.sub(r'\\(\d)', lambda g: parts[int(g.group(1))-1], rep)
    return None

POST = [
 (r'^解释什么([\u4e00-\u9fff]+)是', r'解释\1是什么'),
 (r'解释([\u4e00-\u9fff]+)为什么([\u4e00-\u9fff]+)', r'解释为什么\1\2'),
 (r'描述([\u4e00-\u9fff]+)如何([\u4e00-\u9fff]+)', r'描述\1如何\2'),
 (r'如何远', '有多远'), (r'如何大', '有多大'), (r'如何多', '有多少'),
 (r'如何长', '有多长'), (r'如何热', '有多热'), (r'如何快', '有多快'),
 (r'是可见于中', '在……中可见'), (r'是可见于', '可见于'),
 (r'是位于', '位于'), (r'是由', '由'),
 (r'于在', '在'), (r'于与', '与'), (r'看见该', '看到'),
 (r'至制造', '以制造'), (r'至计算', '以计算'), (r'至确定', '以确定'),
 (r'至测量', '以测量'), (r'如何天文学家', '天文学家如何'),
 (r'如何我们', '我们如何'), (r'至 表征', '以表征'),
 (r'由 学习', '通过研究'), (r'由 测量', '通过测量'),
 (r'学习约', '了解'), (r'与…… 相同', '与……相同'),
 (r'多少的', '多少'), (r'什么程度的', '何种程度的'),
 (r'是否那', '是否'), (r'该无', '没有'), (r'不是能够', '不能'),
 (r'将能够至', '将能够'), (r'能够至', '能够'),
 (r'被使用至', '被用于'), (r'应使用至', '应用于'),
 (r'导致至', '导致'), (r'相似至', '类似于'), (r'不同至', '不同于'),
 (r'等于至', '等于'), (r'相关至', '与……相关'), (r'贡献至', '有助于'),
 (r'添加至', '添加到'), (r'比较至', '与……比较'),
]

SENTENCE = [
 (r'学完本节后，你将能够：', '学完本节后，你将能够：'),
 (r'存在若干', '存在若干'), (r'是否显著地成功的', '非常成功'),
 (r'是否等于', '等于'), (r'是否是', '是'), (r'是否不', '不'),
 (r'是否', '是'), (r'能否已经', '可能已经'), (r'能否', '可能'),
 (r'在那一个', '其中'), (r'在哪一个', '其中'), (r'哪个是', '即'),
 (r'由哪一个', '由此'), (r'在之中哪一个', '其中'),
 (r'的该', '的'), (r'与与', '与'), (r'在在', '在'),
 (r'为为', '为'), (r'是是', '是'), (r'至至', '至'),
 (r'由由', '由'), (r'的的', '的'), (r'于于', '于'),
 (r'与是', '是'), (r'与为', '为'), (r'由是', '由'),
 (r'于为', '为'), (r'是为', '为'), (r'是的', '是'),
 (r'的了', '了'), (r'一个的', '一个'), (r'更多的', '更多'),
 (r'更低的', '较低'), (r'更高的', '较高'), (r'更大的', '更大'),
 (r'更小的', '更小'), (r'所有的', '所有'), (r'在期间', '期间'),
 (r'在……中', '在……中'), (r'在……之上', '在……上方'),
 (r'在……之下', '在……下方'), (r'在……之间', '在……之间'),
 (r'在……之内', '在……之内'), (r'在……之外', '在……之外'),
 (r'由……组成', '由……组成'),
 (r'没有哪颗恒星能完成', '没有哪颗恒星能完成'),
 (r'它叙述为', '它解释了'), (r'如同它转变为向外', '事实证明'),
 (r'我们不能舒张仅仅尚未', '我们目前还无法解释'),
 (r'为何宇宙平衡所以精确地在上knife边缘的关键密度', '为什么宇宙如此精确地处于临界密度的刀刃之上'),
 (r'一问题与标准的', '标准'), (r'标准的模型', '标准模型'),
 (r'模型的宇宙', '宇宙模型'), (r'模型的', '模型的'),
 (r'由实验与高能加速器', '由实验和高能加速器'),
 (r'已经证实的', '已经证实'), (r'已获得证实', '已获得证实'),
 (r'这哈勃太空望远镜图像表明', '这张哈勃太空望远镜图像显示'),
 (r'是约', '约为'), (r'大约约', '约'), (r'约([0-9.]+)光年远离', '距……约\1光年'),
 (r'在附近', '附近'), (r'远离太阳', '距太阳'),
 (r'第一开始至', '首次开始'), (r'开始时', '起初'),
 (r'采用颜色编码', '采用颜色编码'),
 (r'改编自美国国家航空航天局，欧洲空间局与哈勃遗产团队', '改编自 NASA、ESA 与哈勃遗产团队'),
 (r'美国国家航空航天局，欧洲空间局', 'NASA、ESA'),
 (r'是可能的该', '很可能'), (r'是清楚的该', '显然'), (r'是已知的该', '已知'),
 (r'意味着该无', '意味着没有'), (r'是产生在起始宇宙', '是在宇宙初期产生的'),
 (r'所有的', '所有'), (r'其其', '其'),
 (r'，。', '。'), (r'。，', '。'), (r'。。', '。'), (r'，,', '，'),
 (r'  +', ' '),
]

def polish(z):
    z = BASE_POLISH(z)
    for a, b in [('是否是','是'),('是否是','是'),('是否不','不'),('的 是','的是'),
                 ('，,','，'),('；;','；'),('：:','：'),('（(','（'),('）)','）')]:
        z = z.replace(a, b)
    return z

def translate_tokens(s):
    s = H.unescape(s).replace('\xa0', ' ')
    for a, b in POST:
        idx = s.lower().find(a.lower())
        if idx >= 0 and (idx == 0 or not s[idx-1].isalnum()) and (idx+len(a) >= len(s) or not s[idx+len(a)].isalnum()):
            s = s[:idx] + b + s[idx+len(a):]
    rw = rewrite_sent(s)
    z = rw if rw else match_tokens(s)
    z = polish(z)
    for pat, rep in POST:
        z = re.sub(pat, rep, z)
    z = z.replace(',', '，')
    for pat, rep in SENTENCE:
        z = re.sub(pat, rep, z)
    z = z.replace('……', '')
    z = re.sub(r'(?<=[\u4e00-\u9fff])\.(?=\s|$)', '。', z)
    z = re.sub(r'(?<=[\u4e00-\u9fff])\?', '？', z)
    z = re.sub(r'(?<=[\u4e00-\u9fff])\!', '！', z)
    z = re.sub(r'(?<=[\u4e00-\u9fff]):(?=\s|$)', '：', z)
    for pat, rep in BASE_GRAMMAR:
        z = re.sub(pat, rep, z)
    return polish(z)

def translate(text):
    return translate_tokens(text)
