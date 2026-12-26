# -*- coding: utf-8 -*-
"""D36-049 词组式汉化：短语优先 + 常用句法模板 + 术语词典"""
import re, html as htmllib
from d36_049_gloss import ALL, match_tokens

MERGE = dict(ALL)

# 句法模板：按最长匹配优先改写常见句型，使中文语序自然
PATTERNS = [
 (r'By the end of this section, you will be able to:', '学完本节后，你将能够：'),
 (r'After studying this chapter, you will be able to:', '学完本章后，你将能够：'),
 (r'Which of the following is (\w+)', r'以下哪项\1'),
 (r'Which of the following (\w+) is', r'以下哪项\1'),
 (r'Which (\w+) separates the (.+?) from the (.+?)\?', r'哪一\1将\2与\3分开？'),
 (r'Which of the following lists (.+?)\?', r'以下哪项按顺序列出\1？'),
 (r'Which chamber initially receives blood from the (.+?)\?', r'哪个心腔最先接收来自\1的血液？'),
 (r'Which portion of the (.+?) corresponds to (.+?)\?', r'\1的哪一部分对应\2？'),
 (r'Which component of the (.+?) would have (.+?)\?', r'\1的哪一成分具有\2？'),
 (r'Which term is typically used to refer (.+?)\?', r'通常用哪个术语指代\1？'),
 (r'The (\w+) layer (.+?) chemicals', r'\1层\2化学物质'),
 (r'The myocardium would be the thickest in the (.+?)\.', r'\1的心肌最厚。'),
 (r'In which septum is it normal to find openings in the adult\?', '成人期哪个隔中通常可见开口？'),
 (r'The influx of which ion accounts for the (.+?)\?', r'哪种离子内流导致\1？'),
 (r'What is the (.+?)\?', r'\1是什么？'),
 (r'What are the (.+?)\?', r'\1有哪些？'),
 (r'Why is (.+?)\?', r'为什么\1？'),
 (r'How does (.+?)\?', r'\1如何？'),
 (r'Where is (.+?)\?', r'\1位于何处？'),
 (r'Define (.+?)\.', r'定义\1。'),
 (r'Compare (.+?) with (.+?)\.', r'比较\1与\2。'),
 (r'Compare and contrast (.+?) with (.+?)\.', r'比较\1与\2的异同。'),
 (r'Explain (.+?)\.', r'解释\1。'),
 (r'Describe (.+?)\.', r'描述\1。'),
 (r'Discuss (.+?)\.', r'讨论\1。'),
 (r'Identify (.+?)\.', r'指出\1。'),
 (r'List (.+?)\.', r'列出\1。'),
 (r'Outline (.+?)\.', r'概述\1。'),
 (r'Distinguish between (.+?) and (.+?)\.', r'区分\1与\2。'),
 (r'What happens when (.+?)\?', r'当\1时会发生什么？'),
 (r'True or false: (.+?)\.', r'判断正误：\1。'),
 (r'is a measurement of the amount of (.+?)', r'是对\1量的测定'),
 (r'is the amount of (.+?)', r'是\1的量'),
 (r'is the force exerted by (.+?)', r'是\1施加的力'),
 (r'is the pressure exerted by (.+?)', r'是\1施加的压力'),
 (r'is defined as (.+?)\.', r'定义为\1。'),
 (r'is known as (.+?)\.', r'称为\1。'),
 (r'is called (.+?)\.', r'称为\1。'),
 (r'are known as (.+?)\.', r'称为\1。'),
 (r'refers to (.+?)\.', r'指\1。'),
 (r'consists of (.+?)\.', r'由\1组成。'),
 (r'is composed of (.+?)\.', r'由\1组成。'),
 (r'is located (?:in|on|at|within|between) (.+?)\.', r'位于\1。'),
 (r'are located (?:in|on|at|within|between) (.+?)\.', r'位于\1。'),
 (r'is found (?:in|on|at|within) (.+?)\.', r'见于\1。'),
 (r'flows from (.+?) to (.+?)\.', r'自\1流向\2。'),
 (r'flows into the (.+?)\.', r'流入\1。'),
 (r'drains (?:blood from|the area near) (.+?)\.', r'引流\1的血液。'),
 (r'supplies blood to (.+?)\.', r'向\1供血。'),
 (r'supplies (.+?) to (.+?)\.', r'向\2供应\1。'),
 (r'provides (.+?) to (.+?)\.', r'向\2提供\1。'),
 (r'empties (?:directly )?into (.+?)\.', r'汇入\1。'),
 (r'leads to (.+?)\.', r'通向\1。'),
 (r'gives rise to (.+?)\.', r'发出\1。'),
 (r'arises from (.+?)\.', r'起自\1。'),
 (r'originates from (.+?)\.', r'起自\1。'),
 (r'branches (?:into|from) (.+?)\.', r'分支为\1。'),
 (r'continues (?:as|into) (.+?)\.', r'延续为\1。'),
 (r'blood flow (.+?)', r'血流\1'),
]

def apply_patterns(s):
    for pat, rep in PATTERNS:
        ns = re.sub(pat, rep, s, count=1, flags=re.I)
        if ns != s:
            return ns
    return s

def translate(text):
    s = htmllib.unescape(text).replace('\xa0', ' ')
    pre = apply_patterns(s.strip())
    if pre != s.strip():
        # 模板命中时逐词翻译残留英文，保留中文骨架
        def sub(m):
            en = m.group(0)
            zh = MERGE.get(en.lower(), MERGE.get(en))
            return zh if zh is not None else translate_tokens(en)
        return cleanup(re.sub(r'[A-Za-z][A-Za-z0-9’\'-]*(?:\s+[A-Za-z][A-Za-z0-9’\'-]*)*', sub, pre))
    return translate_tokens(s)

def translate_tokens(s):
    toks = [t for t in match_tokens(s) if t.strip()]
    out = []
    for t in toks:
        v = MERGE.get(t.lower(), MERGE.get(t))
        if v is None and '(' in t:
            v = MERGE.get(t.split('(')[0].strip().lower())
        out.append('' if v is None else v)
    return cleanup(''.join(out))

def cleanup(z):
    z = re.sub(r'\s+', '', z)
    z = re.sub(r'的{2,}', '的', z)
    for a, b in [('与+', '与'), ('为+', '为'), ('于+', '于'), ('在+', '在'),
                 ('中内', '中'), ('内中', '内'), ('的与', '与'), ('与为', '为'),
                 ('为为', '为'), ('由由', '由'), ('自自', '自'), ('至至', '至'),
                 ('对对', '对'), ('中中', '中'), ('上上', '上'), ('下下', '下'),
                 ('是是', '是'), ('，+', '，'), ('。+', '。'), ('与与', '与'),
                 ('为不内', '不为'), ('内的', '的'), ('的之', '的'), ('之的', '的')]:
        z = re.sub(a, b, z)
    z = z.replace('( ', '（').replace(' )', '）').replace('(', '（').replace(')', '）')
    z = re.sub(r'([，。；：、！？）]){2,}', lambda m: m.group(0)[0], z)
    z = re.sub(r'^的|的$', '', z)

    z = re.sub(r'([a-z])([\u4e00-\u9fff])', r'\1 \2', z)
    z = re.sub(r'([\u4e00-\u9fff])([A-Za-z])', r'\1 \2', z)
    return z
