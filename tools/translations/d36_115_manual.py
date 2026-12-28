# -*- coding: utf-8 -*-
"""D36-115 curated Chinese translations for changed/new blocks in Biology for AP® Courses 2e."""
import re, html as H

TITLES = {
    'preface': '前言',
    '1-introduction': '引言',
    '1-1-the-science-of-biology': '1.1 生物学这门科学',
    '1-2-themes-and-concepts-of-biology': '1.2 生物学的主题与概念',
    '1-key-terms': '关键术语',
    '1-chapter-summary': '本章小结',
    '1-review-questions': '复习题',
    '1-critical-thinking-questions': '批判性思维题',
    '1-test-prep-for-ap-r-courses': 'AP® 课程备考',
    '2-introduction': '引言',
    '2-1-atoms-isotopes-ions-and-molecules-the-building-blocks': '2.1 原子、同位素、离子与分子：生命的基本构件',
    '2-2-water': '2.2 水',
    '2-3-carbon': '2.3 碳',
    '2-key-terms': '关键术语',
    '2-chapter-summary': '本章小结',
    '2-review-questions': '复习题',
    '2-critical-thinking-questions': '批判性思维题',
    '2-test-prep-for-ap-r-courses': 'AP® 课程备考',
    '2-science-practice-challenge-questions': '科学实践挑战题',
    '3-introduction': '引言',
    '3-1-synthesis-of-biological-macromolecules': '3.1 生物大分子的合成',
    '3-2-carbohydrates': '3.2 碳水化合物',
    '3-3-lipids': '3.3 脂质',
    '3-4-proteins': '3.4 蛋白质',
    '3-5-nucleic-acids': '3.5 核酸',
    '3-key-terms': '关键术语',
    '3-chapter-summary': '本章小结',
    '3-review-questions': '复习题',
    '3-critical-thinking-questions': '批判性思维题',
    '3-test-prep-for-ap-r-courses': 'AP® 课程备考',
    '3-science-practice-challenge-questions': '科学实践挑战题',
    '4-introduction': '引言',
    '4-1-studying-cells': '4.1 研究细胞',
    '4-2-prokaryotic-cells': '4.2 原核细胞',
    '4-3-eukaryotic-cells': '4.3 真核细胞',
    '4-4-the-endomembrane-system-and-proteins': '4.4 内膜系统与蛋白质',
}

