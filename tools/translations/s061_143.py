# -*- coding: utf-8 -*-
"""S061: 14.3 Governing the Use of Cyber Resources."""
import json, re, sys
sys.path.insert(0, 'tools/translations')
from s061_helper import nodes, footnote_block, caption_block, sub
from s061_q import save_direct

slug = '14-3-governing-the-use-of-cyber-resources'
TITLE = '14.3 网络资源使用的治理'
bm = {b['id']: b for b in json.load(open('data/books/introduction-computer-science/pages/%s.json' % slug, encoding='utf-8'))['blocks']}
Z = {}

H = {
 'title-' + slug: '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">%s</span></h2>' % TITLE,
 'page_3aa1e7d8-8556-4268-998b-8989ea65c7c7_titlecreatedbycookbook': '<h2 data-type="document-title" id="page_3aa1e7d8-8556-4268-998b-8989ea65c7c7_titlecreatedbycookbook" data-rex-keep="true"><span class="os-number">14.3</span>\n<span class="os-divider"> </span>\n<span data-type="" itemprop="" class="os-text">网络资源使用的治理</span></h2>',
 'blk-00001': '<h3 data-type="title">学习目标</h3>',
 'blk-00003': '<h3 data-type="title">网络经济学</h3>',
 'blk-00005': '<h4 data-type="title" class="os-subtitle">\n  <span class="os-subtitle-label">全球网络战略</span></h4>',
 'blk-00007': '<h3 data-type="title">负责任计算基础</h3>',
 'blk-00009': '<h4 data-type="title" class="os-subtitle">\n  <span class="os-subtitle-label">网络经济学与网络安全的全球合作</span></h4>',
 'blk-00011': '<h4 data-type="title">负责任数据中心</h4>',
 'blk-00013': '<h4 data-type="title">负责任基础设施</h4>',
 'blk-00015': '<h4 data-type="title">负责任代码</h4>',
 'blk-00017': '<h4 data-type="title" class="os-subtitle">\n  <span class="os-subtitle-label">应对伦理编程问题</span></h4>',
 'blk-00019': '<h4 data-type="title">负责任数据使用</h4>',
 'blk-00021': '<h4 data-type="title">负责任系统</h4>',
 'blk-00023': '<h4 data-type="title" class="os-subtitle">\n  <span class="os-subtitle-label">从工业社会 4.0 到社会 5.0</span></h4>',
 'blk-00025': '<h4 data-type="title">负责任影响</h4>',
 'blk-00027': '<h3 data-type="title">互联网 Web/移动解决方案的网络经济学与负责任计算</h3>',
 'blk-00029': '<h3 data-type="title">云解决方案的网络经济学与负责任计算</h3>',
 'blk-00031': '<h3 data-type="title">智能生态系统解决方案的网络经济学与负责任计算</h3>',
 'blk-00033': '<h4 data-type="title" class="os-subtitle">\n  <span class="os-subtitle-label">医疗领域的负责任计算</span></h4>',
 'blk-00035': '<h3 data-type="title">超级社会解决方案的网络经济学与负责任计算</h3>',
 'blk-00037': '<h3 data-type="title">网络经济学与负责任计算对支持者及 IT 职业的意义</h3>',
 'blk-00039': '<h3 data-type="footnote-refs-title">脚注</h3>',
}
Z.update(H)

Z['para-00001'] = '<p id="para-00001">学完本节后，你将能够：</p>'
Z['list-00001'] = '''<ul id="list-00001">
    <li>理解网络经济学</li>
    <li>联系负责任计算</li>
    <li>理解网络经济学与负责任计算如何应用于互联网 Web/移动解决方案</li>
    <li>理解网络经济学与负责任计算如何应用于云解决方案</li>
    <li>理解网络经济学与负责任计算如何应用于智能生态系统解决方案</li>
    <li>理解网络经济学与负责任计算如何应用于超级社会解决方案</li>
    <li>了解网络经济学与负责任计算对 IT 支持者与职业的意义</li></ul>'''
