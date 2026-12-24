# -*- coding: utf-8 -*-
from s027_core import load, save, finish, audit
from s027_short import trans_headings

# 3-multiple-choice
slug = '3-multiple-choice'
d = load(slug)
B = {b['id']: b['en'] for b in d['blocks']}
z = trans_headings(d)
pairs = [
 # Q1
 ('Which of the following statements is false?', '下列哪项陈述是错误的？'),
 ('The synaptic communication process often fails because the vesicles are empty.', '突触通信过程常因囊泡为空而失败。'),
 ('Neurotransmitters become inactive in the presence of oxygen.', '神经递质在有氧条件下会失活。'),
 ('All neurotransmitters are catabolized after being released.', '所有神经递质在释放后都会被分解代谢。'),
 ('Neurotransmitters may be converted into inactive chemicals while being stored inside synaptic vesicles.', '神经递质在突触囊泡内储存时可能转化为无活性化学物质。'),
 # Q2
 ('The fusion of a synaptic vesicle at the axonal terminal requires:', '轴突末梢突触囊泡的融合需要：'),
 ('the action of voltage-dependent sodium channels.', '电压依赖性钠通道的作用。'),
 ('the inhibition of potassium channels.', '钾通道的抑制。'),
 ('the opening of voltage-dependent calcium channels.', '电压依赖性钙通道的开放。'),
 ('an elevation in the intracellular concentration of potassium ions.', '细胞内钾离子浓度升高。'),
 # Q3
 ('G-Protein coupled receptors are ________ that are ________.', 'G 蛋白偶联受体是 ________ 的 ________。'),
 ('lipids / ion channels', '脂质 / 离子通道'),
 ('part of a large family of proteins / linked to nearby ion channels', '一个庞大蛋白家族的成员 / 与邻近离子通道偶联'),
 ('mostly limited to limbic brain regions / used to prevent the fusion of synaptic vesicles', '主要局限于边缘脑区 / 用于阻止突触囊泡融合'),
 ('mostly postsynaptic / responsive to endocannabinoids', '主要为突触后 / 对内源性大麻素有反应'),
 # Q4
 ('The production of dopamine begins inside the ________ of the neuron with the production of ________.', '多巴胺的生成始于神经元的 ________，并首先生成 ________。'),
 ('cytoplasm / L-DOPA', '细胞质 / L-DOPA'), ('synaptic vesicle / L-DOPA', '突触囊泡 / L-DOPA'),
 ('cytoplasm / tyrosine', '细胞质 / 酪氨酸'), ('synaptic vesicle / norepinephrine', '突触囊泡 / 去甲肾上腺素'),
]
for b in d['blocks']:
    if b['id'] in z: continue
    s = b['en']
    for a, c in pairs:
        s = s.replace(a, c)
    z[b['id']] = s
save(slug, '选择题', finish(z, d))