# (slug, block id) -> exact Chinese HTML translation
BLOCKS = {
 ('preface', 'para-01183'):
  '<p id="para-01183">OpenStax 仅在需要对正文作出重大修改时才会推出第二版。就《生物学 2e》而言，用户反馈表明我们需要聚焦若干关键领域，具体做法如下：</p>',
 ('preface', 'para-01184'):
  '<p id="para-01184">此外，OpenStax 平台也在持续升级，以改善无障碍访问体验。</p>',
 ('preface', 'para-00001'):
  '<p id="para-00001">复习题、批判性思维题、AP® 课程备考题及科学实践挑战题的全部答案，均通过「教师资源」页面在《教师解答手册》中提供给教师。《学生解答手册》则包含教材中部分习题与练习的解答。</p>',
 ('preface', 'blk-00041'): '<h3 data-type="title">AP® 生物学课程框架</h3>',
 ('preface', 'list-00001'):
  '<ul id="list-00001"><li><strong>为清晰性、准确性与时效性修订内容。</strong>各章的修订计划有所不同，依据与美国大学理事会 AP® 生物学框架（2025 年秋季）的对齐情况制定。作者仔细评估了该框架，并更新了几乎每一节的导言及对齐表。</li>\n'
  '<li><strong>艺术与插图。</strong>许多插图经过修订，并新增了若干插图，以更好地支持学生通过可视化、表征与清晰呈现进行学习。</li>\n'
  '<li><strong>无障碍改进。</strong>与所有 OpenStax 图书一样，《AP® 生物学课程》第一版便以无障碍为设计重点。我们在第二版中进一步强调并改进了这一做法。</li></ul>',
 ('preface', 'fs-id1169908630732'):
  '<p id="fs-id1169908630732">《AP® 生物学课程 2e》依据知识共享署名-非商业性使用-相同方式共享 4.0（CC BY-NC-SA）许可发布，这意味着你可以在非商业条件下分发、改编并在此基础上创作内容，但须注明出处并以相同许可分享改编作品。</p>',
 ('preface', 'fs-id1169903150992'):
  '<p id="fs-id1169903150992">由于我们的图书采用开放许可，你可以自由使用整本书，或只选取与课程需求最相关的部分。你还可以自行改编内容，例如为学生指定某些章节，或按自己的教学顺序重新组织材料。</p>',
 ('preface', 'fs-id1169903016414'):
  '<p id="fs-id1169903016414">《AP® 生物学课程 2e》涵盖典型的两学期大学先修（Advanced Placement®）生物学课程的范围与顺序要求。本书全面覆盖核心生物学概念与基础资源，并与 AP® 生物学课程框架保持一致。</p>',
 ('preface', 'fs-id1169908337817'):
  '<p id="fs-id1169908337817">在编写《AP® 生物学课程》时，我们请教了熟悉 AP® 课程目标与教学方法的专家，仔细研究了 AP® 框架的设计，并听取了数百位高中及大学教师的建议。</p>',
 ('preface', 'fs-id1169907213631'):
  '<p id="fs-id1169907213631">本书插图旨在帮助学生以简洁、清晰的设计与配色，配合生动的实拍照片与显微图像，直观理解生物学概念。《AP® 生物学课程 2e》延续了这一视觉教学传统，并对多幅图示作了更新。</p>',
 ('1-1-the-science-of-biology', 'fs-id1167064909726'):
  '<p id="fs-id1167064909726" class="ost-reading-discard">本节内容对应《AP® 生物学课程与考试说明》中的六项科学实践。课程内容按八个单元组织，每个单元由若干主题构成，并通过科学实践的视角展开教学。</p>',
 ('1-1-the-science-of-biology', 'blk-00005'): '<h3 class="os-title" data-type="title" data-label-parent="Teacher Support"><span class="os-title-label">教师支持</span></h3>',
 ('1-1-the-science-of-biology', 'blk-00007'): '<h3 data-type="title">科学的过程</h3>',
 ('1-1-the-science-of-biology', 'blk-00009'): '<h4 data-type="title">自然科学</h4>',
 ('1-1-the-science-of-biology', 'blk-00011'): '<h4 data-type="title">科学推理</h4>',
 ('1-1-the-science-of-biology', 'blk-00013'): '<h3 data-type="title">科学方法</h3>',
 ('1-1-the-science-of-biology', 'blk-00015'): '<h4 data-type="title">提出假说</h4>',
 ('1-1-the-science-of-biology', 'blk-00017'): '<h4 data-type="title">检验假说</h4>',
 ('1-1-the-science-of-biology', 'blk-00019'):
  '<h3 class="os-title" data-type="title" data-label-parent="Science Practice Connections for AP® courses">\n  <span class="os-title-label">与 AP® 课程科学实践的联系</span></h3>',
 ('1-1-the-science-of-biology', 'blk-00021'): '<h3 class="os-title" data-type="title"><span class="os-title-label">想一想</span></h3>',
 ('1-1-the-science-of-biology', 'blk-00023'): '<h3 class="os-title" data-type="title" data-label-parent="Teacher Support"><span class="os-title-label">教师支持</span></h3>',
 ('1-1-the-science-of-biology', 'blk-00025'): '<h3 class="os-title" data-type="title"><span class="os-title-label" data-type="">可能的答案：</span></h3>',
 ('1-1-the-science-of-biology', 'blk-00027'): '<h3 class="os-title" data-type="title" data-label-parent="Visual Connections"><span class="os-title-label">视觉连接</span></h3>',
 ('1-1-the-science-of-biology', 'blk-00029'): '<h3 class="os-title" data-type="title" data-label-parent="Visual Connection"><span class="os-title-label">视觉连接</span></h3>',
 ('1-1-the-science-of-biology', 'blk-00031'):
  '<div data-type="question-stem">判断下列每个例子属于归纳推理还是演绎推理。\n\n<ol>\n  <li>所有会飞的鸟类和昆虫都有翅膀。鸟类和昆虫在空中飞行时拍打翅膀。因此，翅膀使飞行成为可能。</li>\n  <li>昆虫在温和的冬季通常比严酷的冬季存活得更好。因此，如果全球气温升高，昆虫害虫将变得更难控制。</li>\n  <li>染色体是 DNA 的载体，在细胞分裂时平均分配到子细胞中。因此，每个子细胞都与母细胞具有相同的染色体组。</li>\n  <li>从人类、昆虫到狼等差异极大的动物都表现出社会行为。因此，社会行为必然具有演化上的优势。</li>\n</ol></div>',
 ('1-1-the-science-of-biology', 'blk-00033'):
  '<ol data-type="question-answers" type="a">\n'
  '            <li data-type="question-answer" data-correctness="">\n'
  '                <div data-type="answer-content">1 归纳，2 演绎，3 演绎，4 归纳</div>\n            </li>\n'
  '            <li data-type="question-answer" data-correctness="">\n'
  '                <div data-type="answer-content">1 演绎，2 归纳，3 演绎，4 归纳</div>\n            </li>\n'
  '            <li data-type="question-answer" data-correctness="">\n'
  '                <div data-type="answer-content">1 归纳，2 演绎，3 归纳，4 演绎</div>\n            </li>\n'
  '            <li data-type="question-answer" data-correctness="">\n'
  '                <div data-type="answer-content">1 归纳，2 归纳，3 归纳，4 演绎</div>\n            </li></ol>',
 ('1-1-the-science-of-biology', 'blk-00035'): '<h3 data-type="title">两类科学：基础科学与应用科学</h3>',
 ('1-1-the-science-of-biology', 'blk-00037'): '<h3 data-type="title">科学成果的发表</h3>',
 ('1-2-themes-and-concepts-of-biology', 'fs-id1167066831692'):
  '<p id="fs-id1167066831692">AP® 生物学课程围绕四个称为「大观念」的主题组织，适用于从分子与细胞到种群与生态系统的所有生物组织层次。每个大观念的简要说明如下：大观念 1，演化；大观念 2，能量学；大观念 3，信息储存与传递；大观念 4，系统相互作用。课程分为八个内容单元，每个单元由若干主题构成；主题又分解为由必备知识陈述组成的学习目标。每个主题都建议搭配一项或多项科学实践，作为聚焦内容的视角。</p>',
 ('1-2-themes-and-concepts-of-biology', 'para-00001'):
  '<p id="para-00001">AP® 生物学项目确定了六大类科学实践，可概括为：概念解释、视觉表征、提问与方法、数据表征与描述、统计检验与数据分析，以及论证。所有内容均通过一项或多项科学实践展开教学。</p>',
 ('1-2-themes-and-concepts-of-biology', 'para-00002'):
  '<p id="para-00002">第 1.2 节概述生物学，涉及 AP® 生物学中的四个大观念。本节呈现的信息与重点示例还对应《AP® 生物学课程框架》主题 7.7 的概念与学习目标。课程框架中列出的学习目标为 AP® 生物学课程、探究式实验、教学活动及 AP® 考试题目提供了清晰的基础。每个主题均包含一项或多项建议的科学实践。</p>',
 ('2-review-questions', 'blk-00019'):
  '<div data-type="question-stem">若氙的原子序数为 <math alttext="54">\n  <mn>54</mn>\n</math>，质量数为 <math alttext="131">\n  <mn>131</mn>\n</math>，它有多少个中子？</div>',
 ('3-science-practice-challenge-questions', 'fs-id1166173611984'):
  '<p id="fs-id1166173611984">B. <strong>解释</strong>为什么 Eschenmoser 与 Lowenthal 观测到的较弱相互作用，以及「复制并非完美」这一认识，能够支持沃森和克里克所隐含的主张：DNA 是遗传信息的来源。</p>',
 ('4-2-prokaryotic-cells', 'fs-id1167065743218'):
  '<p id="fs-id1167065743218">根据细胞学说，从细菌到人类，所有生物体都由细胞组成，细胞是生命物质的最小单位。细胞通常小到必须借助显微镜才能看见，形态与大小各异；其微小的体积带来较大的表面积与体积比，从而能更高效地与环境交换营养物质、热量与代谢废物。</p>',
}

