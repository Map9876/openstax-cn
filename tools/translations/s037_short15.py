# -*- coding: utf-8 -*-
import re
from s037_core import load, save, tr, fig, auto_figs, finish, audit, heads, nodes, refs_slug

# ---- 15-key-terms ----
slug = '15-key-terms'
d = load(slug)
save(slug, '关键术语', finish(heads(d)))
audit(slug)

# ---- 15-references ----
refs_slug('15-references', '参考文献')

# ---- 15-section-summary ----
slug = '15-section-summary'
d = load(slug)
Z = heads(d, {
 'para-00002': '<p id="para-00002">内源性生物节律几乎存在于地球上的每一种生物中。内部时钟可帮助生物体预见环境变化。生物节律类型多样，周期可从数秒、数小时到数年不等；昼夜节律是指完成一个周期约需 24 小时的节律。我们可以通过分析节律的周期、相位、振幅、中值水平（mesor）与频率来刻画其组成特征。此外，还可通过构建相位反应曲线来确定内部时钟如何响应环境。</p>',
 'para-000020': '<p id="para-000020">人脑中存在一种主时钟，调控从细胞内基因与蛋白质变化到睡眠模式的各种日常节律。在哺乳动物中，该时钟位于视交叉上核（SCN），这是一群表达时钟基因、神经递质与神经肽的细胞。精巧的损毁与移植实验确立了 SCN 作为主时钟所在部位。视网膜通过多条连接通路向 SCN 传递信息，其中包括含黑视素的内在光敏视网膜神经节细胞（ipRGCs）。SCN 也表达具有反馈环的时钟基因，以调节日常节律。表现出生物节律的物种十分多样，因此仍需进一步研究这些节律过程在何时、以何种方式以及为何出现。</p>',
 'para-000021': '<p id="para-000021">关于睡眠为何存在，有若干相互重叠的假说，包括节约能量、恢复能量以及促进生长与发育。在实验室中可用多导睡眠图（PSG）测量睡眠，它可检测睡眠各阶段的变化。睡眠分为非快速眼动（NREM，含 3 个阶段）与快速眼动（REM）阶段，二者以不同类型的脑电活动模式相区分。腹外侧视前区（VLPO）中促眠神经元的「翻板式」模型与脑干和下丘脑中的促醒细胞群相互抑制，这被称为翻板式开关，并部分由乙酰胆碱、去甲肾上腺素、5-羟色胺与 GABA 等多种神经递质维持。最后，睡眠存在性别差异，这可能部分受循环激素影响。</p>',
 'para-000022': '<p id="para-000022">睡眠与昼夜节律障碍会对患者生活造成严重影响。此类疾患十分常见，却常未获治疗。本节较详细讨论的例子包括非 24 小时睡眠—觉醒障碍、发作性睡病与睡眠—觉醒时相延迟综合征。</p>',
 'para-000023': '<p id="para-000023">轮班工作、夏令时调整，或为腾出学习时间而减少睡眠，都可能导致睡眠剥夺。睡眠剥夺与昼夜系统紊乱会对人类健康产生重大负面影响，但许多病症可通过行为干预得到有效治疗。此外，缓解昼夜节律与睡眠症状还有助于改善潜在共病。</p>',
})
save(slug, '本节小结', finish(Z))
audit(slug)