# Full Chinese translation for all 24 questions and answer options
Q = {
 'blk-00003': '下列哪项陈述是错误的？',
 'blk-00007': '轴突末梢突触囊泡的融合需要：',
 'blk-00011': 'G 蛋白偶联受体是 ________ 的 ________。',
 'blk-00015': '多巴胺的生成始于神经元的 ________，并首先生成 ________。',
 'blk-00019': '酪氨酸羟化酶需要 ________ 离子存在才能正常发挥作用。',
 'blk-00023': 'L-DOPA 脱去一分子 ________ 后转化为 ________。',
 'blk-00027': '多巴胺神经元比去甲肾上腺素神经元 ________。',
 'blk-00031': '芳香族氨基酸脱羧酶在 ________ 内具有活性，并生成 ________。',
 'blk-00035': '多巴胺 β-羟化酶存在于 ________ 内，将多巴胺转化为 ________。',
 'blk-00039': '突触囊泡内抗坏血酸的作用是：',
 'blk-00043': '任何受体的功能：',
 'blk-00047': '任何神经递质的功能取决于：',
 'blk-00051': '黑质中的多巴胺神经元含有一种浓缩 ________ 的深色物质，使这些神经元易受 ________ 损伤。',
 'blk-00055': '5-羟色胺神经元向 ________ 投射以控制 ________。',
 'blk-00059': '神经递质 5-羟色胺由氨基酸色氨酸经加一个 ________ 再脱去一分子 ________ 而生成。',
 'blk-00063': '褪黑素：',
 'blk-00067': '从轴突末梢释放的大部分 5-羟色胺会：',
 'blk-00071': '产生神经肽的神经元：',
 'blk-00075': '关于内啡肽，下列哪项陈述不正确？',
 'blk-00079': '脑内最常见的两种神经递质是：',
 'blk-00083': '释放后的谷氨酸：',
 'blk-00087': '大多数神经元因钾离子持续泄漏而自发产生动作电位。大脑利用这一倾向，主要通过以下方式处理信息：',
 'blk-00091': '乙酰胆碱由一分子乙酸转移到一分子胆碱上合成。乙酰基来自 ________，胆碱来自 ________ 脂肪酸卵磷脂。额外摄入胆碱 ________。',
 'blk-00095': '释放的乙酰胆碱由 ________ 灭活；可用的胆碱 ________，而乙酸根 ________。',
 'blk-00005': ['突触通信过程常因囊泡为空而失败。','神经递质在有氧条件下会失活。','所有神经递质在释放后都会被分解代谢。','神经递质在突触囊泡内储存时可能转化为无活性化学物质。'],
 'blk-00009': ['电压依赖性钠通道的作用。','钾通道的抑制。','电压依赖性钙通道的开放。','细胞内钾离子浓度升高。'],
 'blk-00013': ['脂质 / 离子通道','一个庞大蛋白家族的成员 / 与邻近离子通道偶联','主要局限于边缘脑区 / 用于阻止突触囊泡融合','主要为突触后 / 对内源性大麻素有反应'],
 'blk-00017': ['细胞质 / L-DOPA','突触囊泡 / L-DOPA','细胞质 / 酪氨酸','突触囊泡 / 去甲肾上腺素'],
 'blk-00021': ['钙','铁','镁','钾'],
 'blk-00025': ['多巴胺 / 二氧化碳','去甲肾上腺素 / 氧气','去甲肾上腺素 / 氧气','多巴胺 / 羟基'],
 'blk-00029': ['投射到更多脑区','数量更多','含铜更多','含锌更多'],
 'blk-00033': ['细胞质 / 去甲肾上腺素','突触囊泡 / 多巴胺','细胞质 / 多巴胺','突触囊泡 / 肾上腺素'],
 'blk-00037': ['突触囊泡 / 去甲肾上腺素','细胞质 / 去甲肾上腺素','突触囊泡 / L-DOPA','突触囊泡 / 肾上腺素'],
 'blk-00041': ['作为多巴胺 β-羟化酶的辅助因子。','作为抗氧化剂。','作为抗还原剂。','维持囊泡内酸性 pH。'],
 'blk-00045': ['取决于受体所在脑区。','很大程度上与其第二信使的性质无关。','由其组分的水溶性决定。','与其受体身份有关，例如多巴胺总是关闭钠通道。'],
 'blk-00049': ['它们所在结构的功能。','该递质是脂溶性还是水溶性。','碳链骨架上胺基与羧基的数目。','它们是结合离子通道还是 G 蛋白偶联受体。'],
 'blk-00053': ['铜 / 杀虫剂','铁 / 二氧化碳','铁 / 氧气','锌氧化物 / 低 pH'],
 'blk-00057': ['向下投射至脊髓 / 自主神经系统','投射至丘脑 / 传入痛觉信号','投射至皮层 / 运动','投射至基底神经节 / 学习与记忆'],
 'blk-00061': ['胺基 / 羟基','甲基 / 二氧化碳','二氧化碳 / 羟基','羟基 / 二氧化碳'],
 'blk-00065': ['由氨基酸酪氨酸生成。','影响学习与记忆。','在我们入睡后不久释放。','释放量随年龄增长而增加。'],
 'blk-00069': ['被轴突末梢重吸收、重新包装入突触囊泡并再次释放。','被单胺氧化酶分解代谢。','转化为 5-羟基吲哚乙酸。','被移出脑外。'],
 'blk-00073': ['分布于全脑。','仅释放神经肽。','仅见于脑干。','与其他神经系统相比放电频率很慢。'],
 'blk-00077': ['调节由外周传来的痛觉信号。','调节众多神经内分泌或神经免疫功能。','由于天然存在，人类不会对其成瘾。','在大笑、进食和听音乐时释放。'],
 'blk-00081': ['5-羟色胺与多巴胺。','乙酰胆碱与 GABA。','GABA 与谷氨酸。','GABA 与 5-羟色胺。'],
 'blk-00085': ['经兴奋性氨基酸转运体移出突触。','经重摄取进入轴突末梢而移出突触。','移出突触进入星形胶质细胞，被破坏并作为代谢物排出。','经重摄取移出突触，转化为谷氨酰胺后再包装入囊泡。'],
 'blk-00089': ['通过控制细胞内钙离子水平。','通过离子通道与 G 蛋白偶联通道的平衡。','通过谷氨酸介导的兴奋作用。','通过 GABA 介导的抑制作用。'],
 'blk-00093': ['葡萄糖 / 卵磷脂 / 不产生更多乙酰胆碱','维生素 C / 膜脂 / 增加乙酰胆碱生成','卵磷脂 / 葡萄糖 / 不产生更多乙酰胆碱','乙酰羟基 / 葡萄糖 / 增加乙酰胆碱生成'],
 'blk-00097': ['单胺氧化酶 / 任其被动扩散离开 / 经重摄取移出突触','乙酰胆碱酯酶 / 主要经重摄取移出突触 / 由局部星形胶质细胞清除','胆碱乙酰转移酶 / 任其被动扩散离开 / 经重摄取移出突触','胆碱乙酰转移酶 / 主要经重摄取移出突触 / 任其被动扩散离开'],
}
import re
for b in d['blocks']:
    if b['id'] not in Q: continue
    q = Q[b['id']]
    if b['tag'] == 'div':
        z[b['id']] = '<div data-type="question-stem">' + q + '</div>'
    else:
        parts = re.split(r'(<div data-type="answer-content">[^<]*</div>)', b['en'])
        it = iter(q)
        out = []
        for p in parts:
            if p.startswith('<div data-type="answer-content">'):
                out.append('<div data-type="answer-content">' + next(it) + '</div>')
            else:
                out.append(p)
        assert next(it, None) is None, b['id']
        z[b['id']] = ''.join(out)
save(slug, '选择题', finish(z, d))
