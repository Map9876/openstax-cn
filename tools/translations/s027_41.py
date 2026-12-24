# -*- coding: utf-8 -*-
from s027_core import load, save, finish, audit
from s027_short import trans_headings

slug = '4-1-how-do-we-choose-a-model-system'
d = load(slug)
B = {b['id']: b['en'] for b in d['blocks']}
z = trans_headings(d, {
 'title-4-1-how-do-we-choose-a-model-system': '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">4.1 如何选择模式系统？</span></h2>',
 'page_670e6eb7-2836-4c4b-9252-e1c8621a0464_titlecreatedbycookbook': B['page_670e6eb7-2836-4c4b-9252-e1c8621a0464_titlecreatedbycookbook'].replace('>How Do We Choose A Model System?<', '>如何选择模式系统？<'),
 'blk-00001': '<h3 data-type="title">学习目标</h3>',
 'para-00001': '<p id="para-00001">学完本节后，你应能够：</p>',
 'list-00001': B['list-00001'].replace('>Explain how you would choose a model system.<', '>说明如何选择模式系统。<').replace('>Explain how to obtain institutional approvals to use an animal for study.<', '>说明如何获得机构批准以将动物用于研究。<'),
 'para-00006': '<p id="para-00006">本节将讨论科学家如何选择研究的模式系统，以及管理动物研究使用的若干规则。</p>',
 'blk-00003': '<h3 data-type="title">选择模式系统</h3>',
 'para-00002': '<p id="para-00002"><span data-type="term" id="term-00001" group-by="m">模式生物</span>或<span data-type="term" id="term-00001" group-by="m">模式系统</span>是指为理解生物现象而研究的动物，人们期望从中获得的认识可广泛适用于其他物种。模式系统的选择取决于若干关键标准。在行为神经科学中，它主要基于我们试图理解的行为或功能障碍。</p>',
 'para-00003': '<p id="para-00003">科学家有时会选择亲缘关系很近但行为差异很大的物种，以理解神经系统差异如何支撑行为差异。例如，后续章节将看到，若干种田鼠适合用于研究社会联结，因为它们彼此亲缘相近，却表现出高度分化的社会行为。这些研究帮助研究者理解了田鼠的神经组织如何支撑社会行为。</p>',
 'para-00004': '<p id="para-00004">模式系统的选择也可由某种非凡能力引导。例如，蝙蝠利用回声定位来导航环境：它们发出声学信号，再根据回声解读周围环境的形状。蝙蝠将此类信息与视觉信息整合，因此成为理解多感觉整合神经基础良好模型（Moss 与 Sinha，2003）。</p>',
 'para-00005': '<p id="para-00005">最后，当希望借助模式生物理解人类生物学时，与人类的系统发育接近性是一大优势。例如，我们将讨论恒河猴如何帮助我们理解人类神经发育，因为它们与人类亲缘相近。还有许多例子说明让行为引导模式系统选择的重要性。虽然研究者各自可能有偏好的模式系统来研究其问题，但跨模式系统整合信息，才能对某一行为的神经生物学机制形成全面理解。</p>',
 'blk-00005': '<h3 data-type="title">动物研究的历史与规制</h3>',
 'para-00008': '<p id="para-00008">人类使用动物模型已有数百年历史。例如，古希腊研究者解剖动物以更好地理解人体解剖，因为当时存在研究人体解剖的禁忌。著名医生还对活体动物实施手术（活体解剖），以了解在人体上无法获知的活体解剖知识（Allen Shotwell，2013）。如今我们的伦理标准与过去不同，科学家在对动物或人类进行实验时必须遵守严格的行为准则，即研究者必须遵循严格的指南来开展动物研究。</p>',
 'para-00009': '<p id="para-00009">任何动物研究都必须先获得研究者所在机构的<span data-type="term" id="term-00002" group-by="I">机构动物护理与使用委员会（IACUC）</span>批准。IACUC 由科学家和普通公众成员组成。流程第一步是研究者撰写申请书，阐明使用动物进行研究的必要性并说明对社会的益处。IACUC 审查该申请，评估拟议研究是否具有充分理由以证明使用动物的合理性（Prentice 等，1992）。IACUC 的一项重点是确保采取措施尽量减少痛苦；此外，委员会还会考量研究者拟用动物数量，确保既不多于也不少于获得可靠结果所需。因此，IACUC 在促进合乎伦理、负责任的动物研究方面发挥关键作用，既惠及研究者，也惠及整个社会。</p>',
})
save(slug, '4.1 如何选择模式系统？', finish(z, d))
