# -*- coding: utf-8 -*-
"""D36-060 句法与短语排序引擎：把英文逐词译文重排为自然中文。"""
import re

PRE = [
 (r'By the end of this section, you will be able to:', '学完本节后，你将能够：'),
 (r'After studying this chapter, you will be able to:', '学完本章后，你将能够：'),
 (r'Learning Objectives', '学习目标'),
 (r'Chapter Objectives', '本章目标'),
 (r'Key Terms', '关键术语'),
 (r'Chapter Review', '本章小结'),
 (r'Interactive Link Questions', '互动链接问题'),
 (r'Review Questions', '复习题'),
 (r'Critical Thinking Questions', '批判性思维题'),
 (r'Homeostatic Imbalances', '稳态失衡'),
 (r'Everyday Connection', '生活联系'),
 (r'Career Connection', '职业联系'),
 (r'True or false:', '判断正误：'),
 (r'all of the above', '以上全部'),
 (r'none of the above', '以上均非'),
 (r'which of the following', '以下哪项'),
 (r'Which of the following', '以下哪项'),
 (r'What is the function of (.+?)\?', r'\1的功能是什么？'),
 (r'What is the (.+?)\?', r'\1是什么？'),
 (r'What are the (.+?)\?', r'\1有哪些？'),
 (r'Why is (.+?)\?', r'为什么\1？'),
 (r'How does (.+?)\?', r'\1如何？'),
 (r'Where is (.+?)\?', r'\1位于何处？'),
 (r'Define (.+?)\.', r'定义\1。'),
 (r'Describe (.+?)\.', r'描述\1。'),
 (r'Discuss (.+?)\.', r'讨论\1。'),
 (r'Explain (.+?)\.', r'解释\1。'),
 (r'Compare (.+?) with (.+?)\.', r'比较\1与\2。'),
 (r'Compare and contrast (.+?) and (.+?)\.', r'比较\1与\2的异同。'),
 (r'List (.+?)\.', r'列出\1。'),
 (r'Identify (.+?)\.', r'指出\1。'),
 (r'Watch this video to (.+?)\.', r'观看此视频以\1。'),
 (r'Watch this animation that depicts (.+?)\.', r'观看演示\1的动画。'),
 (r'See (.+?) for (.+?)\.', r'参见\1了解\2。'),
 (r'Interactive Link', '互动链接'),
]

# 修饰语 → 中心词：把 "的X" 或 "X的" 调整到中心词前
NOMINAL = r'([\u4e00-\u9fffA-Za-z0-9（）()·\-]+?)'

POST = [
 # "……的A是B" / "……是负责……的"
 (r'^是负责([\s\S]+?)的', r'负责\1'),
 (r'^([\u4e00-\u9fff]+)是负责([\s\S]+?)的', r'\1负责\2'),
 # "的" 重复与多余介词
 (r'的{2,}', '的'),
 (r'在……之中', '中'), (r'在……之内', '内'), (r'……之间', '之间'),
 (r'的……的', '的'),
 # 标点归一化
 (r'\s*,\s*', '，'), (r'\s*\.\s*', '。'), (r'\s*;\s*', '；'),
 (r'\s*\(\s*', '（'), (r'\s*\)\s*', '）'),
]

# 结构重排：英文 "A of B" → "B的A"；"A in B" → "B中的A"
REORDER = [
 (r'([\u4e00-\u9fff]{2,12})的([\u4e00-\u9fff]{2,12})在([\u4e00-\u9fff]{2,12})', r'\3中的\2\1'),
 (r'([\u4e00-\u9fff]{2,12})是([\u4e00-\u9fff]{2,12})于([\u4e00-\u9fff]{2,12})', r'\3的\2是\1'),
 (r'由……组成([\u4e00-\u9fff]{2,12})', r'由\1组成'),
 (r'的量的([\u4e00-\u9fff]+)', r'\1的量'),
 (r'的浓度的([\u4e00-\u9fff]+)', r'\1的浓度'),
 (r'的压力的([\u4e00-\u9fff]+)', r'\1的压力'),
 (r'的浓度的([\u4e00-\u9fff]+)', r'\1的浓度'),
 (r'的速率的([\u4e00-\u9fff]+)', r'\1的速率'),
 (r'的表面的([\u4e00-\u9fff]+)', r'\1的表面'),
 (r'的壁的([\u4e00-\u9fff]+)', r'\1的壁'),
 (r'的水平的([\u4e00-\u9fff]+)', r'\1的水平'),
 (r'的作用的([\u4e00-\u9fff]+)', r'\1的作用'),
]

