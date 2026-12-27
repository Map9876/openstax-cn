# -*- coding: utf-8 -*-
"""D36-102 高频短语、形态变化与专名补丁（按当前 36 页语料统计）。"""
import re
from d36_102_terms import TERMS

# 精确短语（含空格）优先于逐词替换
PHRASE = {
 'by the end of this section, you will be able to': '学完本节后，你将能够：',
 'by the end of this chapter, you will be able to': '学完本章后，你将能够：',
 'which of the following statements is false': '以下哪项陈述是错误的',
 'which of the following statements is true': '以下哪项陈述是正确的',
 'which of the following is not': '以下哪项不是',
 'which of the following is': '以下哪项是',
 'which of the following': '以下哪项',
 'which of these': '以下哪项',
 'what is the': '……是什么',
 'what are the': '……有哪些',
 'in the form of': '以……形式',
 'in response to': '响应',
 'in the presence of': '在……存在时',
 'in the absence of': '在缺乏……的情况下',
 'in terms of': '就……而言',
 'as a result of': '由于',
 'as a result': '因此',
 'on the other hand': '另一方面',
 'at the same time': '同时',
 'in other words': '换句话说',
 'for example': '例如',
 'such as': '例如',
 'in general': '一般而言',
 'in particular': '尤其',
 'in contrast': '相比之下',
 'by contrast': '相比之下',
 'in fact': '事实上',
 'as well as': '以及',
 'rather than': '而非',
 'instead of': '而非',
 'because of': '由于',
 'due to': '由于',
 'in order to': '以',
 'lead to': '导致', 'leads to': '导致',
 'result in': '导致', 'results in': '导致',
 'consists of': '由……组成', 'consist of': '由……组成',
 'is composed of': '由……组成', 'are composed of': '由……组成',
 'made up of': '由……组成',
 'is called': '称为', 'are called': '称为',
 'is known as': '称为', 'are known as': '称为',
 'referred to as': '称为',
 'is defined as': '定义为',
 'more than': '多于', 'less than': '少于',
 'at least': '至少', 'at most': '至多', 'up to': '多达',
 'one of the': '……之一',
 'a number of': '若干', 'a variety of': '多种',
 'the majority of': '大多数',
 'according to': '根据',
 'compared to': '与……相比', 'compared with': '与……相比',
 'similar to': '类似于', 'different from': '不同于',
 'regardless of': '不论',
 'and so on': '等等',
 'that is to say': '也就是说',
 'is located in': '位于', 'are located in': '位于',
 'is found in': '可见于', 'are found in': '可见于',
 'is used to': '用于', 'are used to': '用于',
 'is responsible for': '负责', 'are responsible for': '负责',
 'is a type of': '是一种', 'is a kind of': '是一种',
 'part of': '……的一部分',
 'the number of': '……的数目',
 'the amount of': '……的量',
 'the level of': '……的水平',
 'the concentration of': '……的浓度',
 'the function of': '……的功能',
 'the structure of': '……的结构',
 'the surface of': '……的表面',
 'the movement of': '……的运动',
 'the production of': '……的生成',
 'the release of': '……的释放',
 'the presence of': '……的存在',
 'the absence of': '……的缺乏',
 'the formation of': '……的形成',
 'the breakdown of': '……的分解',
 'the ability to': '……的能力',
 'the result of': '……的结果',
 'the cause of': '……的原因',
 'as a consequence': '因而',
 'by means of': '通过',
 'in addition': '此外',
 'does not': '不', 'do not': '不', 'did not': '未', 'cannot': '无法',
 'is not': '不是', 'are not': '不是',
 'there is': '存在', 'there are': '存在',
 'it is': '这是', 'that is': '即',
 'takes place': '发生', 'take place': '发生',
 'taking into account': '考虑到',
 'carbon dioxide': '二氧化碳',
 'sulfur dioxide': '二氧化硫',
 'hydrogen sulfide': '硫化氢',
 'sulfuric acid': '硫酸',
 'nitric acid': '硝酸',
 'phosphoric acid': '磷酸',
 'carbonic acid': '碳酸',
 'greenhouse gas': '温室气体', 'greenhouse gases': '温室气体',
 'global climate change': '全球气候变化',
 'climate change': '气候变化',
 'natural selection': '自然选择',
 'great rift valley': '东非大裂谷',
 'lake victoria': '维多利亚湖',
 'chesapeake bay': '切萨皮克湾',
 'united states': '美国',
 'north america': '北美洲',
 'western australia': '西澳大利亚',
 'svalbard global seed vault': '斯瓦尔巴全球种子库',
 'the red list': '红色名录',
 'endangered species act': '《濒危物种法》',
 'kyoto protocol': '《京都议定书》',
 'creativecommons': 'Creative Commons',
 'creative commons attribution': '知识共享署名许可',
}

# 构词规则：由术语表自动生成常见派生形态（复数、-ed、-ing、-ly、-al 等）
def _derive():
    out = {}
    for k, v in TERMS.items():
        if not re.fullmatch(r"[a-z][a-z\- ]+", k):
            continue
        if k.endswith('y') and len(k) > 2:
            out[k[:-1] + 'ies'] = v
        elif not k.endswith(('s', 'x', 'ch', 'sh', 'z')):
            out[k + 's'] = v
        else:
            out[k + 'es'] = v
        if not k.endswith('e'):
            out[k + 'ed'] = v
            out[k + 'ing'] = v
        else:
            out[k + 'd'] = v
            out[k[:-1] + 'ing'] = v
        out[k + 'al'] = v
        out[k + 'ly'] = v
    return out

DERIVED = _derive()
ALL_PHRASE = dict(PHRASE)
ALL_PHRASE.update(DERIVED)
PHRASE_KEY = sorted([k for k in ALL_PHRASE if re.search(r'[A-Za-z]', k)],
                    key=lambda k: (-len(k.split()), -len(k), k))
PHRASE_TOK = [[w.lower() for w in k.split()] for k in PHRASE_KEY]
