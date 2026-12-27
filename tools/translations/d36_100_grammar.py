# -*- coding: utf-8 -*-
"""D36-100 句型改写与中文后处理。"""
import re

SENTENCE = [
 (r'^By the end of this section, you will be able to:', '学完本节后，你将能够：'),
 (r'^By the end of this chapter, you will be able to:', '学完本章后，你将能够：'),
 (r'^Which of the following is not (.+?)\?', r'以下哪项不是\1？'),
 (r'^Which of the following (.+?)\?', r'以下哪项\1？'),
 (r'^Which of these (.+?)\?', r'以下哪项\1？'),
 (r'^What is the (.+?)\?', r'\1是什么？'),
 (r'^What are the (.+?)\?', r'\1有哪些？'),
 (r'^What is (.+?)\?', r'\1是什么？'),
 (r'^Why is (.+?)\?', r'为什么\1？'),
 (r'^Why does (.+?)\?', r'为什么\1？'),
 (r'^How does (.+?)\?', r'\1如何？'),
 (r'^Define (.+?)\.', r'定义\1。'),
 (r'^Explain why (.+?)\.', r'解释为何\1。'),
 (r'^Explain how (.+?)\.', r'解释\1如何发生。'),
 (r'^Explain (.+?)\.', r'解释\1。'),
 (r'^Describe how (.+?)\.', r'描述\1如何发生。'),
 (r'^Describe (.+?)\.', r'描述\1。'),
 (r'^Compare and contrast (.+?) and (.+?)\.', r'比较\1与\2的异同。'),
 (r'^Compare (.+?) with (.+?)\.', r'比较\1与\2。'),
 (r'^Distinguish between (.+?) and (.+?)\.', r'区分\1与\2。'),
 (r'^Discuss (.+?)\.', r'讨论\1。'),
 (r'^Identify (.+?)\.', r'指出\1。'),
 (r'^List (.+?)\.', r'列出\1。'),
 (r'^True or false: (.+?)\.', r'判断正误：\1。'),
]

PRE = [
 (r'\bfor example\b', '例如'), (r'\bsuch as\b', '例如'),
 (r'\bin fact\b', '事实上'), (r'\bin addition\b', '此外'),
 (r'\bin other words\b', '换句话说'), (r'\bas a result\b', '因此'),
 (r'\bon the other hand\b', '另一方面'), (r'\bat the same time\b', '同时'),
 (r'\bin contrast\b', '相比之下'), (r'\bby contrast\b', '相比之下'),
 (r'\bin general\b', '一般而言'), (r'\bin particular\b', '尤其'),
 (r'\bon average\b', '平均而言'),
 (r'\bIt is important to (?:note|remember|understand) that\b', '需要注意的是'),
 (r'\bthe following\b', '下列'),
 (r'\bis called\b', '称为'), (r'\bare called\b', '称为'),
 (r'\bis known as\b', '称为'), (r'\bare known as\b', '称为'),
 (r'\breferred to as\b', '称为'), (r'\bis defined as\b', '定义为'),
 (r'\bconsists of\b', '由……组成'), (r'\bis composed of\b', '由……组成'),
 (r'\bare composed of\b', '由……组成'), (r'\bmade up of\b', '由……组成'),
 (r'\bresult(s)? in\b', '导致'), (r'\blead(s)? to\b', '导致'),
 (r'\bdue to\b', '由于'), (r'\bbecause of\b', '由于'),
 (r'\bas well as\b', '以及'), (r'\bin order to\b', '以'),
 (r'\binstead of\b', '而非'), (r'\brather than\b', '而非'),
 (r'\bmore than\b', '多于'), (r'\bless than\b', '少于'),
 (r'\bat least\b', '至少'), (r'\bat most\b', '至多'), (r'\bup to\b', '多达'),
 (r'\bone of the\b', '……之一'), (r'\ba number of\b', '若干'),
 (r'\ba variety of\b', '多种'), (r'\bthe majority of\b', '大多数'),
]