def _ap_para(slug, bid, topics, tail):
    return (f'<p id="{bid}">本节呈现的信息与重点示例对应《AP® 生物学课程框架》{topics}中概述的概念与学习目标。'
            f'课程框架中列出的学习目标与必备知识陈述为 AP® 生物学课程、探究式实验、教学活动及 AP® 考试题目提供了清晰的基础。{tail}</p>')

AP_INTRO = {
 ('2-1-atoms-isotopes-ions-and-molecules-the-building-blocks', 'fs-id1167066970901', '主题 1.2', '每个主题均包含一项或多项建议的科学实践。'),
 ('2-2-water', 'fs-id1167066841192', '主题 1.1', '每个主题均包含一项建议的科学实践技能，可据此展开教学。'),
 ('2-3-carbon', 'fs-id1167066032375', '主题 1.2', '每个主题均包含一项建议的科学实践。'),
 ('3-1-synthesis-of-biological-macromolecules', 'fs-id1167066105108', '主题 1.3', '每个主题均包含一项建议的科学实践技能，可据此展开教学。'),
 ('3-2-carbohydrates', 'fs-id1167067293834', '主题 1.4', '每个主题均包含一项或多项建议的科学实践。'),
 ('3-3-lipids', 'fs-id1167065857573', '主题 1.2 与 1.5', '每个主题均包含一项或多项建议的科学实践。'),
 ('3-4-proteins', 'fs-id1167066792550', '主题 1.2、1.7 与 3.2', '每个主题均包含一项或多项建议的科学实践。'),
 ('3-5-nucleic-acids', 'fs-id1167066809227', '主题 1.2 与 1.6', '每个主题均包含一项或多项建议的科学实践。'),
 ('4-2-prokaryotic-cells', 'fs-id1167064876564', '主题 2.2 与 2.10', '每个主题均包含一项或多项建议的科学实践。'),
 ('4-3-eukaryotic-cells', 'fs-id1167066845496', '主题 2.1、2.9、2.10 与 7.7', '每个主题均包含一项或多项建议的科学实践。'),
 ('4-4-the-endomembrane-system-and-proteins', 'fs-id1167066842377', '主题 2.1 与 2.9', '每个主题均包含一项或多项建议的科学实践。'),
}
for _slug, _bid, _topics, _tail in AP_INTRO:
    BLOCKS[(_slug, _bid)] = _ap_para(_slug, _bid, _topics, _tail)

SPQ_TEXT = '「科学实践挑战题」包含本节的补充试题，帮助你备考 AP® 考试。'
for _slug, _bid in [
 ('2-1-atoms-isotopes-ions-and-molecules-the-building-blocks', 'fs-id1166851318330'),
 ('2-2-water', 'fs-id1166851117597'),
 ('2-3-carbon', 'para-00001'),
 ('3-1-synthesis-of-biological-macromolecules', 'para-00001'),
 ('3-2-carbohydrates', 'fs-id1166848757147'),
 ('3-3-lipids', 'fs-id1166849974260'),
 ('3-4-proteins', 'fs-id1166849692222'),
 ('3-5-nucleic-acids', 'fs-id1166848945565'),
 ('4-3-eukaryotic-cells', 'fs-id1166847367867'),
 ('4-4-the-endomembrane-system-and-proteins', 'fs-id1166851055388'),
]:
    BLOCKS[(_slug, _bid)] = f'<p id="{_bid}">{SPQ_TEXT}</p>'

# Figure captions (2e new/revised), translated as text nodes with English alt preserved
FIGURES = {
 ('2-2-water', 'fig-ch02_02_01'):
  '图 2.14 水的极性。水的极性源于氢与氧电负性的差异。因此，当一个水分子略带负电的氧原子与另一个水分子略带正电的氢原子相互吸引时，便形成氢键。图片来源：Rao, A.、Fletcher, S.、Ryan, K.、Tag, A. 与 Hawkins, A.，德州农工大学生物系',
 ('2-3-carbon', 'fig-ch02_03_06'):
  '图 2.28 对映异构体是互为镜像且不能重合的分子。L/D 命名体系源自拉丁语中表示左与右的词：laevus 与 dexter。此例展示氨基酸丙氨酸的 L 与 D 异构体。图片来源：Rao, A.、Hawkins, A.、Fletcher, S. 与 Ryan, K.，德州农工大学生物系',
 ('3-2-carbohydrates', 'fig-ch03_02_06'):
  '图 3.10 直链淀粉与支链淀粉是两种不同的淀粉形式。直链淀粉由通过 α-1,4 糖苷键连接的无分支葡萄糖单体链构成；支链淀粉则由通过 α-1,4 与 α-1,6 糖苷键连接的分支葡萄糖单体链构成。由于亚基的连接方式，葡萄糖链呈螺旋结构。糖原（未图示）在结构上与支链淀粉相似，但分支程度更高。',
 ('3-2-carbohydrates', 'fs-id1167063518970'):
  '图 3.11 纤维素是由数百至数千个相连葡萄糖分子组成的线性链构成的有机化合物。葡萄糖单体之间形成氢键，使各条链并排紧密结合，形成坚韧的微纤丝。这种刚性是植物细胞壁的重要结构成分。图片来源：Ryan, K.、Rao, A. 与 Hawkins, A.，德州农工大学生物系',
 ('3-4-proteins', 'fs-id1167066850186'):
  '图 3.28 血红蛋白的 β 链由 147 个氨基酸组成，但一级序列中单个氨基酸的替换便会导致二级、三级与四级结构改变，引起镰状细胞贫血。正常血红蛋白第 6 位为谷氨酸，而镰状细胞血红蛋白中谷氨酸被缬氨酸取代。（图片来源：Rao, A.、Tag, A.、Ryan, K. 与 Fletcher, S.，德州农工大学生物系）',
 ('3-4-proteins', 'fs-id1167067179620'):
  '图 3.30 α 螺旋与 β 折叠片是蛋白质的二级结构，由肽骨架中的羰基氧与氨基氢之间形成氢键而稳定。某些氨基酸更易形成 α 螺旋，另一些则倾向形成 β 折叠片。黑色＝碳，白色＝氢，蓝色＝氮，红色＝氧。图片来源：Rao, A.、Ryan, K.、Fletcher, S. 与 Tag, A.，德州农工大学生物系',
 ('3-4-proteins', 'fs-id1167066867282'):
  '图 3.32 观察图示中蛋白质结构的四个层次。图片来源：Rao, A.、Ryan, K. 与 Tag, A.，德州农工大学生物系',
}

