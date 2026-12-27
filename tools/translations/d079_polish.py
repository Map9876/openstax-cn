# -*- coding: utf-8 -*-
"""D36-079 残留英文自然语序修订（针对未逐句覆盖的段落与书目条目）。"""
import sys, re, json
sys.path.insert(0, 'tools/translations')
from d079_patch import P, p, prob, C

B = lambda s: {b['id']: b['en'] for b in json.load(open(f'data/books/astronomy-2e/pages/{s}.json'))['blocks']}

# 10-1 洛厄尔段落
P('10-1-the-nearest-planets-an-overview', {
 'fs-id1168048258108': p('fs-id1168048258108', '1894 年，在哈佛大学天文学家的帮助下、但主要依靠自有资金，洛厄尔在亚利桑那州弗拉格斯塔夫一处高海拔台地建起了天文台；他希望那里视宁度足够清晰，能以前所未有的细节看清火星。他与助手很快积累了大量绘图与地图，宣称上面存在由智慧生命开凿的广阔“运河”网络。'),
 'fs-id1168048274036': p('fs-id1168048274036', '相比之下，火星相当小，质量仅为地球的 0.11 倍；金星却几乎与地球是孪生兄弟，质量约 0.82 倍、半径约 0.95 倍。然而这两颗近邻的命运却天差地别。'),
})

# 10-5 水的稳定性与《火星救援》
P('10-5-water-and-life-on-mars', {
 'fs-id1168047457082': p('fs-id1168047457082', '火星风究竟能有多强，在 2015 年热门电影《火星救援》中扮演了重要角色：影片主角因沙尘暴被埋在沙中，被迫撤离，以免飞船受损。天文学家指出，火星风不可能像影片中那样强大到掀翻或掩埋重型设备——稀薄大气中风的推力远小于地球。'),
 'fs-id1168047848755': p('fs-id1168047848755', '尽管火星大气含有少量水汽与偶发的水冰云，液态水在现今火星条件下并不稳定。部分原因是行星温度太低；但即便晴朗夏日午后温度升到冰点以上，极低的气压仍使液态水无法在地表存在（除最低洼处外）。在低于 0.006 巴的压强下，水的沸点低至接近或低于冰点，因此纯水会直接沸腾并冻结。含盐卤水虽可降低冰点、提高沸点，但能否在近地表长期保持稳定仍有争议。'),
 'fs-id1168047821388': p('fs-id1168047821388', '火星大气中可形成数种云：由水冰微粒构成的高层薄云、冬季极区上空的干冰云，以及遍布全球的尘埃云。'),
 'fs-id1168047340648': p('fs-id1168047340648', '火星今日大气极其稀薄，平均地表压强仅约 0.006 巴，不到地球海平面压强的 1%；主要成分是二氧化碳（约 95%），另有少量氮气与氩气。'),
 'fs-id1168047690515': p('fs-id1168047690515', '火星上的风虽可达很高速度，但由于大气密度极低，施加的力远小于地球同速风，很难直接掀翻重物，却足以卷起细尘并形成全球性沙尘暴。'),
})

# 9-5 残留英语段落
P('9-5-mercury', {
 'fs-id1170323907842': p('fs-id1170323907842', '在卡洛里盆地一带，日出时水星距太阳最远；随后它加速接近近日点，太阳在天空中视直径明显增大，并因公转超过自转而短暂逆行。'),
})

# 9-for-further-exploration / 10-for-further-exploration 书目按作者-题名-期刊-年份-中文简介重排
MON = {'January':'1 月','February':'2 月','March':'3 月','April':'4 月','May':'5 月','June':'6 月',
       'July':'7 月','August':'8 月','September':'9 月','October':'10 月','November':'11 月','December':'12 月'}
def bib(en):
    # 取出期刊斜体标记与年份月份，翻译描述句
    z = re.sub(r'(<em[^>]*>)([\s\S]*?)(</em>)',
               lambda m: m.group(1) + ('《天空与望远镜》' if 'Sky' in m.group(2) else '《天文学》' if 'Astronomy' in m.group(2) else m.group(2)) + m.group(3), en)
    for mon, zh in MON.items(): z = re.sub(r'\b'+mon+r'\b', zh, z)
    for a, b in [('(','（'),(')',')')]: pass
    # 翻译句首后的说明文字（句点后、期刊年份之后）
    m = re.search(r'(</em>|\d{4}\)\s*:\s*\d+\.?)\s*([\s\S]*)$', z)
    if m and m.group(2).strip():
        desc = C.gloss_text(m.group(2))
        # 去掉明显残余英文虚词
        desc = re.sub(r'^(在|关于|的)?\s*', '', desc)
        z = z[:m.start(2)] + desc
    return C.local(z)

for slug in ['9-for-further-exploration','10-for-further-exploration']:
    b = B(slug)
    m = {}
    for bid, en in b.items():
        if bid.startswith('para-') and 'http' not in en:
            m[bid] = bib(en)
    P(slug, m)
