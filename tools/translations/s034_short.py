# -*- coding: utf-8 -*-
from s034_core import load, save, tr, auto_figs, finish, audit

HEADS = {
 'Section Summary': '本节小结', 'Key Terms': '关键术语', 'References': '参考文献',
 'Multiple Choice': '选择题', 'Fill in the Blank': '填空题', 'Introduction': '引言',
 'Chapter Outline': '章节大纲',
}

def heads(d, extra=None):
    z = {}
    for b in d['blocks']:
        if b['id'].startswith('title-'):
            s = b['en']
            import re
            m = re.search(r'<span class="os-text">([^<]+)</span>', s)
            if m:
                z[b['id']] = s.replace('>' + m.group(1) + '<', '>' + HEADS.get(m.group(1), m.group(1)) + '<')
        elif b['tag'] in ('h2', 'h3', 'h4'):
            s = b['en']
            import re
            m = re.search(r'<span class="os-text">([^<]+)</span>', s) or re.search(r'(<h[234][^>]*>)([^<]+)(</h[234]>)', s)
            if m and b['id'] not in z:
                if m.lastindex == 3:
                    z[b['id']] = s.replace('>' + m.group(2) + '<', '>' + HEADS.get(m.group(2), m.group(2)) + '<')
                else:
                    z[b['id']] = s.replace('>' + m.group(1) + '<', '>' + HEADS.get(m.group(1), m.group(1)) + '<')
    if extra:
        z.update(extra)
    return z

# 11-section-summary
slug = '11-section-summary'
d = load(slug)
Z = heads(d, {
 'para-00033': '<p id="para-00033">本节首先探讨了有性生殖的概念，考察其底层机制及演化优势，包括使其广布于自然界的遗传多样性与掩蔽有害突变的作用。我们还了解到，动物常常并不以繁殖为目的而进行性行为，且同性性行为在自然界中十分普遍。继而讨论了雌雄两性的初始繁殖投入差异——例如雌性产生更大、耗能更高的卵细胞，而雄性产生更小、成本更低的精子——如何导致两性为最大化繁殖成功率与演化适合度而采取不同策略。我们还考察了性内竞争的动态：同性个体为获得交配机会而竞争，往往促成体型增大或攻击行为等性状的演化；此外也考察了性间竞争，即配偶选择驱动对异性具吸引力的性状演化，如华丽羽饰或复杂求偶行为。最后，我们探讨了性别差异如何影响生殖性状之外的诸多生理与行为过程，包括感觉知觉与应激反应，凸显了在生物医学研究中将生理性别纳入变量的关键重要性。</p>',
 'para-00041': '<p id="para-00041">本节开启了一段引人入胜的旅程，探究决定个体发育为雄性或雌性的复杂机制。我们从许多物种中位于性染色体（人类为 X 与 Y）上的特定基因如何启动一系列事件、进而形成雄性或雌性性腺谈起。然而我们也了解到，在另一些物种中，性别决定并非由遗传驱动，而是取决于环境因素：例如温度可决定某些爬行动物的性别，某些鱼类甚至能依据社会动态转变性别。最后，我们深入类固醇激素的世界，发现雌雄两性性腺分泌的这些强效化学物质如何差异化地塑造全身组织（包括脑）的早期发育，以及这些激素如何在个体一生中持续影响组织的生理。</p>',
 'para-00010': '<p id="para-00010">本节探讨了位于性染色体上的基因、类固醇激素与环境因素如何共同促成脑中的性别差异。我们了解到，由性染色体连锁基因编码的蛋白可直接 affects 神经元的生理与脑功能。此外，我们考察了 X 或 Y 染色体数目变异而性腺功能保持完整的小鼠模型；这些模型表明，性染色体剂量的变化可显著促成脑解剖与功能上的性别差异。</p>',
 'para-00014': '<p id="para-00014">进而，我们探讨了类固醇激素如何通过基因组与非基因组两种机制影响脑功能。基因组作用涉及雌二醇等激素与细胞内受体（如雌激素受体 α，ERα）结合，随后作为转录因子调控基因表达；这一过程通常较慢，可导致细胞功能发生持久改变。而非基因组作用则涉及激素与细胞膜受体相互作用所启动的快速反应，引起细胞信号通路的迅速变化。</p>',
 'para-00015': '<p id="para-00015">最后，我们认识到包括物理与社会环境在内的环境因素，可对脑性别差异产生显著影响。尤为重要的是，我们还发现暴露于多种人造化学品会扰乱激素平衡与脑发育，凸显出亟待开展全面研究并制定严格法规，以理解并减轻这些环境因素对脑发育与整体健康的影响。</p>',
 'para-00008': '<p id="para-00008">本节深入探究了与应激、动机及社会互动相关行为背后的脑环路性别差异的神经生物学基础，这对于理解心理与精神障碍患病率及表现形式的性别差异具有重要意义。我们学习了使用促肾上腺皮质激素释放激素（CRH）、5-羟色胺与催产素等神经递质的特定脑环路，以及这些环路在两性间的差异主要源于一生中雌雄 Gothic 腺分泌的循环类固醇激素水平不同。最后，我们介绍了小胶质细胞与肥大细胞等同样与神经元共存于脑内的免疫细胞在其中可能发挥的作用。</p>',
})
Z['para-00010'] = Z['para-00010'].replace('可直接 affects 神经元', '可直接作用于神经元')
Z['para-00008'] = Z['para-00008'].replace('雌雄 Gothic 腺', '雌雄两性性腺')
save(slug, '本节小结', finish(Z))

