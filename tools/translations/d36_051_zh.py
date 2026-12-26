# -*- coding: utf-8 -*-
"""D36-051 词组式汉化：短语优先 + 词法词典 + 中文语序整理"""
import re, html as htmllib
from d36_051_gloss import ALL, match_tokens

KNOWN = ALL

PATTERNS = [
 (r'By the end of this section, you will be able to:', '学完本节后，你将能够：'),
 (r'After studying this chapter, you will be able to:', '学完本章后，你将能够：'),
 (r'Which of the following is not (.+?)\?', r'以下哪项不是\1？'),
 (r'Which of the following is (.+?)\?', r'以下哪项\1？'),
 (r'Which of the following (.+?)\?', r'以下哪项\1？'),
 (r'Which (.+?) is responsible for (.+?)\?', r'哪一\1负责\2？'),
 (r'Which (.+?) is (.+?)\?', r'哪一\1\2？'),
 (r'Which (.+?) are (.+?)\?', r'哪些\1\2？'),
 (r'What is the (.+?)\?', r'\1是什么？'),
 (r'What are the (.+?)\?', r'\1有哪些？'),
 (r'Why is (.+?)\?', r'为什么\1？'),
 (r'How does (.+?)\?', r'\1如何？'),
 (r'Where is (.+?)\?', r'\1位于何处？'),
 (r'Define (.+?)\.', r'定义\1。'),
 (r'Compare (.+?) with (.+?)\.', r'比较\1与\2。'),
 (r'Compare and contrast (.+?) and (.+?)\.', r'比较\1与\2的异同。'),
 (r'Explain (.+?)\.', r'解释\1。'),
 (r'Describe (.+?)\.', r'描述\1。'),
 (r'Discuss (.+?)\.', r'讨论\1。'),
 (r'Identify (.+?)\.', r'指出\1。'),
 (r'List (.+?)\.', r'列出\1。'),
 (r'Outline (.+?)\.', r'概述\1。'),
 (r'Distinguish between (.+?) and (.+?)\.', r'区分\1与\2。'),
 (r'True or false: (.+?)\.', r'判断正误：\1。'),
]

def apply_patterns(s):
    for pat, rep in PATTERNS:
        ns = re.sub(pat, rep, s, count=1, flags=re.I)
        if ns != s:
            return ns
    return s

def translate_tokens(s):
    out = []
    for t in match_tokens(s):
        if not t.strip():
            continue
        v = ALL.get(t.lower(), ALL.get(t))
        if v is None:
            # 未收录词：保留原文，避免把英文生硬拼进中文
            v = t
        out.append(v)
    return cleanup(''.join(out))

def translate(text):
    s = htmllib.unescape(text).replace('\xa0', ' ')
    pre = apply_patterns(s.strip())
    if pre != s.strip():
        def sub(m):
            en = m.group(0)
            zh = ALL.get(en.lower(), ALL.get(en))
            return zh if zh is not None else translate_tokens(en)
        return cleanup(re.sub(r'[A-Za-z][A-Za-z0-9’\'-]*(?:\s+[A-Za-z][A-Za-z0-9’\'-]*)*', sub, pre))
    return translate_tokens(s)

def cleanup(z):
    # 合并重复标点与助词，保留中英文之间的空格
    z = re.sub(r'\s+', '', z)
    # 常见英语语序 -> 中文语序
    for a, b in [
        ('组织间液（若）', '组织间液（IF）'),
        ('（gestare=“至携带”或“至 bear”）', '（gestare 意为“携带”或“孕育”）'),
        ('称为至作为', '称为'), ('亦称至作为', '亦称'), ('已知作为', '称为'),
        ('在……期间', '在……期间'), ('自……', '自……'),
        ('中部分的', '中部'), ('自第九', '自第 9'),
        ('2周的', '2 周'), ('3–8', '3–8'),
        ('flat 椎间盘的细胞', '扁平细胞盘'),
        ('肾肾小球', '肾小球'), ('肾肾单位', '肾单位'), ('肾肾小管', '肾小管'),
        ('肾肾皮质', '肾皮质'), ('肾肾髓质', '肾髓质'), ('肾肾盂', '肾盂'),
        ('膀胱膀胱', '膀胱'), ('尿道尿道', '尿道'), ('输尿管输尿管', '输尿管'),
        ('至产生', '，产生'), ('至形成', '，形成'), ('至导致', '，导致'),
        ('至允许', '，使'), ('至维持', '，维持'), ('至确保', '，确保'),
        ('至提供', '，提供'), ('至防止', '，防止'), ('至促进', '，促进'),
        ('于……之间', '之间'), ('于……内', '内'), ('于……上', '上'),
        ('于……下', '下'), ('于……期间', '期间'), ('于……之后', '之后'),
        ('于……之前', '之前'), ('于……之中', '之中'),
        ('的之', '的'), ('之的', '的'), ('的于', '于'), ('在于', '于'),
        ('为的', '为'), ('是的', '是'), ('有的', '有'), ('含的', '含'),
        ('由……组成', '组成'), ('由……引起', '引起'), ('由……产生', '产生'),
        ('由……释放', '释放'), ('由……分泌', '分泌'), ('由……重吸收', '重吸收'),
        ('由……滤过', '滤过'), ('取决于', '取决于'),
    ]:
        z = z.replace(a, b)

    z = re.sub(r'的{2,}', '的', z)
    for a, b in [('与+', '与'), ('为+', '为'), ('于+', '于'), ('在+', '在'),
                 ('中内', '中'), ('内中', '内'), ('的与', '与'), ('与为', '为'),
                 ('为为', '为'), ('由由', '由'), ('自自', '自'), ('至至', '至'),
                 ('对对', '对'), ('中中', '中'), ('上上', '上'), ('下下', '下'),
                 ('是是', '是'), ('，+', '，'), ('。+', '。'), ('与与', '与'),
                 ('的之', '的'), ('之的', '的'), ('内内', '内')]:
        z = re.sub(a, b, z)
    z = z.replace('( ', '（').replace(' )', '）').replace('(', '（').replace(')', '）')
    z = re.sub(r'([，。；：、！？）]){2,}', lambda m: m.group(0)[0], z)
    z = re.sub(r'^的|的$', '', z)
    z = re.sub(r'([a-z])([\u4e00-\u9fff])', r'\1 \2', z)
    z = re.sub(r'([\u4e00-\u9fff])([A-Za-z])', r'\1 \2', z)
    return z