# ---- 15-introduction ----
slug = '15-introduction'
d = load(slug)
Z = heads(d, {
 'page_2990bfe9-5e6c-4be6-9d95-2c3c04a27f18_titlecreatedbycookbook': '<h2 data-type="document-title" id="page_2990bfe9-5e6c-4be6-9d95-2c3c04a27f18_titlecreatedbycookbook" data-rex-keep="true"><span data-type="" itemprop="" class="os-text">引言</span></h2>',
 'blk-00003': '''<ul class="os-chapter-objectives"><li class="os-chapter-objective">
  <a class="os-chapter-objective" href="15-1-what-are-circadian-rhythms" aria-label="前往 15.1 什么是昼夜节律？" data-page-slug="15-1-what-are-circadian-rhythms" data-page-uuid="917e8173-3fe3-4c58-b674-775af4881413" data-page-fragment="">
    <span class="os-number">15.1</span>
    <span class="os-divider"> </span>
    <span data-type="" itemprop="" class="os-text">什么是昼夜节律？</span>
  </a>
</li>
<li class="os-chapter-objective">
  <a class="os-chapter-objective" href="15-2-where-are-rhythms-in-the-brain" aria-label="前往 15.2 脑中的节律位于何处？" data-page-slug="15-2-where-are-rhythms-in-the-brain" data-page-uuid="2946b4c9-6134-4111-8f48-c154ce4fc62c" data-page-fragment="">
    <span class="os-number">15.2</span>
    <span class="os-divider"> </span>
    <span data-type="" itemprop="" class="os-text">脑中的节律位于何处？</span>
  </a>
</li>
<li class="os-chapter-objective">
  <a class="os-chapter-objective" href="15-3-regulation-of-sleep" aria-label="前往 15.3 睡眠的调节" data-page-slug="15-3-regulation-of-sleep" data-page-uuid="f990eb10-8cbe-4765-b610-4c0d95545b7f" data-page-fragment="">
    <span class="os-number">15.3</span>
    <span class="os-divider"> </span>
    <span data-type="" itemprop="" class="os-text">睡眠的调节</span>
  </a>
</li>
<li class="os-chapter-objective">
  <a class="os-chapter-objective" href="15-4-disorders-of-sleep-and-circadian-rhythms" aria-label="前往 15.4 睡眠与昼夜节律障碍" data-page-slug="15-4-disorders-of-sleep-and-circadian-rhythms" data-page-uuid="f925e48e-240f-4dcc-8135-d587c463936e" data-page-fragment="">
    <span class="os-number">15.4</span>
    <span class="os-divider"> </span>
    <span data-type="" itemprop="" class="os-text">睡眠与昼夜节律障碍</span>
  </a>
</li>
<li class="os-chapter-objective">
  <a class="os-chapter-objective" href="15-5-circadian-rhythms-and-society" aria-label="前往 15.5 昼夜节律与社会" data-page-slug="15-5-circadian-rhythms-and-society" data-page-uuid="3314eb42-e4b5-44de-b559-fbf1c4f994fd" data-page-fragment="">
    <span class="os-number">15.5</span>
    <span class="os-divider"> </span>
    <span data-type="" itemprop="" class="os-text">昼夜节律与社会</span>
  </a>
</li></ul>''',
 'blk-00005': '<h4 data-type="title" class="os-subtitle">\n  <span class="os-subtitle-label">梅根·M·马奥尼 博士，埃里克·M·明茨 博士</span></h4>',
 'para-00002': '<p id="para-00002">你通常会在闹钟响起前几分钟醒来吗？午餐后的课程会不会让你格外困倦？周末可以自行安排作息时，你是否会比上班或上课的日子多睡 2—3 小时？外出度假坐飞机时，你是否经历过时差反应？这些情形都反映出你的内部生物钟如何对环境中的时间线索作出反应。从临床角度看，直到最近，这类每日昼夜时钟才被视为与疾病、人类表现和效率都相关的重要终点。对这些时钟的研究改变了航空公司机组人员的排班方式和护理轮班的组织方式，甚至职业体育也受到生物钟紊乱后果的影响。在美国多项职业体育中，向西跨时区作客的球队相比向东旅行的球队在客场比赛中处于明显劣势（Roy and Forest, 2018）。许多研究还发现，将高中开学时间推迟以更好地契合青少年的生物钟后，学生成绩更好。当你想到人类可能以 countless 种方式脱离标准昼夜循环时，就不难理解这类紊乱为何会对社会产生重大影响。本章将通过探讨<span data-type="term" id="term-00001" group-by="C">时间生物学</span>这一领域来回答这些问题；该领域研究生物体内的生物钟与生物节律。</p>',
 'para-00003': '<p id="para-00003">从细菌到哺乳动物，地球上几乎每一种生物都存在可预测的节律。你体内的节律包括基因转录周期、激素激增，以及疲劳与警觉的模式。这些节律的调控以及生物体内不同节律之间的协调，由位于脑下丘脑一小群细胞中的「主时钟」负责。该主时钟与调节睡眠阶段的其他脑区相互通信。</p>',
 'para-00004': '<p id="para-00004">生物节律对健康与疾病治疗至关重要，节律紊乱可能与癌症、糖尿病、肥胖和心脏病风险升高相关。例如，从事警察、医务或工厂夜班等轮班工作的人常经历节律紊乱，因而尤其易患某些疾病。另一方面，掌握生物节律知识有助于改进疾病治疗：例如在症状最严重的可预测时段给药，可更好地控制哮喘。</p>',
})
Z['para-00002'] = Z['para-00002'].replace('以 countless 种方式', '以无数种方式')
Z.update(auto_figs(d, {}, {}, {
}))
fig_b = next(b['en'] for b in d['blocks'] if b['id'] == 'fig-00001')
Z['fig-00001'] = fig(fig_b, None, [
 ('Predictable rhythms exist in nearly every organism on the planet from bacteria to mammals.',
  '从细菌到哺乳动物，地球上几乎每一种生物都存在可预测的节律。'),
 ('Image credit: Make It Kenya on Flickr. Public domain.', '图片来源：Flickr 上的 Make It Kenya，公有领域。'),
], '两头狮子卧在草地上：一头雄狮仰面朝天打哈欠，一头雌狮垂头睡觉。')
assert set(Z) == set(b['id'] for b in d['blocks'])
save(slug, '引言', finish(Z))
audit(slug)
