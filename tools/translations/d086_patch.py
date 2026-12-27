# -*- coding: utf-8 -*-
"""Targeted Chinese prose replacements for D36-086 pages (preserves HTML tags)."""
import json, os, re

PATCH = {}
def P(slug, bid, zh=None):
    if isinstance(bid, dict):
        for k, v in bid.items(): PATCH[(slug, k)] = v
    else:
        PATCH[(slug, bid)] = zh

def pat(slug, bid, pairs):
    en = {b['id']: b['en'] for b in json.load(open(f'data/books/astronomy-2e/pages/{slug}.json'))['blocks']}[bid]
    z = en
    for a, b in pairs:
        assert a in z, (slug, bid, a[:80], z[:200])
        z = z.replace(a, b)
    P(slug, bid, z)

# 常用句式修正（模板替换，保留英文专名）
def text_rules(zh):
    R = [
     (r'由……主导\s*暗物质', '由暗物质主导'),
     (r'……的证据\s*暗物质', '暗物质的证据'),
     (r'……之一\s*biggest', '最大的'),
     (r'……之一\s*most', '最……之一'),
     (r'……的大小\s*([^\s，。；])', r'\1的大小'),
     (r'……的量\s*([^\s，。；])', r'\1的量'),
     (r'……的关键\s*([^\s，。；])', r'\1的关键'),
     (r'……的中心\s*([^\s，。；])', r'\1的中心'),
     (r'……的起源\s*([^\s，。；])', r'\1的起源'),
     (r'……的形成\s*([^\s，。；])', r'\1的形成'),
     (r'……的演化\s*([^\s，。；])', r'\1的演化'),
     (r'……的膨胀\s*([^\s，。；])', r'\1的膨胀'),
     (r'……的年龄\s*([^\s，。；])', r'\1的年龄'),
     (r'……的密度\s*([^\s，。；])', r'\1的密度'),
     (r'……的数目\s*([^\s，。；])', r'\1的数目'),
     (r'……的质量\s*([^\s，。；])', r'\1的质量'),
     (r'……的组成\s*([^\s，。；])', r'\1的组成'),
     (r'……的分布\s*([^\s，。；])', r'\1的分布'),
     (r'……的速率\s*([^\s，。；])', r'\1的速率'),
     (r'……的温度\s*([^\s，。；])', r'\1的温度'),
     (r'……的光度\s*([^\s，。；])', r'\1的光度'),
     (r'……的距离\s*([^\s，。；])', r'\1的距离'),
     (r'……的结果\s*([^\s，。；])', r'\1的结果'),
     (r'……的概率\s*([^\s，。；])', r'\1的概率'),
     (r'……的可能性\s*([^\s，。；])', r'\1的可能性'),
     (r'……这一事实\s*([^\s，。；])', r'\1这一事实'),
     (r'最初是……的简称', '最初是……的简称'),
     (r'是 不 可能 对于 我们', '我们不可能'),
     (r'它 是 可能', '有可能'),
     (r'做；确实', ''), ('是否；确实', ''),
     (r'留下；左侧', '左'), ('右侧；正确', '右'),
     (r'世界；天体', '天体'), ('天体；物体', '天体'),
     (r'谱线；线', '谱线'), ('视图；景观', '图像'),
     (r'场；领域', '领域'), ('工作；著作', '著作'),
     (r'制造；使得', '产生'), ('花费；取得', '拍摄'),
     (r'照片', '照片'), ('来源：', '来源：'),
     (r' honored ', ' honored '),
     (r'遵照；遵循', '遵循'),
    ]
    z = zh
    for a, b in R:
        z = re.sub(a, b, z)
    z = re.sub(r'\s+([，。；：、！？）])', r'\1', z)
    z = re.sub(r'([（(])\s+', r'\1', z)
    z = re.sub(r'，\s*，', '，', z)
    z = re.sub(r'。\s*。', '。', z)
    z = re.sub(r'  +', ' ', z)
    return z

def apply():
    from d086_core import BOOK, SLUGS, clean
    for slug in SLUGS:
        pp = f'data/books/{BOOK}/pages/{slug}.json'
        tp = f'data/translations/{BOOK}/{slug}.json'
        d = json.load(open(pp)); tr = json.load(open(tp))
        changed = 0
        for b in d['blocks']:
            bid = b['id']
            if (slug, bid) in PATCH:
                zh = PATCH[(slug, bid)]
            else:
                zh = text_rules(b['zh'])
            if zh != b['zh']:
                changed += 1
                b['zh'] = zh
                b['text_zh'] = clean(zh)
                tr['blocks'][bid] = zh
        if changed:
            json.dump(d, open(pp, 'w'), ensure_ascii=False, indent=2)
            json.dump(tr, open(tp, 'w'), ensure_ascii=False, indent=2)
            print(f'✓ {slug}: {changed} blocks patched', flush=True)

if __name__ == '__main__':
    apply()