STANDARDS_LABELS = {
 'Big Idea': '大观念', 'Topic': '主题', 'Learning Objective': '学习目标',
 'Essential Knowledge': '必备知识', 'Science Practice': '科学实践',
 'AP® Biology': 'AP® 生物学', 'Essential Knowledge Statement': '必备知识陈述',
 'Biology': '生物学', 'For AP': 'AP® 课程', 'Book Section': '教材章节',
 'Suggested OpenStax Reading and Related Lab from the AP® Biology Investigative Labs.':
  '建议阅读的 OpenStax 章节及 AP® 生物学探究实验中的相关实验',
 'Suggested End of Chapter Questions': '建议完成的章末习题', 'Chap:Ques': '章:题号',
 'AP® Biology Topic': 'AP® 生物学主题',
 'Overview for course/science practices': '课程与科学实践总览',
}

def translate_figure(key, en):
    zh = FIGURES.get(key)
    if not zh:
        return None
    z = en
    z = re.sub(r'(<span class="os-title-label">)([^<]*)(</span>)',
               lambda m: m.group(1) + STANDARDS_LABELS.get(m.group(2).strip(), '图') + m.group(3), z)
    m = re.search(r'(<span class="os-caption">)([\s\S]*?)(</span>\s*</figcaption>)', z)
    if m:
        z = z[:m.start(2)] + H.escape(zh, quote=False) + z[m.end(2):]
    return z

# Standard tables (2e revised alignment tables): translate labels + core AP framework phrases
TOPIC_ZH = {
 '1.1 Structure of Water and Hydrogen Bonding': '1.1 水的结构与氢键',
 'Structure of Water and Hydrogen Bonding': '水的结构与氢键',
 '1.2 Elements of Life': '1.2 生命的元素',
 'Elements of Life': '生命的元素',
 '1.3 Introduction to Macromolecules': '1.3 大分子导论',
 'Introduction to Macromolecules': '大分子导论',
 '1.4 Carbohydrates': '1.4 碳水化合物',
 'Carbohydrates': '碳水化合物',
 '1.5 Lipids': '1.5 脂质',
 'Lipids': '脂质',
 '1.6 Nucleic Acids': '1.6 核酸',
 'Nucleic Acids': '核酸',
 '1.7 Proteins': '1.7 蛋白质',
 'Proteins': '蛋白质',
 '2.1 Cell Structure and Function': '2.1 细胞结构与功能',
 'Cell Structure and Function': '细胞结构与功能',
 '2.2 Cell Size': '2.2 细胞大小',
 'Cell Size': '细胞大小',
 '2.3 Plasma Membrane': '2.3 质膜',
 'Plasma Membrane': '质膜',
 '2.4 Membrane Permeability': '2.4 膜通透性',
 'Membrane Permeability': '膜通透性',
 '2.5 Membrane Transport': '2.5 膜运输',
 'Membrane Transport': '膜运输',
 '2.6 Facilitated Diffusion': '2.6 协助扩散',
 'Facilitated Diffusion': '协助扩散',
 '2.7 Tonicity and Osmoregulation': '2.7 渗透压与渗透调节',
 'Tonicity and Osmoregulation': '渗透压与渗透调节',
 '2.8 Mechanisms of Transport': '2.8 运输机制',
 'Mechanisms of Transport': '运输机制',
 '2.9 Cell Compartmentalization': '2.9 细胞区室化',
 'Cell Compartmentalization': '细胞区室化',
 '2.10 Origins of Cell Compartmentalizations': '2.10 细胞区室化的起源',
 'Origins of Cell Compartmentalizations': '细胞区室化的起源',
 '3.1 Enzymes': '3.1 酶',
 'Enzymes': '酶',
 '3.2 Environmental Impacts on Enzyme Function': '3.2 环境对酶功能的影响',
 'Environmental Impacts on Enzyme Function': '环境对酶功能的影响',
 '3.3 Cellular Energy': '3.3 细胞能量',
 'Cellular Energy': '细胞能量',
 '3.4 Photosynthesis': '3.4 光合作用',
 'Photosynthesis': '光合作用',
 '3.5 Cellular Respiration': '3.5 细胞呼吸',
 'Cellular Respiration': '细胞呼吸',
 '4.1 Cell Communication': '4.1 细胞通讯',
 'Cell Communication': '细胞通讯',
 '4.2 Introduction to Signal Transduction': '4.2 信号转导导论',
 'Introduction to Signal Transduction': '信号转导导论',
 '4.3 Signal Transduction Pathways': '4.3 信号转导通路',
 'Signal Transduction Pathways': '信号转导通路',
 '4.4 Feedback': '4.4 反馈',
 'Feedback': '反馈',
 '4.5 Cell Cycle': '4.5 细胞周期',
 'Cell Cycle': '细胞周期',
 '4.6 Regulation of Cell Cycle': '4.6 细胞周期的调控',
 'Regulation of Cell Cycle': '细胞周期的调控',
 '5.1 Meiosis': '5.1 减数分裂',
 'Meiosis': '减数分裂',
 '5.2 Meiosis and Genetic Diversity': '5.2 减数分裂与遗传多样性',
 'Meiosis and Genetic Diversity': '减数分裂与遗传多样性',
 '5.3 Mendelian Genetics': '5.3 孟德尔遗传学',
 'Mendelian Genetics': '孟德尔遗传学',
 '5.4 Non-Mendelian Genetics': '5.4 非孟德尔遗传学',
 'Non-Mendelian Genetics': '非孟德尔遗传学',
 '5.5 Environmental Effects on Phenotype': '5.5 环境对表型的影响',
 'Environmental Effects on Phenotype': '环境对表型的影响',
 '6.1 DNA and RNA Structure': '6.1 DNA 与 RNA 的结构',
 'DNA and RNA Structure': 'DNA 与 RNA 的结构',
 '6.2 DNA Replication': '6.2 DNA 复制',
 'DNA Replication': 'DNA 复制',
 '6.3 Transcription and RNA Processing': '6.3 转录与 RNA 加工',
 'Transcription and RNA Processing': '转录与 RNA 加工',
 '6.4 Translation': '6.4 翻译',
 'Translation': '翻译',
 '6.5 Regulation of Gene Expression': '6.5 基因表达调控',
 'Regulation of Gene Expression': '基因表达调控',
 '6.6 Gene Expression and Cell Specialization': '6.6 基因表达与细胞特化',
 'Gene Expression and Cell Specialization': '基因表达与细胞特化',
 '6.7 Mutations': '6.7 突变',
 'Mutations': '突变',
 '6.8 Biotechnology': '6.8 生物技术',
 'Biotechnology': '生物技术',
 '7.1 Introduction to Natural Selection': '7.1 自然选择导论',
 'Introduction to Natural Selection': '自然选择导论',
 '7.2 Natural Selection': '7.2 自然选择',
 'Natural Selection': '自然选择',
 '7.3 Artificial Selection': '7.3 人工选择',
 'Artificial Selection': '人工选择',
 '7.4 Population Genetics': '7.4 种群遗传学',
 'Population Genetics': '种群遗传学',
 '7.5 Hardy-Weinberg Equilibrium': '7.5 哈迪-温伯格平衡',
 'Hardy-Weinberg Equilibrium': '哈迪-温伯格平衡',
 '7.6 Evidence of Evolution': '7.6 演化的证据',
 'Evidence of Evolution': '演化的证据',
 '7.7 Common Ancestry': '7.7 共同祖先',
 'Common Ancestry': '共同祖先',
 '7.8 Continuing Evolution': '7.8 持续的演化',
 'Continuing Evolution': '持续的演化',
 '7.9 Phylogeny': '7.9 系统发育',
 'Phylogeny': '系统发育',
 '7.10 Speciation': '7.10 物种形成',
 'Speciation': '物种形成',
 '7.11 Variations in Population': '7.11 种群中的变异',
 'Variations in Population': '种群中的变异',
 '7.12 Origins of Life on Earth': '7.12 地球生命的起源',
 'Origins of Life on Earth': '地球生命的起源',
 '8.1 Response to Environment': '8.1 对环境的响应',
 'Response to Environment': '对环境的响应',
 '8.2 Energy Flow Through Ecosystems': '8.2 生态系统中的能量流动',
 'Energy Flow Through Ecosystems': '生态系统中的能量流动',
 '8.3 Population Ecology': '8.3 种群生态学',
 'Population Ecology': '种群生态学',
 '8.4 Effect of Density on Population': '8.4 密度对种群的影响',
 'Effect of Density on Population': '密度对种群的影响',
 '8.5 Community Ecology': '8.5 群落生态学',
 'Community Ecology': '群落生态学',
 '8.6 Biodiversity': '8.6 生物多样性',
 'Biodiversity': '生物多样性',
 '8.7 Disruptions in Ecosystems': '8.7 生态系统的扰动',
 'Disruptions in Ecosystems': '生态系统的扰动',
}

