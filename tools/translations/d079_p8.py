# -*- coding: utf-8 -*-
"""D36-079 patch part 8: further exploration headings/entries, collaborative activities."""
import sys, re, json
sys.path.insert(0, 'tools/translations')
from d079_patch import P, p, h3, h4, ul, prob, fig, dl

B = lambda s: {b['id']: b['en'] for b in json.load(open(f'data/books/astronomy-2e/pages/{s}.json'))['blocks']}

# ===== 8-collaborative-group-activities =====
P('8-collaborative-group-activities', {
 'fs-id1170323796324': '<ol id="fs-id1170323796324" type="A">\n<li>既然我们能预测俯冲带与断层沿线会发生大量地壳运动，为什么仍有那么多人住在那里？是否应设法劝阻人们迁居这些区域？你的小组会提供什么诱因鼓励搬迁？费用由谁承担？（注意：本书两位原作者就住在圣安德烈亚斯断层与海沃德断层附近；如果他们写完这一章仍未搬家，其他人搬走的可能性有多大？）阅读关于阿尔弗雷德·魏格纳与板块构造的专题框后，讨论他的想法为何没有立刻被科学家接受。结合本课程及其他科学课程所学，还能举出哪些如今已被接受、但起初饱受争议的科学观点？</li></ol>',
})

# ===== 9-for-further-exploration =====
s = '9-for-further-exploration'; b = B(s)
m9 = {
 'blk-00003': h3('文章'), 'blk-00005': h4('月球'), 'blk-00007': h4('网站'),
 'blk-00009': h4('视频'), 'blk-00011': h4('水星'),
}
MONTHS = {'January':'1 月','February':'2 月','March':'3 月','April':'4 月','May':'5 月','June':'6 月',
          'July':'7 月','August':'8 月','September':'9 月','October':'10 月','November':'11 月','December':'12 月'}
def ref_entry(en):
    if 'http' in en:
        parts = re.split(r'(<a\b[^>]*>[\s\S]*?</a>|https?://[^\s<>"]+)', en)
        z = ''.join(x if ('http' in x or x.startswith('<')) else C.gloss_text(x) for x in parts)
        return C.local(z)
    z = re.sub(r'(<em[^>]*>)([\s\S]*?)(</em>)',
               lambda m: m.group(1) + ('《天空与望远镜》' if 'Sky' in m.group(2) else '《天文学》' if 'Astronomy' in m.group(2) else m.group(2)) + m.group(3), en)
    for mon, zhm in MONTHS.items():
        z = re.sub(r'\b' + mon + r'\b', zhm, z)
    return C.local(C.tr_html(z))

import d079_core as C
for bid, en in b.items():
    if bid in m9: continue
    m9[bid] = ref_entry(en)
P(s, m9)

# ===== 9-collaborative-group-activities =====
P('9-collaborative-group-activities', {
 'fs-id1170326204948': '<ol id="fs-id1170326204948" type="A">\n<li>我们提到，如今地球上没有哪个国家具备将人类送上月球的能力，尽管美国曾将 12 名宇航员送上月面。你的小组对此有何看法？是否应继续开展载人太空探索？是否应在月球建立居所？是否应前往火星？人类是否“注定要走向太空”？无论持何种立场，请列出支持该立场的论据与事实。许多学生读到月球起源的大碰撞假说后都深受吸引，并好奇为何不能举出更多直接证据。请小组列出：为什么我们在地球上找不到形成月球那次大碰撞的任何痕迹？我们讨论过，月壤中混入的冰很可能由彗星带来；请列举支持这一观点的所有理由，并思考其他可能的来源（如太阳风、月火山喷发）。</li></ol>',
})

# ===== 10-for-further-exploration =====
s = '10-for-further-exploration'; b = B(s)
m10 = {'blk-00003': h3('文章'), 'blk-00005': h4('金星'), 'blk-00007': h4('网站'), 'blk-00009': h4('视频')}
for bid, en in b.items():
    if bid in m10: continue
    m10[bid] = ref_entry(en)
P(s, m10)
