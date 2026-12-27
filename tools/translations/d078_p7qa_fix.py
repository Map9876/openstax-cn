# -*- coding: utf-8 -*-
"""D078: Chapter 7 QA & summaries (exact stems)."""
import sys, re
sys.path.insert(0, 'tools/translations')
from d078_common import *

# ---------- 7-summary ----------
s = '7-summary'
b = {k: v['en'] for k, v in by(s).items()}
z = {
 f'title-{s}': title_block(s, '本章小结'),
 'blk-00001': h2_cookbook_zh('本章小结'),
 'fs-id1170326052028': p('fs-id1170326052028', '我们的太阳系目前由太阳、八颗行星、五颗矮行星、约 430 颗已知卫星以及大量较小天体组成。行星可分为内类地行星与外巨行星两组。冥王星、阋神星、妊神星与鸟神星不属任一组；作为冰质矮行星，它们存在于主行星系边缘的冰的世界。巨行星主要由液体与气体构成。太阳系较小成员包括小行星（含矮行星谷神星），即主要位于火星与木星之间的岩质金属天体；彗星，主要由冻结气体构成、一般在远离太阳处绕行；以及无数更小的宇宙尘埃颗粒。流星体若穿过大气幸存并落到地球，便称为陨石。'),
 'fs-id1170325070413': p('fs-id1170325070413', '巨行星拥有约为地球质量十倍的致密核心，外覆氢与氦层。类地行星主要由岩石与金属构成，曾经熔融，因而发生分异（密度较大物质沉向中心）。月球组成类似类地行星，但绕巨行星运行的大多数其他卫星含大量冻结冰。一般而言，离太阳越近的世界表面温度越高。类地行星表面受到来自太空的撞击与程度不一的地质活动改造。'),
 'fs-id1170326322609': p('fs-id1170326322609', '太阳系天体表面年龄可通过数撞击坑估计：同一世界上撞击坑更密的区域通常更古老。也可利用含放射性元素的岩石样品，测定岩石所在岩层最后一次凝固至今的时间。放射性元素的半衰期是样品中一半发生衰变所需时间；通过比较剩余放射性元素与已生成衰变产物的比例，可推算经历了多少个半衰期。据此我们估计月球与地球年龄约 45 亿年。'),
 'fs-id1170325053943': p('fs-id1170325053943', '行星间的规律性使天文学家推测：太阳与行星共同形成于一团巨大旋转气体尘埃云，即太阳星云。天文观测在其他恒星周围也发现极为相似的星周盘。在太阳星云中，物质先聚集成星子，其中许多再汇聚形成行星与卫星，余下者仍以彗星与小行星形式可见。很可能所有行星系都以类似方式形成，但许多系外行星系沿截然不同的路径演化，正如我们将在<a href="14-thinking-ahead" aria-label="转到宇宙样品与太阳系起源" data-page-slug="14-thinking-ahead" data-page-uuid="821ee95d-a7c5-44fc-9a15-c6aadaaa8b51" data-page-fragment="">宇宙样品与太阳系起源</a>中所见。'),
}
save(s, '本章小结', z)

# ---------- 7-review-questions ----------
s = '7-review-questions'
b = {k: v['en'] for k, v in by(s).items()}
stems = [
 '金星反向自转，天王星与冥王星绕几乎横躺的轴自转。根据本章所学太阳系小天体运动与行星表面知识，这些奇特自转可能是什么原因造成的？',
 '分异天体与未分异天体有何区别？这如何影响天体在太阳系整个年龄中保持热量的能力？',
 '行星要保留大气需要什么条件？大气如何影响行星表面以及生命存在的可能性？',
 '哪类行星拥有的卫星最多？这些卫星可能源自何处？',
 '流星（meteor）与陨石（meteorite）有何区别？',
 '解释我们认为类地行星为何是岩质且气体少于巨行星。',
 '所有行星系都与我们太阳系一样吗？',
 '什么是比较行星学？它为何对天文学家有用？',
 '人类登上月球表面，使我们对月球及地月系统的认识发生了哪些改变？',
 '如果地球遭地外天体撞击，该天体可能来自太阳系何处？我们如何判断其来源区域？',
 '列举若干理由，说明为何近几十年行星研究比其他天文学分支进展更快。',
 '设想你是下一世纪的旅行代理人。一位古怪的亿万富翁请你安排一趟“太阳系吉尼斯纪录”之旅。依据本章及附录 F、附录 G，你会带他去哪里寻找以下各项：',
 '太阳系中的世界有哪些共同特征，使天文学家相信它们都由同一“母云”（太阳星云）形成？',
 '类地行星与巨行星有何不同？尽可能多列举几个方面。',
 '为何月球撞击坑众多而地球很少？',
 '小行星与彗星有何区别？',
 '地球的月球与巨行星的大卫星在哪些方面不同？为什么？',
 '你会去哪里寻找太阳系形成时遗留的“原始”星子？',
 '描述我们如何利用放射性元素及其衰变产物测定岩石样品年龄。这是否必然等于样品所属整个世界的年龄？请解释。',
 '太阳星云是什么样子？太阳为何在其中心形成？',
]
z = {f'title-{s}': title_block(s, '复习问题'), 'blk-00001': h3_title_zh('复习问题')}
ids = [k for k, v in b.items() if 'data-type="problem"' in v]
assert len(ids) == len(stems)
for bid, stem in zip(ids, stems):
    z[bid] = prob_zh(b[bid], stem)