# 11-key-terms
slug = '11-key-terms'
d = load(slug)
save(slug, '关键术语', finish(heads(d)))

# 11-fill-in-the-blank
slug = '11-fill-in-the-blank'
d = load(slug)
Z = heads(d, {
 'blk-00003': '<div data-type="question-stem">减数分裂期间的 ________ 通过产生新的等位基因组合来促进遗传多样性。</div>',
 'blk-00005': '<div data-type="question-stem">________ 是指生物体的性别由其染色体决定的过程，例如哺乳动物的 XY 系统：Y 染色体上 SRY 基因的存在触发雄性发育。</div>',
 'blk-00007': '<div data-type="question-stem">________ 是一种女性仅有一条 X 染色体的状况，可导致多种发育与生理影响，包括海马体积减小。</div>',
 'blk-00009': '<div data-type="question-stem">________（如 DNA 甲基化与组蛋白修饰）可影响类固醇激素在发育中脑上留下印记的方式，导致成年后两性在生理与行为上的持久差异。</div>',
 'blk-00011': '<div data-type="question-stem">________（如睾酮与雌激素）源自胆固醇且具有脂溶性，因而能够穿透细胞膜并作用于靶组织。</div>',
 'blk-00013': '<div data-type="question-stem">除神经元外，脑内的 ________ 也可通过表现出依赖性别的结构与功能差异，促成对精神疾病具性别偏向的易感性。</div>',
})
save(slug, '填空题', finish(Z))