STANDARDS_PHRASE = {
 '1. Evolution: The process of evolution drives the diversity and unity of life.':
  '1. 演化：演化过程驱动生命的多样性与统一性。',
 '2. Energetics: Biological systems use energy and molecular building blocks to grow, reproduce, and maintain dynamic homeostasis.':
  '2. 能量学：生物系统利用能量与分子构件实现生长、繁殖并维持动态稳态。',
 '3. Information Storage, Transmission, and Response: Living systems receive, process, and respond to information.':
  '3. 信息储存、传递与响应：生命系统接收、处理并响应信息。',
 '4. Systems Interactions: Biological systems interact, and these systems and their interactions exhibit complex properties.':
  '4. 系统相互作用：生物系统之间相互作用，这些系统及其相互作用表现出复杂性质。',
}

EXTRA_PHRASE = {
 'Section 2.1: Atoms, Isotopes, Ions, and Molecules: The Building Blocks': '节 2.1：原子、同位素、离子与分子：生命的基本构件',
 'Section 2.3: Carbon': '节 2.3：碳',
 'Section 22.3 Needs of Prokaryotes': '节 22.3 原核生物的需求',
 'Section 3.5 Nucleic Acids': '节 3.5 核酸',
 'Section 14.2 DNA Structure and Function': '节 14.2 DNA 结构与功能',
 'Section 14.2': '节 14.2',
 'Chapter 21 Q 49 SPCQ': '第 21 章 第 49 题 科学实践挑战题',
 'Chapter 7 supports Topic 3.5. Specific sections are mentioned below for different Essential Knowledge Statements.':
  '第 7 章对应主题 3.5。下列具体章节分别对应不同的必备知识陈述。',
 'Section 7.1Energy in Living Systems': '节 7.1 生命系统中的能量',
 'Section 7.2 Glycolysis': '节 7.2 糖酵解',
 'Section 7.6 Connections of Carbohydrate, Protein, and Lipid Metabolic Pathways':
  '节 7.6 碳水化合物、蛋白质与脂质代谢途径的联系',
 'Sections 4.1 and 4.2 contain introductory material on the cell. Read this at the beginning of Unit 2 study.':
  '节 4.1 与 4.2 包含细胞的入门材料，建议在第 2 单元学习开始时阅读。',
 'Readings for this topic support Lab 4': '本主题的阅读材料对应实验 4',
 '(Needed chemistry background)': '（所需化学背景知识）',
 'Much of the content after “Hydrocarbons” is beyond the scope of the course.':
  '「烃」之后的大部分内容超出本课程范围。',
 '(Read Section 4.5 for background on microtubules.)': '（阅读节 4.5 以了解微管的背景知识。）',
 '(Read for Unit 6 introduction and context.)': '（供第 6 单元导言与背景阅读。）',
 '(Read 14.3 for introduction and context)': '（阅读 14.3 了解导言与背景）',
 '(Chapter 36.7 from 1601 on is optional out-of-scope reading.)':
  '（第 36.7 节自 1601 页起为可选课外阅读。）',
 '(Background on microtubules. This is needed context for mitosis and meiosis.)':
  '（微管背景知识，是有丝分裂与减数分裂的必要背景。）',
 '(Lab 4)': '（实验 4）',
 'Book Content Supports Investigation 4: Diffusion and Osmosis in AP® Biology Investigative Labs':
  '教材内容支持 AP® 生物学探究实验之实验 4：扩散与渗透',
 'Book Content Supports Investigation 13: Enzyme Activity in AP® Biology Investigative Labs':
  '教材内容支持 AP® 生物学探究实验之实验 13：酶活性',
 'Book Content Supports Investigation 5: Photosynthesis in AP® Biology Investigative Labs':
  '教材内容支持 AP® 生物学探究实验之实验 5：光合作用',
 'Book Content Supports Investigation 6: Cellular Respiration in AP® Biology Investigative Labs':
  '教材内容支持 AP® 生物学探究实验之实验 6：细胞呼吸',
 'Book Content Supports Investigation 7: Cell Division: Mitosis and Meiosis in AP® Biology Investigative Labs':
  '教材内容支持 AP® 生物学探究实验之实验 7：细胞分裂：有丝分裂与减数分裂',
 'Book Content Supports Investigation 1: Artificial Selection in AP® Biology Investigative Labs':
  '教材内容支持 AP® 生物学探究实验之实验 1：人工选择',
 'Book Content Supports Investigation 2: Mathematical Modeling: Hardy-Weinberg in AP® Biology Investigative Labs':
  '教材内容支持 AP® 生物学探究实验之实验 2：数学建模：哈迪-温伯格平衡',
 'Book Content Supports Investigation 12: Fruit Fly Behavior in AP® Biology Investigative Labs':
  '教材内容支持 AP® 生物学探究实验之实验 12：果蝇行为',
 'Content Supports Investigation 10: Energy Dynamics in AP® Biology Investigative Labs':
  '内容支持 AP® 生物学探究实验之实验 10：能量动态',
 'Book Content Supports the following labs in AP® Biology Investigative Labs':
  '教材内容支持 AP® 生物学探究实验中的下列实验',
 '•Investigation 3: Comparing DNA Sequences to Understand Evolutionary Relationships with BLAST':
  '• 实验 3：利用 BLAST 比较 DNA 序列以理解演化关系',
 '•Investigation 8: Biotechnology: Bacterial Transformation': '• 实验 8：生物技术：细菌转化',
 '• Investigation 9: Biotechnology: Restriction Enzyme Analysis of DNA': '• 实验 9：生物技术：DNA 限制性内切酶分析',
 '•Investigation 11: Molecular Basis of Inheritance': '• 实验 11：遗传的分子基础',
 '•Investigation 4: Diffusion and Osmosis': '• 实验 4：扩散与渗透',
 'Overview for course/science practices': '课程与科学实践总览',
 'Suggested OpenStax Reading and Related Lab from the AP® Biology Investigative Labs.':
  '建议阅读的 OpenStax 章节及 AP® 生物学探究实验中的相关实验',
 'Suggested End of Chapter Questions': '建议完成的章末习题',
 'Chap:Ques': '章:题号',
}
def _std_para(s):
    s = re.sub(r'\s+', ' ', s).strip()
    s = re.sub(r'^(?:大观念|主题|学习目标|必备知识|科学实践)\s*[:：]?\s*', '', s)
    m = re.match(r'^Section\s+(\d+(?:\.\d+)?)\s*:?\s*(.+)$', s)
    if m and m.group(2).strip() in TOPIC_ZH:
        return '节 ' + m.group(1) + ' ' + TOPIC_ZH[m.group(2).strip()]
    m = re.match(r'^Sec\.?\s+(\d+(?:\.\d+)?)\s*:?\s*(.+)$', s)
    if m and m.group(2).strip() in TOPIC_ZH:
        return '节 ' + m.group(1) + ' ' + TOPIC_ZH[m.group(2).strip()]
    m = re.match(r'^Topic\s+(\d+\.\d+)\s+(.+)$', s)
    if m:
        rest = m.group(2).strip()
        tail = ''
        if 'Book Content Supports' in rest:
            rest, extra = rest.split('Book Content Supports', 1)
            tail = '；教材内容支持' + extra.strip()
        return '主题 ' + m.group(1) + ' ' + TOPIC_ZH.get(rest.strip(), rest.strip()) + tail
    m = re.match(r'^(\d+\.\d+)\s+(.+)$', s)
    if m and m.group(2).strip() in TOPIC_ZH:
        return m.group(1) + ' ' + TOPIC_ZH[m.group(2).strip()]
    return None