Z['para-00002'] = nodes(bm['para-00002']['en'], [
 '优化基于云的解决方案、智能生态系统与', '超级社会', '解决方案的质量相当困难。上一节聚焦于',
 '网络安全保障', '，说明了保护 IT 解决方案免遭不当使用有多么困难。本节将探讨',
 '网络经济学', '，并理解', '负责任计算', '的重要性。'])
Z['para-00003'] = nodes(bm['para-00003']['en'], [
 '由数字信息与', '网络安全', '需求驱动的经济部门称为',
 '网络经济学', '。这包括在线经济交易的风险，以及治理网络安全与网络经济学所需的监管监督。'])
Z['para-00004'] = nodes(bm['para-00004']['en'], [
 '在网络经济学中，至少有三个关键网络安全方面需要政策与立法来帮助降低风险。第一是在线',
 '身份盗用', '，指非法占有和使用个人的个人身份信息（PII）。身份盗用是网络罪犯从消费者处窃取资金的主要方式。第二是',
 '工业间谍活动', '，即监视某一组织以窃取商业机密的过程。第三是',
 '关键基础设施', '，指支撑交通、商业及其他维系日常生活所必需系统的公用事业、道路、铁路与建筑网络。'])
Z['para-00005'] = nodes(bm['para-00005']['en'], [
 '包括政府机构在内的全球组织都关注网络经济学及相关风险。美国国土安全部科学与技术局下属的“网络风险经济学”项目支持相关研究，以考察网络经济学以及现有和所需的漏洞与控制措施。',
 '40',
 '国际货币基金组织也发表了一篇考察全球网络威胁的论文，结论是全球金融体系正面临不断加剧的网络威胁，需要全球合作来应对这些威胁。',
 '41',
 '遗憾的是，迄今为止，美国及其他国家针对网络经济风险所采取的行动仍十分有限。'])
Z['para-00006'] = nodes(bm['para-00006']['en'], [
 '战略与国际研究中心维护着各国和各地区全球网络战略的索引。这些战略涵盖总体国家学说、军事战略、数字内容法规、',
 '隐私', '法、',
 '关键基础设施', '战略、有关互联网服务的商业法规，以及针对网络犯罪的战略／法规。'])
Z['para-00008'] = nodes(bm['para-00008']['en'], [
 '尽管缺乏政府及其他机构的指导，组织仍可借助', '负责任计算', '——一种应对计算领域当前与未来挑战（包括可持续性、伦理与职业素养）的系统化方法——帮助防范网络威胁。2022 年 5 月 10 日，负责任计算联盟提出了由',
 '对象管理组织（OMG）', '与 IBM、戴尔作为创始成员共同制定的负责任计算定义。'])
Z['para-00010'] = sub(bm['para-00010']['en'], {
 'Figure 14.2': '图 14.2',
 0: '尽管负责任计算阶梯的最初构想迅速演变为人们熟悉的六边形图框架（参见',
 2: '），其核心原则与指导问题在发展和实施过程中始终未变。'})
