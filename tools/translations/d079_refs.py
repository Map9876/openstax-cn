# -*- coding: utf-8 -*-
"""D36-079 延伸阅读条目逐条中文译注（保留作者、题名与链接）。"""
import sys, re, json
sys.path.insert(0, 'tools/translations')
from d079_patch import P, C
B = lambda slug: {b['id']: b['en'] for b in json.load(open(f'data/books/astronomy-2e/pages/{slug}.json'))['blocks']}

def art(bid, en, zhdesc):
    """作者与英文题名保留，期刊名与卷期保留，中文简介替换句尾描述。"""
    z = re.sub(r'(<em[^>]*>)([\s\S]*?)(</em>)',
               lambda x: x.group(1) + ('《天空与望远镜》' if 'Sky' in x.group(2) else '《天文学》') + x.group(3), en)
    z = re.sub(r'\(([A-Za-z]+) (\d{4})\)',
               lambda x: f'（{MON.get(x.group(1), x.group(1))} {x.group(2)}）', z)
    z = re.sub(r'\s+\d+\.?\s*', '，第 ', z, count=1) if False else z
    m2 = re.search(r'(</em>\s*（\d+\s+月\s+\d{4}）\s*:\s*\d+\.?)\s*[\s\S]*$', z)
    assert m2, (bid, z[:250])
    P('9-for-further-exploration', {bid: z[:m2.end(1)] + zhdesc})

MON = {'January':'1 月','February':'2 月','March':'3 月','April':'4 月','May':'5 月','June':'6 月',
       'July':'7 月','August':'8 月','September':'9 月','October':'10 月','November':'11 月','December':'12 月'}

B9 = B('9-for-further-exploration')
art('para-00001', B9['para-00001'], '探讨月球起源大碰撞假说的细节。')
art('para-00002', B9['para-00002'], '介绍 LCROSS 任务撞击月球的结果及我们的收获。')
art('para-00048', B9['para-00048'], '介绍正在筹划的未来公共与私营月球任务。')
art('para-00003', B9['para-00003'], '介绍我们对月尘及其可能造成的危害的认识。')
art('para-00004', B9['para-00004'], '关于大碰撞假说的介绍。')
art('para-00005', B9['para-00005'], '介绍在月球阴影撞击坑中寻找水冰的任务。')
art('para-00006', B9['para-00006'], '梳理月球演化的清晰时间线，并讲述我们如何逐步认识其内部结构。')
art('para-00007', B9['para-00007'], '对宇航员的访谈，并附首次登月任务的摘要与影像。')
art('para-00008', B9['para-00008'], '介绍月球 3 号与现代探测所揭示的月球背面。')
art('para-00009', B9['para-00009'], '日本月球探测任务（辉夜姬号）携高清电视相机取得的成果。')
art('para-00010', B9['para-00010'], '回顾从早期望远镜到今天测绘月球的历史。')
art('para-00011', B9['para-00011'], '精彩讨论月岩如何揭示月球的组成、年龄与起源。')
art('para-00012', B9['para-00012'], '介绍阿波罗月岩分析带来的科学发现。')
art('para-00013', B9['para-00013'], '介绍中国嫦娥五号前往风暴洋采样及样品返回的意义。')
art('para-00014', B9['para-00014'], '介绍月球勘测轨道探测器仪器所得结果，并概述月球水的问题。')
art('para-00015', B9['para-00015'], '介绍贝皮科伦坡任务将如何深化我们对这颗极端行星的认识。')
art('para-00016', B9['para-00016'], '介绍我们已知的水星知识以及贝皮科伦坡任务的进一步探测目标。')
art('para-00017', B9['para-00017'], '四页图文介绍，包含信使号探测器绘制的水星全图。')
art('para-00018', B9['para-00018'], '概述信使号任务成果，尤其是极地撞击坑中的冰。')
art('para-00019', B9['para-00019'], '介绍夏帕雷利对水星表面暗斑的观测史。')
art('para-00020', B9['para-00020'], '水星观测史，以及业余天文学家能够作出的贡献。')