TOPIC_ALT = '|'.join(re.escape(k) for k in sorted(TOPIC_ZH, key=len, reverse=True))

def translate_standard_table(en):
    """Translate revised 2e AP standards alignment tables while preserving structure."""
    z = en
    def summary(m):
        val = m.group(1)
        zh = val
        for a, b in [
            (r'Table with two columns and three rows\.', '两列三行的表格。'),
            (r'Top left cell reads: ', '左上单元格内容：'),
            (r'Top right cell reads: ', '右上单元格内容：'),
            (r'Second left cell reads: ', '第二行左单元格内容：'),
            (r'Second right cell reads: ', '第二行右单元格内容：'),
            (r'Third left cell reads: ', '第三行左单元格内容：'),
            (r'Third right cell reads: ', '第三行右单元格内容：'),
        ]:
            zh = re.sub(a, b, zh)
        return 'data-summary="' + H.escape(zh, quote=True) + '"'
    z = re.sub(r'data-summary="([^"]*)"', summary, z)
    for k, v in STANDARDS_LABELS.items():
        z = re.sub(r'(<strong>)' + re.escape(k) + r'(</strong>)',
                   lambda m: m.group(1) + v + m.group(2), z)
        z = z.replace('>' + k + '<', '>' + v + '<')
    for k, v in STANDARDS_PHRASE.items():
        z = z.replace(k, v)
    for k, v in sorted(EXTRA_PHRASE.items(), key=lambda x: -len(x[0])):
        z = z.replace(k, v)
    # translate topic-name cells inside <td> (with optional trailing whitespace)
    z = re.sub(r'(<td[^>]*>\s*)(\d+\.\d+)\s+(' + TOPIC_ALT + r')(?=\s*</td>)',
               lambda m: m.group(1) + m.group(2) + ' ' + TOPIC_ZH[m.group(3)], z)
    # translate cells with Topic/Section prefix + topic names
    def cell_translate(inner):
        plain = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', inner)).strip()
        zh = _std_para(plain)
        if zh:
            return H.escape(zh, quote=False)
        # translate individual <p> or bare text lines containing Section references
        def line_repl(pm):
            content = pm.group(2)
            plain2 = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', content)).strip()
            zh2 = translate_section_refs(plain2)
            for k, v in sorted(EXTRA_PHRASE.items(), key=lambda x: -len(x[0])):
                zh2 = zh2.replace(k, v)
            zh2 = translate_topic_titles(zh2)
            def paren(m):
                nm = m.group(2).strip()
                z = section_zh(nm) or nm
                return '（节 ' + m.group(1) + ' ' + z + '）'
            zh2 = PAREN_REF_RE.sub(paren, zh2)
            zh2 = translate_paren_notes(zh2)
            if zh2 != plain2:
                return pm.group(1) + H.escape(zh2, quote=False) + pm.group(3)
            return pm.group(0)
        inner2 = re.sub(r'(<p[^>]*>)([\s\S]*?)(</p>)', line_repl, inner)
        if inner2 == inner and '<' not in inner:
            zh2 = translate_section_refs(plain)
            if zh2 != plain:
                return H.escape(zh2, quote=False)
        return inner2
    z = re.sub(r'(<t[dh][^>]*>)([\s\S]*?)(</t[dh]>)',
               lambda m: m.group(1) + cell_translate(m.group(2)) + m.group(3), z)
    # final pass for remaining English topic/section phrases inside translated cells
    def final_cell(m):
        inner = m.group(2)
        if not re.search(r'[A-Za-z]{4}', inner):
            return m.group(0)
        t = re.sub(r'(<p[^>]*>)([\s\S]*?)(</p>)',
                   lambda pm: pm.group(1) + translate_topic_titles(translate_section_refs(translate_paren_notes(pm.group(2)))) + pm.group(3), inner)
        return m.group(1) + t + m.group(3)
    z = re.sub(r'(<td[^>]*>)([\s\S]*?)(</td>)', final_cell, z)
    return z