Z['para-00011'] = '<p id="para-00011">多年来，IBM 技术科学院（AoT）一直致力于负责任计算（）的各个方面：细化框架维度、与客户委员会共同验证初步构想与概念，并联合制定《负责任计算（）宣言》。宣言作为首个成果与交付物，包含技术与创新、排他性系统、数据、审慎代码、高效利用与数据中心六项价值，以及可持续性、循环性、开放性、包容性、真实性与问责制等原则。</p>'
Z['para-00012'] = '<p id="para-00012">负责任计算是应对当前及未来计算挑战（包括可持续性、伦理与职业素养）的系统化方法。它源于这样一种信念：我们需要开始以不同方式思考组织对人与地球的影响。负责任计算的例子包括：以效率与可持续性为重点设计数据中心，强调绿色能源并改进化学品、有毒材料与稀有金属的处理和处置；负责任数据使用为计算系统提供高质量输入；以及采取整体化的决策方式等。以下讨论负责任计算的各项支柱。</p>'
Z['para-00017'] = '<p id="para-00017">负责任代码是负责任计算的第三项支柱。借助该支柱，组织作出审慎的代码选择，以随着时间推移优化环境、社会与经济影响。这包括确保代码高效、减少 HTTP 请求次数和缩小页面体积等实践。</p>'
Z['para-00018'] = '<p id="para-00018">动手试一试：</p>'
Z['para-00019'] = '<p id="para-00019">你已达成目标，在 TechWorks 获得了一份初级程序员的工作。上班第一天，老板带你参加项目开发会议，新的软件包定于本周定稿。作为新团队成员，你被要求加入质量保证团队，测试软件的功能性能，并拿到了测试计划。你被告知缺陷报告分为四个级别：</p>'
Z['list-00002'] = '''<ul id="list-00002">
    <li>缺陷级别 1：软件缺失或根本不具备关键功能</li>
    <li>缺陷级别 2：关键功能无法正常工作</li>
    <li>缺陷级别 3：非关键功能缺失或运行不正常</li>
    <li>缺陷级别 4：外观及其他用户界面问题</li></ul>'''
Z['para-00022'] = sub(bm['para-00022']['en'], {
 'Figure 14.54': '图 14.54',
 ').': '）。',
 'The fifth pillar of responsible computing is responsible systems, which are inclusive systems that address bias and discrimination to promote equality for all, regardless of personal characteristics such as race, age, gender, and disability. This relates to parallel efforts being conducted in areas like explainable AI, large language models regulation, and human-centered computing in the metaverse, which strive to ensure that algorithms are based on trustworthy data. This includes efforts by the World Economic Forum to transform from Society 4.0 to Society 5.0 (': '负责任计算的第五项支柱是负责任系统，即具有包容性的系统，致力于消除偏见与歧视，促进人人平等，而不受种族、年龄、性别和残障等个人特征影响。这与可解释人工智能、大语言模型监管以及元宇宙中以人为中心的计算等领域正在开展的并行努力相关，这些努力力求确保算法基于可信数据。这也包括世界经济论坛推动从社会 4.0 向社会 5.0 转型的努力（',
 })
Z['fig-00001'] = caption_block(bm['fig-00001']['en'], {
 'fig-00001': '图 14.54 世界经济论坛的目标是创建一个使任何背景的人都能发挥自身能力创造价值的社会。（来源：Copyright Rice University, OpenStax，CC BY-NC-SA 4.0 许可）'})
Z['para-00027'] = nodes(bm['para-00027']['en'], [
 '组织在使用涉及平台服务的智能生态系统解决方案以支持三维建模、AR/VR、物联网、区块链、AI/ML 及 3D/4D 打印等活动时，往往依赖第三方提供商。为控制成本或其他质量保证措施（如软件安全、网络威胁防御以及元宇宙智能生态系统平台的',
 '网络安全保障', '方法论），可能会诱使实施方走捷径。为符合负责任计算的期望，组织应尽一切努力认真对待',
 '网络安全', '。'])
Z['para-00030'] = nodes(bm['para-00030']['en'], [
 '随着组织认识到变革的必要性，负责任计算正在创造就业机会。这包括计算机科学、',
 '信息安全', '领域的岗位，以及法律、公共政策等支持负责任计算学科的岗位。负责任计算的重要一环是伦理。若要做到负责任，组织必须具备伦理意识，一些组织还提供聚焦技术伦理的岗位，例如人工智能伦理。', '42'])
Z['blk-00041'] = footnote_block(bm['blk-00041']['en'], [
 '美国国土安全部科学与技术局，“Cyber risk economics（网络风险经济学）”，2024 年 8 月 2 日。',
 'T. Maurer 与 A. Nelson，“The global cyber threat（全球网络威胁）”，《国际货币基金组织，金融与发展》，2021 年。',
 'D. R. Polgar，“How to build a career in responsible tech（如何在负责任科技领域建立职业）”，Built In，2021 年 3 月 16 日。'])

save_direct(slug, '网络资源使用的治理', Z)