POST = [
 (r'是否是否','是否'), (r'是否是','是'), (r'是否不','不'),
 (r'如何许多','多少'), (r'如何多','有多少'), (r'如何远','有多远'),
 (r'如何大','有多大'), (r'如何长','有多长'), (r'如何我们','我们如何'),
 (r'至测量','以测量'), (r'至计算','以计算'), (r'至确定','以确定'),
 (r'至解释','以解释'), (r'至观察','以观察'), (r'至发现','以发现'),
 (r'至测试','以检验'), (r'至获得','以获得'), (r'至保持','以保持'),
 (r'至使','以使'), (r'至产生','以产生'), (r'至传递','以传递'),
 (r'被使用至','被用于'), (r'需要至','需要'), (r'能够至','能够'),
 (r'使用至','用于'), (r'导致至','导致'), (r'相似至','类似于'),
 (r'相关至','与……相关'), (r'贡献至','有助于'),
 (r'于在','在'), (r'于与','与'), (r'在在','在'), (r'与与','与'),
 (r'是是','是'), (r'为为','为'), (r'至至','至'), (r'由由','由'),
 (r'的的','的'), (r'于于','于'), (r'和和','和'),
 (r'是位于','位于'), (r'是由','由'), (r'是可见于','可见于'),
 (r'的该','的'), (r'一另一','另一个'), (r'一相同','相同'),
 (r'大约约','约'), (r'是约','约为'),
 (r'被 称为','称为'), (r'被 激活','被激活'), (r'被 释放','被释放'),
 (r'被 使用','被使用'), (r'被 发现','被发现'), (r'被 运输','被运输'),
 (r'被 分泌','被分泌'), (r'被 吸收','被吸收'), (r'被 过滤','被过滤'),
 (r'是 由','由'), (r'是 在','在'), (r'是 与','与'),
 (r'作为 一(?=[\u4e00-\u9fff])','作为一种'),
 (r'(?<=[\u4e00-\u9fff]) (?=[\u4e00-\u9fff])', ''),
 (r'  +', ' '),
 (r'([，。；：、！？）])\1+', r'\1'),
 (r'（\s+', '（'), (r'\s+）', '）'),
 (r'([一-鿿]) ([，。；：！？])', r'\1\2'),
 (r'……的', '的'), (r'……之一', '之一'), (r'……的一部分', '的一部分'),
 (r'……中', '中'), (r'……上', '上'), (r'……下', '下'),
 (r'……之内', '之内'), (r'……期间', '期间'), (r'……之间', '之间'),
 (r'……之后', '之后'), (r'……之前', '之前'), (r'……形式', '形式'),
 (r'……水平', '水平'), (r'……交界处', '交界处'), (r'……末端', '末端'),
 (r'……底部', '底部'), (r'……前方', '前方'), (r'……后方', '后方'),
 (r'……上方', '上方'), (r'……下方', '下方'), (r'……大小', '大小'),
 (r'……形状', '形状'), (r'……位置', '位置'), (r'……结构', '结构'),
 (r'……功能', '功能'), (r'……发育', '发育'), (r'……形成', '形成'),
 (r'……的运动', '的运动'), (r'……的数目', '的数目'),
]

def apply_sentence(s):
    for pat, rep in SENTENCE:
        if re.search(pat, s, re.I):
            ns = re.sub(pat, rep, s, count=1, flags=re.I)
            if ns != s:
                return ns
    return s

def polish(z):
    for pat, rep in POST:
        z = re.sub(pat, rep, z)
    z = z.replace(',', '，').replace(';', '；')
    z = re.sub(r'(?<=[\u4e00-\u9fff])\.(?=\s|$)', '。', z)
    z = re.sub(r'(?<=[\u4e00-\u9fff])\?', '？', z)
    z = re.sub(r'(?<=[\u4e00-\u9fff])\!', '！', z)
    z = re.sub(r'(?<=[\u4e00-\u9fff]):(?=\s|$)', '：', z)
    return z