# Section short-title -> reviewed Chinese from Biology for AP® Courses 1e (loaded at runtime)
SECTION_ZH = {}

SECTION_EXTRA = {
 'Evolution Connection': '演化联系',
 'Excitation-Contraction Coupling': '兴奋-收缩耦联',
 'DNA Structure and Function': 'DNA 结构与功能',
 'Genome Fusion and the Evolution of Eukaryotes': '基因组融合与真核生物的演化',
 'Needs of Prokaryotes': '原核生物的需求',
 'for background on microtubules.)': '以了解微管的背景。）',
 'Eukaryotic Post-transciptional Gene Regulation': '真核生物转录后基因调控',
 'Organizing Life on Earth 31.2 Evolution Connection': '地球生命的组织 31.2 演化联系',
 'Climate and the Effect of Global Climate Change': '气候与全球气候变化的影响',
}

def section_zh(name):
    name = name.strip().rstrip('.').strip()
    if name in SECTION_EXTRA: return SECTION_EXTRA[name]
    # Try longest known English title contained at start of the phrase
    for k in sorted(SECTION_ZH, key=len, reverse=True):
        if name.startswith(k):
            rest = name[len(k):].strip()
            return SECTION_ZH[k] + (' ' + rest if rest else '')
    return None


# Additional reviewed/common section titles and topic names for the alignment table
SECTION_EXTRA.update({
 'DNA Structure and Sequencing': 'DNA 的结构与测序',
 'RNA Processing in Eukaryotes': '真核生物中的 RNA 加工',
 'Ribosomes and Protein Synthesis': '核糖体与蛋白质合成',
 'Eukaryotic Transcriptional Gene Regulation': '真核生物转录水平的基因调控',
 'Prokaryotic Transcription': '原核生物转录',
 'Evolution Connection': '演化联系',
 'Cancer and Gene Regulation': '癌症与基因调控',
 'Eukaryotic Transcription': '真核生物转录',
 'Eukaryotic Post-transcriptional Gene Regulation': '真核生物转录后基因调控',
 'Excitation-Contraction Coupling': '兴奋-收缩耦联',
 'Cell Division': '细胞分裂',
 'Eukaryotic Epigenetic Gene Regulation': '真核生物表观遗传基因调控',
 'Eukaryotic Translational and Post-translational Gene Regulation': '真核生物翻译及翻译后基因调控',
 'Mitosis and Meiosis in AP® Biology Investigative Labs': '有丝分裂与减数分裂（AP® 生物学探究实验）',
 'Supplemental': '补充内容',
 'Cell Size': '细胞大小',
 'Tonicity and Osmoregulation': '渗透压与渗透调节',
 'Endosymbiosis': '内共生',
 'Genome Fusion and the Evolution of Eukaryotes': '基因组融合与真核生物的演化',
 'Enzymes': '酶',
 'Photosynthesis': '光合作用',
 'Cellular Respiration': '细胞呼吸',
 'Chromosomal Theory and Genetic Linkage': '染色体遗传理论与基因连锁',
 'Virus Infections and Hosts': '病毒感染与宿主',
 'Regulation of Gene Expression': '基因表达调控',
 'Prokaryotic Gene Regulation': '原核生物基因调控',
 'Biotechnology': '生物技术',
 'Artificial Selection': '人工选择',
 'Mathematical Modeling': '数学建模',
 'Hardy-Weinberg in AP® Biology Investigative Labs': '哈迪-温伯格平衡（AP® 生物学探究实验）',
 'Reconnection and Rate of Speciation': '重新连接与物种形成速率',
 'Response to Environment': '对环境的响应',
 'Energy Flow Through Ecosystems': '生态系统中的能量流动',
 'Levels of Ecological Study': '生态研究的层次',
 'Role of Prokaryotes in the Ecosystem': '原核生物在生态系统中的作用',
 'Cooperation between Bacteria and Eukaryotes': '细菌与真核生物的合作',
 'Nitrogen Fixation': '固氮作用',
 'Population Demographics': '种群人口统计学',
 'Genetics': '遗传学',
})

SECTION_REF_RE = re.compile(
    r'(Section|Sec\.?)\s*(\d+(?:\.\d+)?)\s*:?\s*([A-Z][^•\n]*?)(?=(?:Section|Sec\.?)\s*\d+(?:\.\d+)?|\(|\s+•|$)')
PAREN_REF_RE = re.compile(r'\(\s*(?:Section|Sec\.?)\s*(\d+(?:\.\d+)?)\s+([^)]*?)\s*\)')
ALT_TOPIC_RE = re.compile(r'\bTopic\s+(\d+\.\d+)\s+(' + '|'.join(re.escape(k) for k in sorted(TOPIC_ZH, key=len, reverse=True)) + r')\b')

