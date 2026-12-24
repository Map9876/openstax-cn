# -*- coding: utf-8 -*-
import sys, re, json
sys.path.insert(0, 'tools/translations')
from s053_core import run2, figmap2, h3map, block_map

slug = '8-1-data-management-focus'
H3 = {
 'Learning Objectives': '学习目标',
 'Managing Your Social Media Data': '管理你的社交媒体数据',
 'Data Management in Computer and Data Science': '计算机科学与数据科学中的数据管理',
 'Data Management in the Industry': '产业中的数据管理',
 'Industry Data Management': '行业数据管理',
 'Data Management Aspects': '数据管理的各个方面',
 'Metadata Cataloging': '元数据编目',
 'Metadata Modeling': '元数据建模',
 'Data Quality': '数据质量',
 'Data Governance and Compliance': '数据治理与合规',
 'Hacked!': '遭到入侵！',
 'Data Management Roles': '数据管理角色',
 'Information Architect': '信息架构师',
 'Database Designer': '数据库设计人员',
 'Data Owner': '数据所有者',
 'Data Steward': '数据管家',
 'Database Administrator': '数据库管理员',
 'Computer Scientist': '计算机科学家',
 'Data Scientist': '数据科学家',
 'Data Management Road Map': '数据管理路线图',
 'End-to-End Data Management': '端到端数据管理',
 'Footnotes': '脚注',
}
Z = h3map(slug, H3)
Z['page_a17fe897-45af-4106-be54-9535af6d3820_titlecreatedbycookbook'] = '<h2 data-type="document-title" id="page_a17fe897-45af-4106-be54-9535af6d3820_titlecreatedbycookbook" data-rex-keep="true"><span data-type="" itemprop="" class="os-text">8.1 数据管理关注点</span></h2>'
Z.update(figmap2(slug, {
 'fig-00001': '数据科学结合了编程技能、分析系统、统计学和数据挖掘',
 'fig-00002': '该 EER 图为一个产品实体建模，表明产品要么配送、要么自提，二者不可兼得',
 'fig-00003': '数据质量框架的四个类别为内在数据质量、情境数据质量、表示数据质量和访问数据质量',
 'fig-00004': '现有数据库系统可分为非关系型和关系型两类',
}))
P = {
 'para-00001': '学完本节后，你将能够：',
 'para-00002': '在当今数字世界中，收集由计算机以数字形式存储的信息和事实，即数据，是一个直接的过程。社交媒体等许多直接和间接方式都支持数据收集。每天、每小时、每分钟都会收集大量数据。但除非能从中获益，否则这些数据并无用处，而这就要求知道如何处理这些数据。在这方面，数据就像“原油”，需要以数字方式存储，以便通过信息与知识管理系统提取信息和知识。相关的结构化数据存储在数据库管理系统中。这些知识支持任何组织中的决策者做出重要决策，例如提高某些地区的销售额、调整供应链中的供应商、减少某种产品的生产、修改招聘流程、研究社区文化以及识别客户需求。显然，需要恰当的数据管理来支持决策者。有效管理数据的研究，即数据管理，将数据视为与厂房、设备等有形资产类似的企业资产。数据管理需要制定策略，通过收集数据、存储数据、清洗数据、预处理数据并为分析准备数据来分析数据，进而支撑决策。',
 'para-00003': 'Facebook、Instagram、LinkedIn、Snapchat、TikTok、X 以及许多其他社交媒体应用都在掌控你的数据。你很可能发布了过多关于生活、工作和学校的信息，但不止是你——每个人都在社交媒体上分享数据。2024 年初公开的“史上所有数据泄露之母”（MOAB）汇总了此前多次泄露的数据，包含来自 LinkedIn、X（原 Twitter）、微博、腾讯等平台用户数据的 12 TB 信息。',
 'para-00005': '计算机科学是研究接收数据作为输入、处理数据并产生输出的计算算法的学科。计算机科学应用数学、物理学和工程学原理。硬件、软件、操作系统和应用程序协同工作，以完成计算机科学中的计算。',
 'para-00006': '数据科学是利用假设检验与算法从信息中提取知识的学科。信息是处理原始数据所得的结果。图 8.2 展示了在数据科学中取得成功所需的技能与知识。',
 'para-00007': '数据是任何企业的支柱，因为分析数据可以提升绩效、增加利润。从各种来源收集原始数据并进行处理以用于建模，约占数据科学家工作的 80%。企业项目通常涉及海量数据，无法在本地存储，因此许多企业将数据迁移到云端。企业也可能选择在云端运行应用程序以及数据库和操作系统。数据管理通常由独立的数据工程团队负责，因为大多数计算机科学家和数据科学家对数据存储与基础设施缺乏足够了解。',
 'para-00008': '数据管理在当今每个行业都很重要。其主要好处是通过一组策略控制数据访问，从而最大限度减少潜在错误。',
 'para-00009': '详细阐述在零售行业了解数据管理对产品营销有多大用处。（提示：例如，数据管理有助于定向广告。）',
 'para-00011': '有效数据管理涉及多个方面：元数据编目、元数据建模、数据质量（数据准确性、数据完整性和数据一致性）以及数据治理，我们将在以下小节中更详细地讨论。',
 'para-00013': '元数据的业务化表示称为元数据建模。可以利用数据库设计过程，将存储元数据的数据库概念模型设计为增强实体—关系（EER）模型（图 8.3）或统一建模语言（UML）模型。EER 和 UML 用于为大型系统设计模型。元数据建模可以覆盖这些模型的多种视图。例如，EER 模型和 UML 类图有助于表达数据模型的视图。EER 专注于数据建模，而 UML 表示法可借助其他图示表达信息系统的综合模型。',
 'para-00014': '衡量数据在多大程度上体现其用途或适用性的指标称为数据质量（DQ）。在一种决策情境中质量可接受的数据，在另一种情境中可能被视为质量较差。数据质量决定了数据对企业的内在价值。企业可能使用“垃圾进，垃圾出”（GIGO）这一概念，即输出质量取决于输入质量。低劣的数据质量会在不同管理层面以多种方式影响组织。例如，它会对日常运营产生负面影响；而在战略层面，它会对决策产生重大影响。数据质量是一个多维概念，每个维度代表单一方面，如视图、标准或度量。数据质量兼含客观与主观视角，可对不同的数据质量维度进行分类。数据质量框架包含四类：内在数据质量、情境数据质量、表示数据质量和访问数据质量，如图 8.4 所示。',
 'para-00015': '在内在数据质量类别中，数据准确性指为某对象存储的数据值是否正确，且它通常与其他数据质量维度相关。我们可以把数据可靠性视为数据准确性的一部分。特定数据集中所有数据可用的程度、缺失数据占比最低，称为数据完整性。它至少可从三个角度看待：模式完整性（模式中缺失实体类型和属性类型的程度）、列完整性（表某列中存在缺失值的程度）以及总体完整性（总体中必要成员是否出现的程度）。数据一致性维度属于表示类别，也可从多个角度看待：一个表或多个表中冗余或重复数据的一致性、两个相关数据元素之间的一致性，以及同一数据元素在不同表中格式的一致性。可访问性维度属于访问类别，反映从底层数据源检索数据的难易程度（这通常涉及与安全性的权衡，安全性同样属于访问类别）。',
 'para-00016': '造成数据质量低下的常见原因有很多，例如：',
 'para-00017': '使企业能够依据内部设定的规则和策略管理与保障数据质量的一套清晰角色、政策和职责，称为数据治理。确保数据实践符合外部法律要求与行业标准的相关概念称为数据合规。例如，英国《通用数据保护条例》（UK-GDPR）是英国的数据安全法规，仿照欧盟 GDPR 制定，用于规范英国组织和企业如何收集、存储、使用和加工个人数据。',
 'para-00018': '借助数据治理，数据被当作资产而非负债来管理。数据治理有三个维度：技术、人员和流程。它应包含质量、安全与所有权方面的标准角色。',
 'para-00019': '在规划数据治理时，我们应回答四个问题：什么、如何、为什么以及谁。应包含哪些政策？如何将政策与企业业务流程整合？为什么需要这项政策？谁将参与这项政策？',
 'para-00020': '针对数据质量管理和数据质量改进，人们提出了不同框架：全面数据质量管理（TDQM）、全面质量管理（TQM）、能力成熟度模型集成（CMMI）、ISO 9000、信息及相关技术控制目标（COBIT）、数据管理知识体系（DMBOK）、信息技术基础设施库（ITIL）以及六西格玛。这些框架为组织提供指南，定义产品 or 流程应如何基于高质量标准。这些框架的主要问题是，如果系统未按正确流程考虑所有环节，就可能导致失败。',
 'para-00021': '作为短期解决方案，可以用数据质量元数据对数据进行标注。遗憾的是，许多数据治理工作（如果有）大多被动且临时。',
 'para-00022': 'Chegg 是一家总部位于加利福尼亚州的教育科技公司，为全国各地的学生提供教材租赁、辅导、作业协助等多种在线服务。2018 年 4 月，未经授权的一方访问了 Chegg 的数据库。该数据库存放着 Chegg 及其关联公司（如 EasyBib）的用户信息。被入侵的信息包括姓名、电子邮箱、密码和地址，但不含任何财务信息或社会保障号码。发现泄露后，Chegg 实施了通知 4000 万受影响用户的计划。攻击动机尚不清楚，但很可能是第三方意图获取信息以从身份盗窃中牟利。',
 'para-00024': '在任何组织内部，都存在多种数据管理角色，包括信息架构师、数据库设计人员、数据所有者、数据管家、数据库管理员、计算机科学家和数据科学家。以下各节将概述这些角色。',
 'para-00025': '信息架构师，也称数据架构师或信息分析师，负责设计概念数据模型（蓝图），以弥合业务流程与 IT 环境之间的鸿沟。',
 'para-00026': '信息架构师与数据库设计人员协作，后者可协助选择概念数据模型的类型（如 EER 或 UML）以及数据库建模工具。图 8.5 展示了从事数据管理的各类人员可能遇到的不同数据库系统示例。',
 'para-00033': '数据管理路线图包含多个步骤，从收集和存储数据一直到形成最终产品或决策。可用的数据库在类型和供应商上各不相同（如 SQL、Hadoop、Spark 和 MongoDB）。将数据存入数据库并不难，但整个数据管理过程大多在云端进行，这为计算机科学家和数据科学家带来了一系列新的必要技能。海量数据增长改变了数据存储与分析的方式，许多应用和数据库托管在别处数据中心的服务器上。在准备数据时，数据科学家和计算机科学家应清洗并格式化数据/信息，以用于恰当的营销用途。我们将在 8.2 数据管理系统 中更详细地讨论数据库类型及其数据结构实现。',
 'para-00034': '端到端数据管理涵盖系统内的数据生命周期。数据生命周期是帮助组织管理数据流动的过程，包括创建数据、存储数据和共享数据。',
 'para-00035': '全球定位系统（GPS）是一种主要利用数据提供路线和目的地的嵌入式系统。我们大多数人使用 GPS 查看道路施工、交通状况或寻找最短路线。',
}
for bid, txt in P.items():
    txt = txt.replace('产品 or 流程', '产品或流程')
    Z[bid] = '<p id="%s">%s</p>' % (bid, txt)