NUMGUARD = {}
def _guard_num(m):
    key = f'\x00NUM{len(NUMGUARD)}\x00'
    NUMGUARD[key] = m.group(0)
    return key

def polish(z):
    z = z.replace('……', '\x00ELL\x00')
    NUMGUARD.clear()
    z = re.sub(r'\b(\d{1,2})\.(\d{1,2})\b', _guard_num, z)
    z = restructure(z)
    z = re.sub(r'\s*([，。；：、？！])\s*', r'\1', z)
    for pat, rep in REORDER:
        z = re.sub(pat, rep, z)
    for pat, rep in POST:
        z = re.sub(pat, rep, z)
    for a, b in [('的的','的'),('与与','与'),('为为','为'),('是是','是'),('于于','于'),
                 ('至至','至'),('由由','由'),('其其','其'),('，.','。'),(',.','。'),
                 ('，,','，'),('。。','。'),('为是','是'),('是于','是'),('与为','为'),
                 ('的为','的'),('在在','在'),('与是','是'),('以以','以'),('使使','使'),
                 ('将将','将'),('从从','从'),('中中','中'),('上上','上'),('下下','下'),
                 ('当当','当'),('被被','被'),('而而','而'),('并并','并'),('或或','或'),
                 ('，。','。'),('。，','。'),('；。','。'),('：。','。')]:
        z = z.replace(a, b)
    z = re.sub(r'([，。；：、？！])\1+', r'\1', z)
    z = re.sub(r'(?<=\d)\.(?=\d)', '。', z)
    z = re.sub(r'\s+', ' ', z)
    for k, v in NUMGUARD.items(): z = z.replace(k, v)
    z = z.replace('\x00ELL\x00', '……')
    z = re.sub(r'([A-Za-z0-9])\s+([\u4e00-\u9fff])', r'\1\2', z)
    z = re.sub(r'([\u4e00-\u9fff])\s+([A-Za-z0-9])', r'\1\2', z)
    return z

def polish_html(z):
    return ''.join(polish(p) if not p.startswith('<') else p for p in re.split(r'(<[^>]+>)', z))

# 结构改写：将英式修饰链调整为符合中文习惯的语序
STRUCT = [
 #  "...的X是Y" → "Y的X是..." 不适用于所有，仅修特定模板
 (r'是至([\u4e00-\u9fff]+)', r'以\1'),
 (r'是至([\u4e00-\u9fff]{2,10})([\u4e00-\u9fff]{2,10})', r'\1\2'),
 (r'([\u4e00-\u9fff]+)是([\u4e00-\u9fff]+)于([\u4e00-\u9fff]+)', r'\3的\2是\1'),
 (r'的([\u4e00-\u9fff]{1,8})于([\u4e00-\u9fff]{2,12})', r'\2的\1'),
 (r'([\u4e00-\u9fff]{2,10})的([\u4e00-\u9fff]{2,10})的([\u4e00-\u9fff]{2,10})', r'\3的\2\1'),
 (r'在([\u4e00-\u9fff]{2,12})的([\u4e00-\u9fff]{2,12})', r'\1中的\2'),
 (r'由([\u4e00-\u9fff]{2,10})的([\u4e00-\u9fff]{2,10})', r'由\2\1'),
 (r'与于([\u4e00-\u9fff]{2,12})', r'与\1'),
 (r'于([\u4e00-\u9fff]{2,12})由', r'由\1'),
 (r'的由([\u4e00-\u9fff]{2,12})组成', r'由\1组成'),
 (r'是自([\u4e00-\u9fff]{2,12})至([\u4e00-\u9fff]{2,12})', r'自\1至\2'),
 (r'通过([\u4e00-\u9fff]{2,12})的([\u4e00-\u9fff]{2,12})', r'通过\2\1'),
 (r'([\u4e00-\u9fff]{2,10})的([\u4e00-\u9fff]{2,10})于([\u4e00-\u9fff]{2,12})', r'\3的\1\2'),
 (r'在……于([\u4e00-\u9fff]+)', r'在\1'),
 (r'由……的([\u4e00-\u9fff]+)', r'由\1'),
 (r'……的([\u4e00-\u9fff]+)', r'……\1'),
]
def restructure(z):
    for pat, rep in STRUCT:
        z = re.sub(pat, rep, z)
    return z