save(s, '复习问题', z)

# ---------- 7-thought-questions ----------
s = '7-thought-questions'
b = {k: v['en'] for k, v in by(s).items()}
APPENDIX_F = '<a href="f-physical-and-orbital-data-for-the-planets" aria-label="转到附录 F" data-page-slug="f-physical-and-orbital-data-for-the-planets" data-page-uuid="b88f5bbe-31c9-4a24-8920-0c55689a6142" data-page-fragment="">附录 F</a>'
APPENDIX_G = '<a href="g-selected-moons-of-the-planets" aria-label="转到附录 G" data-page-slug="g-selected-moons-of-the-planets" data-page-uuid="bc5da890-ed3e-44f7-a950-26bd9074ca62" data-page-fragment="">附录 G</a>'
stems = [
 '研究其他恒星能让我们对自身太阳系的形成了解些什么？请解释。',
 '本章前面把太阳系按比例建模，令地球距太阳约一个街区。若制作一个与你的身高相配的太阳系距离模型，太阳在头顶、冥王星在脚底，哪颗行星会靠近你的腰部？类地行星区域会向下延伸到哪里？',
 '季节源于行星自转轴相对轨道面法线的倾斜。例如地球轴倾角为 23.4°（' + APPENDIX_F + '）。仅依据倾角信息，哪些行星可能有与地球类似的季节循环（虽因公转周期不同而长短不同）？',
 '再次利用' + APPENDIX_F + '，哪些行星可能没有显著季节活动？为什么？',
 '再次利用' + APPENDIX_F + '，哪些行星可能有极端季节？为什么？',
 '利用大学图书馆或互联网的天文资源，找出三个其他世界各五处以真实人物命名的地貌。用一两句话描述每个人及其对科学或人类思想进步的贡献。',
 '解释为何金星发生了分异，而小行星带中平淡无奇的小天体 Fraknoi 却没有。',
 '你预期金星表面单位面积的撞击坑数量会与火星一样多吗？为什么？',
 '采访 20 位未修天文学课程的人，问他们能否说出一位在世天文学家的名字。有多大比例能答出？如今公众最熟知的在世天文学家通常是尼尔·德格拉斯·泰森。他为何比多数天文学家更出名？若改问电影明星或职业篮球运动员，结果会有何不同？',
 '利用' + APPENDIX_G + '填写下表，按距木星由近及远描述木星四颗伽利略卫星的特征。' + local(re.search(r'(<div class="os-table"[\s\S]*?</table></div>)', b['fs-id1170325246056']).group(1) + '</p>') + '这一系统常被称为迷你太阳系。为何如此？若木星代表太阳、伽利略卫星代表行星，哪些卫星可视为更偏类地、哪些更像气/冰巨行星？为什么？（提示：用表中数值辅助说明分类。）',
]
z = {f'title-{s}': title_block(s, '思考问题'), 'blk-00001': h3_title_zh('思考问题')}
ids = [k for k, v in b.items() if 'data-type="problem"' in v]
assert len(ids) == len(stems)
for bid, stem in zip(ids, stems):
    z[bid] = prob_zh(b[bid], stem)
save(s, '思考问题', z)

# ---------- 7-figuring-for-yourself ----------
s = '7-figuring-for-yourself'
b = {k: v['en'] for k, v in by(s).items()}
stems = [
 '计算木星的平均密度，写出计算过程。它比地球密度大还是小？为什么？',
 '计算土星的平均密度，写出计算过程。它与水的密度相比如何？解释为何会这样。',
 '木星卫星木卫二的密度是多少（卫星数据见' + APPENDIX_G + '）？写出计算过程。',
 '查阅' + APPENDIX_F + '与' + APPENDIX_G + '，指出哪颗卫星的直径占其所绕行星或矮行星直径的比例最大。',
 '巴纳德星是距我们第二近的恒星，约 56 万亿（56×10<sup>12</sup>）千米远。用<a href="7-1-overview-of-our-planetary-system" aria-label="转到太阳系概览" data-page-slug="7-1-overview-of-our-planetary-system" data-page-uuid="c9239bd9-a44b-4187-a3f9-d0a5511b45e4" data-page-fragment="">太阳系概览</a>中的比例模型，算出它在模型中应有多远。',
 '某放射性核素半衰期为 ' + tag_text(b['fs-id1170325236170'], 'math') + ' 年。假设一块岩石（比如某小行星中的）在太阳系形成后立即凝固，今天岩石中大约还剩几分之几该放射性元素？',
]
z = {f'title-{s}': title_block(s, '为自己计算'), 'blk-00001': h3_title_zh('为自己计算')}
ids = [k for k, v in b.items() if 'data-type="problem"' in v]
assert len(ids) == len(stems), (len(ids), len(stems))
for bid, stem in zip(ids, stems):
    z[bid] = prob_zh(b[bid], stem)
save(s, '为自己计算', z)