Z['list-00001'] = '<ul id="list-00001">' + ''.join('<li>%s</li>' % x for x in [
 '讨论数据管理及其与计算机科学和数据科学的关系',
 '理解数据是产业的支柱',
 '识别并解释数据管理中的关键概念',
 '区分数据管理领域的各种角色',
 '说明数据管理的现状',
]) + '</ul>'
Z['list-00002'] = '''<ul id="list-00002">
    <li>计算机处理
    <ul id="list-00003">
    <li><span data-type="term" class="no-emphasis" id="term-00016" group-by="d">重复</span>：多个数据源提供相同数据，可能产生重复记录</li>
    <li><span data-type="term" class="no-emphasis" id="term-00017" group-by="c">一致性问题</span>：数据的不同出现形式或数据不正确</li>
    <li><span data-type="term" class="no-emphasis" id="term-00018" group-by="o">客观性问题</span>：数据在每次处理中给出不同结果</li>
    <li><span data-type="term" class="no-emphasis" id="term-00019" group-by="l">计算资源有限</span>：计算资源不足，限制了相关数据的可访问性</li>
    <li><span data-type="term" class="no-emphasis" id="term-00020" group-by="a">可访问性问题</span>：存储数据量过大，难以在合理时间内访问所需信息</li>
    </ul></li>
    <li>人工干预
    <ul id="list-00004">
    <li><span data-type="term" class="no-emphasis" id="term-00021" group-by="b">有偏信息</span>：在数据生产中使用人工判断</li>
    <li><span data-type="term" class="no-emphasis" id="term-00022" group-by="r">相关性问题</span>：不同流程更新同一数据</li>
    <li><span data-type="term" class="no-emphasis" id="term-00023" group-by="d">数据质量问题</span>：数据生产者与消费者脱节</li>
    </ul></li></ul>'''