def link(slug, bid, en, zhname, zhdesc):
    """保留链接标签与 URL，中文译出条目名与简介。"""
    a = re.search(r'(<a\b[^>]*>[\s\S]*?</a>)', en)
    assert a, (slug, bid, en[:200])
    z = f'<p id="{bid}">{zhname}：{a.group(1)}'
    if zhdesc: z += '。' + zhdesc
    z += '</p>'
    P(slug, {bid: C.local(z)})

L9 = [
 ('para-00022','《阿波罗月面日志》','包含资料、访谈、地图、照片、视频与音频片段，以及各次阿波罗登月任务的更多信息'),
 ('para-00023','月球与行星研究所','月球任务与时间线概览'),
 ('para-00024','月球勘测轨道探测器任务页',''),
 ('para-00025','NASA 阿尔忒弥斯任务页',''),
 ('para-00026','NASA 数据中心网站（月球）',''),
 ('para-00027','九大行星网站（月球）',''),
 ('para-00028','行星学会网站（月球）',''),
 ('para-00029','中国月球探测工程',''),
 ('para-00030','《奔向月球》','配合 PBS 关于阿波罗登月及其意义的节目而设的网页'),
 ('para-00031','NASA 科学网站（月球）',''),
 ('para-00032','《天空与望远镜》杂志月球观测指南与文章',''),
 ('para-00033','贝皮科伦坡任务页（欧洲空间局）',''),
 ('para-00034','信使号任务网站',''),
 ('para-00035','NASA 数据中心网站（水星）',''),
 ('para-00036','九大行星网站（水星）',''),
 ('para-00037','行星学会网站（水星）',''),
 ('para-00038','NASA 科学网站（水星）',''),
 ('para-00039','月球的演化','由月球勘测轨道探测器团队制作，追溯月球自起源至今的演化（2:53）'),
 ('para-00040','探索月球上水的存在','由天文学家吉姆·格林解说，介绍 LCROSS 任务如何探测到水及未来利用前景（4:01）'),
 ('para-00041','登月：骗局还是事实','格里菲斯天文台的劳拉·丹利与帕特里克·索解释我们如何确知阿波罗登月真实发生（32:08；6:00 起）'),
 ('para-00042','月球漫游','基于月球勘测轨道探测器图像与数据的解说导览（4:56）'),
 ('para-00043','月球上的水','简要概述 LCROSS 任务如何发现月球上的水及水的可能来源（1:38）'),
 ('para-00044','月球从何而来','精彩再现并解释月球起源的大碰撞理论，空间科学家玛吉·阿德林-波科克解说（3:06）'),
 ('para-00045','水星：灼热的行星（BBC 地球科学视频）','讨论水星与信使号任务（10:21）'),
 ('para-00046','信使号呈现的水星','黑白影像展示旋转的水星球体，呈现信使号任务细节并配乐（0:50）'),
 ('para-00047','水星这颗行星（欧洲空间局）','介绍我们已知的水星及贝皮科伦坡任务的探测目标（3:13）'),
]
for bid, name, desc in L9:
    link('9-for-further-exploration', bid, B9[bid], name, desc)

B10 = B('10-for-further-exploration')
L10 = [
 ('para-00001','麦哲伦号金星雷达成图成果汇编','NASA 2012 年汇编的若干金星地貌飞越影像，无解说、仅配乐；为清晰起见地貌高度作了夸张处理（3:00）'),
 ('para-00002','麦哲伦号绘制金星','2011 年 BBC 电视片段，埃伦·斯托凡博士讲解金星雷达图像及其意义（3:00）'),
 ('para-00003','麦哲伦号金星雷达图','喷气推进实验室制作的六处金星区域飞越影像，配说明文字与音乐（8:00）'),
 ('para-00004','金星：最致命的行星','《国家地理》关于金星表面与大气的概要介绍（2:00）'),
 ('para-00005','近距离看金星','欧洲空间局金星快车任务成果的 2014 年概要（3:00）'),
]
for bid, name, desc in L10:
    link('10-for-further-exploration', bid, B10[bid], name, desc)

# 10-for-further-exploration 的标题块
P('10-for-further-exploration', {
 'title-10-for-further-exploration': '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">延伸阅读</span></h2>',
 'blk-00001': '<h2 data-type="document-title" data-rex-keep="true">\n    <span class="os-text">延伸阅读</span></h2>',
})
