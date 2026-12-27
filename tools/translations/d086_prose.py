# -*- coding: utf-8 -*-
"""High-fidelity Chinese prose overrides for D36-086 key paragraphs."""
import json, re

OVERRIDES = {}
def set_tr(slug, bid, zh):
    OVERRIDES[(slug, bid)] = zh

def R(slug):
    return {b['id']: b['en'] for b in json.load(open(f'data/books/astronomy-2e/pages/{slug}.json'))['blocks']}

def full(slug, bid, zh):
    set_tr(slug, bid, zh)

def replace_en(slug, bid, pairs, wrapper=None):
    en = R(slug)[bid]
    z = en
    for a, b in pairs:
        assert a in z, (slug, bid, a[:80], z[:200])
        z = z.replace(a, b)
    if wrapper: z = wrapper(z)
    set_tr(slug, bid, z)

def keep_tags(en, mapping):
    """Replace each exact English substring in en with Chinese, preserving tags."""
    z = en
    for a, b in mapping.items():
        assert a in z, (a[:80], z[:200])
        z = z.replace(a, b)
    return z

# ============ 27.1 ============
S = '27-1-quasars'
B = R(S)
full(S, 'fs-id1163975719048', '''<ul id="fs-id1163975719048">
<li>描述类星体是如何被发现的</li>
<li>解释天文学家如何确定类星体确实位于其红移所暗示的距离上</li>
<li>论证类星体产生的巨大能量来自极小的空间区域这一说法</li></ul>''')
full(S, 'fs-id1163975669794', '<p id="fs-id1163975669794">“<span data-type="term" class="no-emphasis" id="term-00001" group-by="q">类星体</span>”（quasar）一词最初是“类星射电源”（quasi-stellar radio sources）的简称（这里“类星”意为“类似恒星”）。20 世纪 50 年代，人们利用二战剩余的雷达设备，发现了一些像恒星一样呈点状的射电源。尽管几乎没有天文学家预料到，天空中竟布满了强烈的射电波源。随着新型射电望远镜成像能力的提高，科学家发现其中一些射电源与暗淡的蓝色“恒星”位置重合。银河系中已知的任何恒星都不会发出如此强大的射电辐射。那么，这些“类星射电源”究竟是什么呢？</p>')
full(S, 'blk-00003', '<h3 data-type="title">\n    <span class="os-text">红移：解开类星体之谜的钥匙</span></h3>')
full(S, 'fs-id1163974244009', '<p id="fs-id1163974244009">答案来自天文学家获取的两颗暗淡蓝色“恒星”的可见光光谱，它们是强射电波源（<a href="#OSC_Astro_27_01_Quasar">图 27.2</a>）。这些射电“恒星”的光谱反而让谜团更深：它们具有发射线，而天文学家起初无法将这些谱线与任何已知物质对应起来。到 20 世纪 60 年代，天文学家已有数十年在光谱中辨认元素与化合物的经验，因此本应能够识别这些谱线。</p>')