Z['blk-00045'] = '<ul data-list-type="bulleted" data-bullet-style="none"><li id="foot-00001" data-type="footnote-ref"><a role="doc-backlink" href="#footnote-ref1">1</a><span data-type="footnote-ref-content">R. E. G. Beens，“The privacy mindset of the EU vs. the US”，<em data-effect="italics">Forbes</em>。更新于 2022 年 4 月 14 日。<a href="https://www.forbes.com/sites/forbestechcouncil/2020/07/29/the-privacy-mindset-of-the-eu-vs-the-us/?sh=215a8a127d01" aria-label="前往 https://www.forbes.com/sites/forbestechcouncil/2020/07/29/the-privacy-mindset-of-the-eu-vs-the-us/?sh=215a8a127d01" data-bare-link="true">https://www.forbes.com/sites/forbestechcouncil/2020/07/29/the-privacy-mindset-of-the-eu-vs-the-us/?sh=215a8a127d01</a></span></li><li id="foot-00002" data-type="footnote-ref"><a role="doc-backlink" href="#footnote-ref2">2</a><span data-type="footnote-ref-content">ProjectPro，“Why data preparation is an important part of data science?” 更新于 2024 年 4 月 11 日。<a href="https://www.projectpro.io/article/why-data-preparation-is-an-important-part-of-data-science/242" aria-label="前往 https://www.projectpro.io/article/why-data-preparation-is-an-important-part-of-data-science/242" data-bare-link="true">https://www.projectpro.io/article/why-data-preparation-is-an-important-part-of-data-science/242</a>。</span></li></ul>'
run2(slug, '8.1 数据管理关注点', Z)