# 12-introduction
slug = '12-introduction'
d = load(slug)
Z = heads(d, {
 'blk-00003': '''<ul class="os-chapter-objectives"><li class="os-chapter-objective">
  <a class="os-chapter-objective" href="12-1-what-is-stress" aria-label="前往 12.1 什么是应激？" data-page-slug="12-1-what-is-stress" data-page-uuid="f6a53693-c98f-4735-839e-4ce8009ad3ee" data-page-fragment="">
    <span class="os-number">12.1</span>
    <span class="os-divider"> </span>
    <span data-type="" itemprop="" class="os-text">什么是应激？</span>
  </a>
</li>
<li class="os-chapter-objective">
  <a class="os-chapter-objective" href="12-2-neural-mechanisms-and-circuitry-of-the-stress-response" aria-label="前往 12.2 应激反应的神经机制与环路" data-page-slug="12-2-neural-mechanisms-and-circuitry-of-the-stress-response" data-page-uuid="a6dfe2b6-3b62-4132-9d05-fb1e9a350004" data-page-fragment="">
    <span class="os-number">12.2</span>
    <span class="os-divider"> </span>
    <span data-type="" itemprop="" class="os-text">应激反应的神经机制与环路</span>
  </a>
</li>
<li class="os-chapter-objective">
  <a class="os-chapter-objective" href="12-3-interindividual-variability-and-resilience-in-response-to-stress" aria-label="前往 12.3 应激反应中的个体间差异与韧性" data-page-slug="12-3-interindividual-variability-and-resilience-in-response-to-stress" data-page-uuid="3d766c07-8158-4e86-85b3-d687383bdaed" data-page-fragment="">
    <span class="os-number">12.3</span>
    <span class="os-divider"> </span>
    <span data-type="" itemprop="" class="os-text">应激反应中的个体间差异与韧性</span>
  </a>
</li>
<li class="os-chapter-objective">
  <a class="os-chapter-objective" href="12-4-clinical-implications-of-stress" aria-label="前往 12.4 应激的临床意义" data-page-slug="12-4-clinical-implications-of-stress" data-page-uuid="fcf42263-a933-4668-b6d7-50602edcb1a0" data-page-fragment="">
    <span class="os-number">12.4</span>
    <span class="os-divider"> </span>
    <span data-type="" itemprop="" class="os-text">应激的临床意义</span>
  </a>
</li></ul>''',
 'blk-00005': '<h4 data-type="title" class="os-subtitle">\n  <span class="os-subtitle-label">Sandra E. Muroy 博士；MeeJung Ko 博士；Yanabah Jaques 理学学士；Daniela Kaufer 博士</span></h4>',
 'page_e3fe9b70-e23d-4b48-af4a-c9fcd1fa2e63_titlecreatedbycookbook': '<h2 data-type="document-title" id="page_e3fe9b70-e23d-4b48-af4a-c9fcd1fa2e63_titlecreatedbycookbook" data-rex-keep="true"><span data-type="" itemprop="" class="os-text">引言</span></h2>',
 'para-00002': '<p id="para-00002">想象以下情景（<a href="12-introduction#Image-12.12" class="autogenerated-content" aria-label="查看图 12.1">图 12.1</a>）。两名学生黄昏时分在加利福尼亚州伯克利山区的防火道上慢跑。接近一小片树林时，他们发现一头美洲狮潜伏在阴影中。两人僵住了：能感到心跳加速、呼吸急促、肌肉紧绷、手心冒汗。眼里只有那头伏低身躯、准备扑击的美洲狮。他们转身面向美洲狮，挥舞双臂并制造声响试图将其驱退，直到把散落的石块掷向它，美洲狮终于退去。</p>',
 'para-00003': '<p id="para-00003">数周之后，其中一名学生仍不断回想这次遭遇，深感痛苦，睡眠困难，也不再想去山里慢跑；而另一名学生在最初的惊吓过后，并未表现出痛苦迹象。</p>',
 'para-00004': '<p id="para-00004">对大多数人而言，遭遇一头准备进攻的美洲狮是极具应激性的事件。怦怦直跳的心脏、浅促的呼吸与冒汗的手掌，都是身体应激反应的一部分——这是一种适应性反应，通过让我们准备迎战、逃离或僵住以面对威胁，从而保障生存。在这场应激性遭遇之后，为何一名学生留下了持久影响，而另一名却没有？</p>',
})
Z.update(auto_figs(d, {'Image-12.12': '在伯克利山丘发现一头美洲狮'}, {
 'Image-12.12': [('A mountain lion was spotted in the Berkeley Hills above the UC Berkeley campus. Image credit: National Park Service/Wikimedia Commons, Public Domain',
                  '在加州大学伯克利分校上方的伯克利山丘发现一头美洲狮。图片来源：美国国家公园管理局／Wikimedia Commons，公有领域')],
}))
save(slug, '引言', finish(Z))
audit(slug)
