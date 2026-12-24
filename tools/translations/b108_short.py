# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, 'tools/translations')
from b108_core import *

S = '13-visual-connection-questions'
d = load(S)
by = {f'title-{S}': '<h2 data-type="document-title"><span class="os-number">13</span> <span class="os-text">图文关联题</span></h2>',
      'blk-00001': '<h2 data-type="document-title" data-rex-keep="true"><span class="os-text">图文关联题</span></h2>'}
by['fs-idp46470720'] = PQ(d['blocks'][2]['en'], '@@FIG@@ 下列哪项说法正确？', [
 '革兰氏阳性菌具有由肽聚糖构成的单一细胞壁。',
 '革兰氏阳性菌具有外膜。',
 '革兰氏阴性菌细胞壁较厚，革兰氏阳性菌细胞壁较薄。',
 '革兰氏阴性菌细胞壁由肽聚糖构成，而革兰氏阳性菌细胞壁由磷脂构成。'])
save(S, '图文关联题', by)

S = '13-review-questions'
d = load(S)
by = {f'title-{S}': '<h2 data-type="document-title"><span class="os-number">13</span> <span class="os-text">复习题</span></h2>',
      'blk-00001': '<h2 data-type="document-title" data-rex-keep="true"><span class="os-text">复习题</span></h2>'}
Q = {
 'fs-idm21355488': ('地球上最早的生命形式被认为是 _______。', ['单细胞植物', '原核生物', '昆虫', '恐龙等大型动物']),
 'fs-idp6677648': ('最早使大气含氧的生物是 _______。', ['蓝细菌', '光养生物', '厌氧生物', '以上皆是']),
 'fs-idp235403360': ('下列哪项由原核细胞构成？', ['细菌和真菌', '古菌和真菌', '原生生物和动物', '细菌和古菌']),
 'fs-idp77689104': ('原核生物染成革兰氏阳性或革兰氏阴性，是由于 _______ 的差异。', ['细胞壁', '细胞质', '细胞核', '染色体']),
 'fs-idp147718656': ('从化合物中获取能量的原核生物称为 _____。', ['光养生物', '营养缺陷型生物', '化养生物', '无机营养生物']),
 'fs-idp87171952': ('生物修复包括 _____。', ['利用能固氮的原核生物', '利用原核生物清除污染物', '利用原核生物作为天然肥料', '以上皆是']),
 'fs-idm136991216': ('哪一事件被认为促进了真核生物的演化？', ['全球变暖', '冰川作用', '火山活动', '大气含氧化']),
 'fs-idm160100048': ('线粒体最可能由 _____________ 演化而来。', ['光合蓝细菌', '细胞骨架成分', '好氧细菌', '膜增殖']),
 'fs-idp813872': ('能从死亡生物体中吸收营养的原生生物称为_____________。', ['光能自养生物', '自养生物', '腐生生物', '异养生物']),
 'fs-idm49456944': ('哪种寄生原生生物通过每代改变表面蛋白来逃避宿主免疫系统？', ['尾草履虫', '布氏锥虫', '恶性疟原虫', '致病疫霉']),
 'fs-idp105384960': ('真菌细胞壁中通常含有哪种多糖？', ['淀粉', '糖原', '几丁质', '纤维素']),
 'fs-idp113099024': ('描述真菌与树木根系紧密联合的术语是什么？', ['假根', '地衣', '菌根', '内生菌']),
}
for b in d['blocks'][2:]:
    stem, opts = Q[b['id']]
    by[b['id']] = PQ(b['en'], stem, opts)
save(S, '复习题', by)

S = '13-critical-thinking-questions'
d = load(S)
by = {f'title-{S}': '<h2 data-type="document-title"><span class="os-number">13</span> <span class="os-text">批判性思维题</span></h2>',
      'blk-00001': '<h2 data-type="document-title" data-rex-keep="true"><span class="os-text">批判性思维题</span></h2>'}
CT = {
 'fs-idp151250032': '请解释为何不加节制、过度使用抗生素会成为全球性的重大问题。',
 'fs-idp86706928': '你的朋友认为原核生物总是有害且致病的。你会如何向他解释这种看法是错误的？',
 'fs-idm166324592': '描述真核细胞起源的假说性步骤。',
 'fs-idm118475648': '杀灭按蚊会如何影响疟原虫？',
 'fs-idm134253024': '若不治疗，非洲昏睡病为何必然导致死亡？',
 'fs-idp86513744': '人类的浅表真菌病为何可能引发细菌感染？',
}
for b in d['blocks'][2:]:
    by[b['id']] = PQ(b['en'], CT[b['id']])
save(S, '批判性思维题', by)

S = '14-introduction'
d = load(S)
by = {f'title-{S}': '<h2 data-type="document-title"><span class="os-number">14</span> <span class="os-text">导言</span></h2>'}
by['fig-ch14_00_01'] = FIG(d['blocks'][1]['en'],
 '植物主宰着自然景观，并在人类社会中发挥着不可或缺的作用。（a）棕榈树生长于热带或亚热带气候；（b）小麦是世界上大部分地区的主要作物；（c）棉花的花产生可织成布料的纤维；（d）美丽的罂粟所含强效生物碱，既作为药物也作为危险成瘾毒品影响了人类生活。（图片来源 a：修改自「3BoysInSanDiego」／Wikimedia Commons 的作品；b：修改自美国农业部农业研究局 Stephen Ausmus 的作品；c：修改自 David Nance 的作品；d：修改自 Jolly Janner 的作品）',
 '四幅照片分别展示棕榈树、麦田、棉花花与罂粟花。')
by['blk-00001'] = '<h2 class="os-title">本章大纲</h2>'
by['blk-00003'] = toc_ul(d['blocks'][3]['en'],
 ['14.1 植物界', '14.2 无种子植物', '14.3 种子植物：裸子植物', '14.4 种子植物：被子植物'])
by['page_e3593a93-900c-4a51-8cd8-dc07de33d1ef_titlecreatedbycookbook'] = page_head(d['blocks'][4]['en'], '导言')
by['fs-idp64531696'] = P(d['blocks'][5]['en'],
 '植物在地球上生命的各个方面都发挥着不可或缺的作用：塑造地貌、影响气候并维系我们所知的生命。数千年来，人类社会一直依赖植物获取营养和药用化合物，以及木材、纸张、染料和纺织品等许多工业副产品。棕榈提供藤条、油脂和椰枣等原料；小麦种植用于养活人类和动物种群；棉铃花被采收，其纤维被制成衣物或造纸纸浆；艳丽的罂粟既作为观赏花卉，也是强效阿片类化合物的来源而备受重视。')
save(S, '导言', by)