def translate_topic_titles(text):
    text = ALT_TOPIC_RE.sub(lambda m: '主题 ' + m.group(1) + ' ' + TOPIC_ZH[m.group(2)], text)
    # Section 14.2 DNA Structure and Sequencing etc., handled by translate_section_refs
    return text

def translate_paren_notes(text):
    def repl(m):
        inner = m.group(1)
        if not re.search(r'[A-Za-z]{4}', inner):
            return m.group(0)
        zh = inner
        # "Evolution Connection: Endosymbiosis", "Excitation-Contraction Coupling"
        colon = zh.split(':', 1)
        if len(colon) == 2 and colon[0].strip() in SECTION_EXTRA:
            zh = SECTION_EXTRA[colon[0].strip()] + '：' + SECTION_EXTRA.get(colon[1].strip(), colon[1].strip())
        elif zh.strip() in SECTION_EXTRA:
            zh = SECTION_EXTRA[zh.strip()]
        else:
            parts = [SECTION_EXTRA.get(x.strip(), x.strip()) for x in zh.split(' and ')]
            zh = ' 与 '.join(parts)
        return '（' + zh + '）'
    return re.sub(r'\(([^()]*[A-Za-z]{4}[^()]*)\)', repl, text)

def translate_section_refs(text):
    """Replace 'Section X.Y English Title' phrases with Chinese inside table cells."""
    def repl(m):
        num = m.group(2)
        name = m.group(3).strip().rstrip('.,;').strip()
        zh = section_zh(name)
        if not zh:
            return m.group(0)
        return '节 ' + num + ' ' + zh
    return SECTION_REF_RE.sub(repl, text)


MANUAL_EXTRA = {
 ('preface', 'blk-00011'): '<h3 data-type="title">关于<em data-effect="italics">《AP® 生物学课程 2e》</em></h3>',
 ('preface', 'blk-00023'): '<h4 data-type="title">第二版的修订</h4>',
 ('preface', 'blk-00025'): '<h4 data-type="title">书中问题的答案</h4>',
 ('preface', 'blk-00027'): '<h3 data-type="title">其他资源</h3>',
 ('preface', 'blk-00029'): '<h4 data-type="title">学生与教师资源</h4>',
 ('preface', 'blk-00031'): '<h4 data-type="title">社区中心</h4>',
 ('preface', 'blk-00033'): '<h4 data-type="title">合作伙伴资源</h4>',
 ('preface', 'blk-00035'): '<h3 data-type="title">关于作者</h3>',
 ('preface', 'blk-00037'): '<h4 data-type="title">资深贡献作者</h4>',
 ('preface', 'blk-00039'): '<h4 data-type="title">贡献作者</h4>',
 ('preface', 'fs-id1169900896707'):
  '<p id="fs-id1169900896707"><strong>Julianne Zedalis，加州拉霍亚主教中学</strong><span data-type="newline"><br></span>'
  'Julianne Zedalis 教授 AP<sup>®</sup> 生物学已逾二十年。她曾与其他高中 AP<sup>®</sup> 教师、大学教职人员及美国国家科学基金会合作，'
  '参与大学理事会修订与测试新版 AP<sup>®</sup> 课程框架的工作，后获选担任大学理事会课程开发与评估委员会主席。</p>',
 ('preface', 'fs-id1169903805324'):
  '<p id="fs-id1169903805324">Connie Rye，东密西西比社区学院<span data-type="newline"><br></span>'
  'Robert Wise，威斯康星大学奥什科什分校<span data-type="newline"><br></span>'
  'Vladimir Jurukovski，萨福克县社区学院<span data-type="newline"><br></span>'
  'Jean DeSaix，北卡罗来纳大学教堂山分校<span data-type="newline"><br></span>'
  'Jung Choi，佐治亚理工学院<span data-type="newline"><br></span>'
  'Yael Avissar，罗德岛学院<span data-type="newline"><br></span>'
  'Joy Killough，伍德韦斯特高中（荣休）</p>',
 ('2-review-questions', 'blk-00021'):
  '<ol data-type="question-answers" type="a">\n'
  '            <li data-type="question-answer" data-correctness="">\n'
  '                <div data-type="answer-content"><math alttext="27">\n  <mn>27</mn>\n</math></div>\n            </li>\n'
  '            <li data-type="question-answer" data-correctness="">\n'
  '                <div data-type="answer-content"><math alttext="77">\n  <mn>77</mn>\n</math></div>\n            </li>\n'
  '            <li data-type="question-answer" data-correctness="">\n'
  '                <div data-type="answer-content"><math alttext="100">\n  <mn>100</mn>\n</math></div>\n            </li>\n'
  '            <li data-type="question-answer" data-correctness="">\n'
  '                <div data-type="answer-content"><math alttext="108">\n  <mn>108</mn>\n</math></div>\n            </li></ol>',
 ('3-4-proteins', 'tab-ch03-04-01'):
  '<table id="tab-ch03-04-01" class="top-titled" data-summary=""><thead>\n\n<tr>\n'
  '<th scope="col">类型</th><th scope="col">例子</th><th scope="col">功能</th>\n</tr>\n</thead><tbody>\n'
  '<tr><td>消化酶</td><td>淀粉酶、脂肪酶、胃蛋白酶、胰蛋白酶</td><td>通过将营养物质分解为单体单元帮助消化食物</td></tr>\n'
  '<tr><td>运输</td><td>血红蛋白、白蛋白</td><td>在血液或淋巴中运载物质至全身</td></tr>\n'
  '<tr><td>结构</td><td>肌动蛋白、微管蛋白、角蛋白</td><td>构建不同结构，如细胞骨架</td></tr>\n'
  '<tr><td>激素</td><td>胰岛素、甲状腺素</td><td>协调不同身体系统的活动</td></tr>\n'
  '<tr><td>防御</td><td>免疫球蛋白</td><td>保护机体免受外来病原体侵害</td></tr>\n'
  '<tr><td>收缩</td><td>肌动蛋白、肌球蛋白</td><td>实现肌肉收缩</td></tr>\n'
  '<tr><td>储存</td><td>豆类储存蛋白、蛋清（白蛋白）</td><td>为胚胎与幼苗的早期发育提供营养</td></tr>\n</tbody>',
}
BLOCKS.update(MANUAL_EXTRA)
