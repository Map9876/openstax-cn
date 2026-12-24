# -*- coding: utf-8 -*-
from s027_core import load, save, finish, audit

def trans_headings(d, overrides=None):
    z = {}
    heads = {
      'Section Summary': '本节小结', 'Key Terms': '关键术语', 'References': '参考文献',
      'Multiple Choice': '选择题', 'Fill in the Blank': '填空题', 'Introduction': '引言',
    }
    for b in d['blocks']:
        if b['id'].startswith('title-'):
            s = b['en']
            import re
            m = re.search(r'<span class="os-text">([^<]+)</span>', s)
            if m and m.group(1) in heads:
                z[b['id']] = s.replace('>'+m.group(1)+'<', '>'+heads[m.group(1)]+'<')
            elif m:
                z[b['id']] = s.replace('>'+m.group(1)+'<', '>'+m.group(1)+'<')
        elif b['tag'] == 'h2' and 'data-rex-keep="true"' in b['en']:
            import re
            m = re.search(r'<span class="os-text">([^<]+)</span>', b['en'])
            z[b['id']] = heads.get(m.group(1), m.group(1)) if m else b['en']
    if overrides:
        z.update(overrides)
    return z

# 3-section-summary
slug = '3-section-summary'
d = load(slug)
z = trans_headings(d, {
 'para-00031': '<p id="para-00031">脑从饮食中的脂肪、蛋白质与碳水化合物代谢获得脂质、氨基酸和糖类。神经元通过酶促反应修饰这些前体分子，生成神经递质，将其储存在脂质膜包围的小囊泡中，并维持其储存直至神经递质被释放。释放后，神经递质与受体结合，再通过重摄取或酶促降解而终止作用。这类神经递质包括多巴胺、去甲肾上腺素、肾上腺素、5-羟色胺、组胺和神经肽，以及谷氨酸与 GABA。</p>',
 'para-00058': '<p id="para-00058">脑内神经元吸收所摄入食物的代谢产物，并经酶促转化为神经递质。有时转化过程需要多种酶协同作用；相反，有时氨基酸只需很少修饰甚至无需修饰便成为神经递质。酪氨酸经几步酶促反应生成多巴胺、去甲肾上腺素和肾上腺素；色氨酸经两步反应生成 5-羟色胺；谷氨酸与 GABA 本身即是氨基酸，可直接作为神经递质发挥作用。神经肽则须由 DNA 转录、翻译和加工，先形成较大的前体蛋白，再切割为有活性的肽。</p>',
 'para-00024': '<p id="para-00024">从饮食或神经膜碎片获得的脂肪酸被修饰为神经递质。与氨基酸衍生的神经递质不同，本节讨论的两种脂肪酸衍生神经递质（内源性大麻素）并不储存在囊泡中，而是即时合成并立即释放；它们以逆行方式跨越突触，作用于突触前受体。前列腺素同样由花生四烯酸衍生，参与炎症与神经功能。乙酰胆碱则由胆碱与乙酸根合成，储存在突触囊泡中，经乙酰胆碱酯酶灭活。</p>',
})
save(slug, '本节小结', finish(z, d))

# 3-key-terms
slug = '3-key-terms'
d = load(slug)
z = trans_headings(d)
save(slug, '关键术语', finish(z, d))

# 3-references
slug = '3-references'
d = load(slug)
z = trans_headings(d)
for b in d['blocks']:
    if b['tag'] == 'p' and b['id'] not in z:
        z[b['id']] = b['en']
save(slug, '参考文献', finish(z, d))

# 3-fill-in-the-blank
slug = '3-fill-in-the-blank'
d = load(slug)
z = trans_headings(d, {
 'blk-00003': '<div data-type="question-stem">使一个神经元能够影响其他神经元行为的化学物质称为 ________。</div>',
 'blk-00005': '<div data-type="question-stem">神经递质被释放到神经元之间的狭小空间，称为 ________。</div>',
 'blk-00007': '<div data-type="question-stem">去甲肾上腺素神经元主要起源于位于第四脑室底部的 ________。</div>',
 'blk-00009': '<div data-type="question-stem">5-羟色胺神经元起源于 ________，并投射至脑的各个部位。</div>',
 'blk-00011': '<div data-type="question-stem">细胞内 ________ 离子浓度升高会激活一系列复杂的生化变化，最终涉及神经元的基因。</div>',
 'blk-00013': '<div data-type="question-stem">乙酰胆碱神经元起源于 ________，并投射至皮层、海马、杏仁核和嗅球。</div>',
})
save(slug, '填空题', finish(z, d))
