# -*- coding: utf-8 -*-
"""D078: Chapter 8 key terms, summary, further exploration."""
import sys, re
sys.path.insert(0, 'tools/translations')
from d078_common import *

# ---------- 8-key-terms ----------
s = '8-key-terms'
b = {k: v['en'] for k, v in by(s).items()}
z = {f'title-{s}': title_block(s, '关键术语'), 'blk-00001': h2_cookbook_zh('关键术语')}
GL = [
 ('bar', '巴', '作用于 1 平方米面积上的 100000 牛顿力；地球海平面大气平均压强为 1.013 巴'),
 ('basalt', '玄武岩', '熔岩冷却形成的火成岩；构成地球大部分大洋地壳，也见于经历广泛火山活动的其他行星'),
 ('convection', '对流', '气体或液体中较热、密度较小物质上升而较冷、密度较大物质在重力下下沉所引起的运动，因而实现热量传递'),
 ('core', '核心', '行星中心部分，由密度较高物质组成'),
 ('crust', '地壳', '类地行星的外层'),
 ('fault', '断层', '地质学中行星地壳中的裂缝或断裂，可沿其发生滑动或错动，并伴随地震活动'),
 ('granite', '花岗岩', '构成地球大部分大陆地壳的一类火成硅酸盐岩'),
 ('greenhouse effect', '温室效应', '行星表面附近对红外辐射的覆盖（吸收）作用——例如由大气中的 CO₂ 造成'),
 ('greenhouse gas', '温室气体', '大气中能吸收并发射热红外波段辐射的气体；地球上主要包括二氧化碳、甲烷和水汽'),
 ('igneous rock', '火成岩', '由熔融状态冷却形成的岩石'),
 ('magnetosphere', '磁层', '行星周围其本征磁场主导太阳风所携带行星际磁场的区域；因此也是带电粒子可被行星磁场俘获的区域'),
 ('mantle', '地幔', '地球内部最大的部分，位于地壳与地核之间'),
 ('mass extinction', '大灭绝', '化石记录中大量物种突然消失，并在后续地层中被新物种化石取代；大灭绝是环境灾难性变化的标志，例如可能由地球遭大型撞击造成'),
 ('metamorphic rock', '变质岩', '在高温高压下经物理化学改造（未熔融）形成的岩石'),
 ('ozone', '臭氧', '（O₃）含三个氧原子而非通常两个氧原子的较重氧分子'),
 ('photosynthesis', '光合作用', '一些生物利用阳光制造储存能量的产物（如碳水化合物）并释放氧气作为副产物的复杂化学反应序列'),
 ('plate tectonics', '板块构造', '行星外层分段或板块在下方地幔之上运动的现象'),
 ('primitive rock', '原始岩石', '未经历高温高压、因而仍代表太阳星云原始凝聚物质的岩石'),
 ('rift zone', '裂谷带', '地质学上地壳被内力撕裂之处，通常与地幔新物质注入及构造板块缓慢分离相关'),
 ('sedimentary rock', '沉积岩', '由细颗粒物质（如火成岩碎屑或生物外壳）沉积并胶结形成的岩石'),
 ('seismic wave', '地震波', '在地球或其他天体内部传播的振动；在地球上通常由地震引起'),
 ('stratosphere', '平流层', '地球大气中位于对流层之上、电离层之下的圈层'),
 ('subduction', '俯冲', '地球地壳板块边缘向另一板块下方地幔 sideways 及向下运动'),
 ('troposphere', '对流层', '地球大气最底层，大部分天气现象发生于此'),
 ('volcano', '火山', '行星地幔物质喷发至表面的地点'),
]
for bid, blk in b.items():
    if bid.startswith('title-') or bid == 'blk-00001': continue
    mt = re.search(r'<dt>([\s\S]*?)</dt>', blk)
    term = mt.group(1)
    for en_t, zh_t, zh_d in GL:
        if term == en_t:
            z[bid] = dl_zh(blk, zh_t, zh_d)
            break
    else: raise AssertionError('unmapped: ' + term)
save(s, '关键术语', z)

# ---------- 8-summary ----------
s = '8-summary'
b = {k: v['en'] for k, v in by(s).items()}
z = {
 f'title-{s}': title_block(s, '本章小结'),
 'blk-00001': h2_cookbook_zh('本章小结'),
 'fs-id1164754899150': p('fs-id1164754899150', '地球是类地行星的原型。其内部控制与结构通过地震波探测：地球具有金属核与硅酸盐地幔；外层地壳主要由大洋玄武岩与大陆花岗岩构成。产生于地核的全球磁场形成地球磁层，可俘获带电原子粒子。'),
 'fs-id1170326318517': p('fs-id1170326318517', '类地岩石可分为火成岩、沉积岩与变质岩；第四类原始岩石在地球上已不存在。地球地质以板块构造为主导：地壳板块随地幔对流缓慢移动，其地表表现包括大陆漂移、洋底循环、造山、裂谷带、俯冲带、断层、地震以及内部熔岩的火山喷发。'),
 'fs-id1170326242686': p('fs-id1170326242686', '大气地表压强为 1 巴，主要由 N₂ 与 O₂ 组成，另有 H₂O、CO₂、O₃ 等重要痕量气体。其结构分为对流层、平流层、中间层与电离层。改变大气组成也会影响温度。大气环流（天气）由季节性变化的阳光输入驱动；许多更长期的气候变化（如冰期）则与行星轨道及自转轴倾角变化有关。'),
 'fs-id1170322670092': p('fs-id1170322670092', '生命起源于大气缺乏 O₂、以 CO₂ 为主的时代。后来光合作用产生了游离氧与臭氧。现代基因组分析使我们得以看清地球上众多物种之间的亲缘关系。大气中的 CO₂ 与甲烷通过温室效应加热地表；化石燃料燃烧与冻结甲烷释放导致大气 CO₂ 增加，正引起全球变暖。'),
 'fs-id1170323854379': p('fs-id1170323854379', '地球与月球及其他行星一样，受到宇宙碎屑撞击影响，较近例子包括陨石坑与通古斯大爆炸。更大规模的撞击被认为与若干次大灭绝有关，其中包括 6500 万年前白垩纪末灭绝恐龙及众多其他物种的大撞击。如今天文学家正努力提前预测下一次撞击，其他科学家则研究撞击对地球生命演化与多样性的影响。'),
}
save(s, '本章小结', z)

# ---------- 8-for-further-exploration ----------
s = '8-for-further-exploration'
b = {k: v['en'] for k, v in by(s).items()}
z = {f'title-{s}': title_block(s, '延伸阅读'), 'blk-00001': h2_cookbook_zh('延伸阅读')}
HD = {'Articles':'文章','Books':'书籍','Videos':'视频','Websites':'网站','Earth':'地球','Life':'生命','Climate':'气候','Asteroids':'小行星','Impacts':'撞击'}
for bid, blk in b.items():
    if bid.startswith('title-') or bid == 'blk-00001': continue
    if re.match(r'<h[34]', blk):
        t = re.sub(r'<[^>]+>', '', blk).strip()
        zh = HD.get(t, t)
        z[bid] = re.sub(r'(<h[34][^>]*>)([\s\S]*?)(</h[34]>)', lambda m: m.group(1)+zh+m.group(3), blk)
    else:
        z[bid] = local(blk)
save(s, '延伸阅读', z)
