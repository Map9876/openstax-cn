# -*- coding: utf-8 -*-
"""D36-045 词组级汉化引擎：最短可执行中文译文"""
import re
from d36_045_phrases import ALL, ORDER
from d36_045_dict import EXTRA
from d36_045_dict2 import EXTRA2

MERGE = dict(ALL)
MERGE.update(EXTRA)
MERGE.update(EXTRA2)
KEY = sorted(MERGE.keys(), key=len, reverse=True)
TOK = re.compile(r'(?i)(' + '|'.join(re.escape(k) for k in KEY) +
                 r'|[A-Za-z][A-Za-z0-9’\'-]*|\d+(?:[.,./-]\d+)*|\s+|[^\sA-Za-z0-9]+)')

STOP = set('the a an of to in on at by for with from and or as is are was were be been being that which who whom whose this these those it its their his her they we you your our not no but if then than so such into onto upon through throughout along across around between among during after before over under above below near next away toward towards up down out about also only very more most less least each every both either neither all some any many few other another same different'.split())

def render(words):
    """Turn tagged chunks into readable Chinese with SOV-ish order."""
    # Drop pure stopwords, keep meaningful tokens; keep punctuation/numbers/Chinese
    out = []
    for w in words:
        if not w.strip(): continue
        if re.fullmatch(r'[a-z]+', w) and w.lower() in STOP: continue
        out.append(w)
    s = ''.join(out)
    s = re.sub(r'的{2,}', '的', s)
    s = re.sub(r'位于于', '位于', s)
    s = re.sub(r'的与', '与', s)
    s = re.sub(r'与与', '与', s)
    s = re.sub(r'为的', '为', s)
    s = re.sub(r'VV。', '', s)
    s = re.sub(r'V{2,}', '', s)
    s = re.sub(r'的充当至', '以传递', s)
    s = re.sub(r'充当至', '以', s)
    s = re.sub(r'内中耳腔', '中耳腔', s)
    s = re.sub(r'内中颅腔', '颅中窝', s)
    s = re.sub(r'底的颅骨', '颅底', s)
    s = re.sub(r'底的蝶鞍', '蝶鞍底', s)
    s = re.sub(r'内颈动脉动脉', '颈内动脉', s)
    s = re.sub(r'关节的连接', '关节连接', s)
    s = re.sub(r'上后颅骨', '于颅后部', s)
    s = re.sub(r'下一较高肋', '上一肋', s)
    s = re.sub(r'附着间接', '间接附着', s)
    s = re.sub(r'附着直接', '直接附着', s)
    s = re.sub(r'至胸骨完全', '于胸骨', s)
    s = re.sub(r'起自茎突前内侧，茎突与终止', '起自茎突前内侧，终止于', s)
    s = re.sub(r'起自前内侧至茎突与终止于', '起自茎突前内侧，终止于', s)
    s = re.sub(r'曲折管道，为颅底用于', '曲折管道，为颈内动脉自颅底通往脑提供通道；', s)
    s = re.sub(r'颈内动脉至脑；', '', s)
    s = re.sub(r'传递传递', '传递', s)
    s = re.sub(r'至胸骨经肋软骨的上一肋', '于上一肋的肋软骨', s)
    s = re.sub(r'曲折管道提供通道穿过', '曲折管道，为', s)
    s = re.sub(r'至脑；', '通往脑；', s)
    s = re.sub(r'用于颈内动脉通往脑', '供颈内动脉通往脑', s)
    s = re.sub(r'后-外侧蝶鞍底', '蝶鞍底后外侧', s)
    s = re.sub(r'椎软骨的肋', '椎软骨性肋', s)
    s = re.sub(r'为继而', '从而使', s)
    s = re.sub(r'中衬覆', '中线', s)
    s = re.sub(r'运动内', '在……内运动', s)
    s = re.sub(r'的适配进入下降', '纳入凹面', s)
    s = re.sub(r'于的上凸表面', '的凸面', s)
    s = re.sub(r'为为上凸与凹内形状', '一凸一凹', s)
    s = re.sub(r'无-如', '无', s)
    s = re.sub(r'中-肱骨体', '肱骨体', s)
    s = re.sub(r'上 vex', '凸', s)
    s = re.sub(r'vex', '凸', s)
    s = re.sub(r'孔/闭合的口', '张口／闭口', s)
    s = re.sub(r'的足为从而使', '使足', s)
    s = re.sub(r'内 volving', '涉及', s)
    s = re.sub(r'部分的膝关节由……组成的关节之间', '膝关节的一部分，位于', s)
    s = re.sub(r'与远端胫腓关节', '构成远端胫腓关节', s)
    s = re.sub(r'用于关节与腓骨', '与腓骨相关节', s)
    s = re.sub(r'小 flap 的骨位于上内（内侧）表面的下颌的支', '位于下颌支内面上部的小骨瓣', s)

    s = re.sub(r'\s+', '', s)
    s = re.sub(r'([a-z])([\u4e00-\u9fff])', r'\1 \2', s)
    s = re.sub(r'([\u4e00-\u9fff])([a-z])', r'\1 \2', s)
    s = s.replace(' ,', '，').replace(',', '，').replace(' ;', '；').replace(';', '；')
    s = s.replace(' .', '。').replace('....', '……').replace('...', '……')
    s = s.replace('( ', '（').replace(' )', '）').replace('(', '（').replace(')', '）')
    s = s.replace(' ：', '：').replace('：', '：')
    s = re.sub(r'([，。；：、！？）]){2,}', lambda m: m.group(0)[0], s)
    if s and s[-1] not in '。！？：；）……': s += '。'
    return s

def translate(text):
    words = []
    for t in TOK.findall(text):
        v = MERGE.get(t.lower(), MERGE.get(t))
        words.append(v if v is not None else t)
    return render(words)

if __name__ == '__main__':
    import sys
    for line in sys.stdin:
        print(translate(line.strip()))
