# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, 'tools/translations')
from s053_core import run2, figmap2, h3map

slug = '8-6-data-management-for-shallow-and-deep-learning-applications'
H3 = {
 'Learning Objectives': '学习目标',
 'Big Data': '大数据',
 'The Five Vs of Big Data': '大数据的 5V',
 'New Sources of Data': '新的数据来源',
 'Data and Process Integration': '数据与流程集成',
 'Data Quality and Master Data Management': '数据质量与主数据管理',
 'Data Governance': '数据治理',
 'Privacy and Security of Data': '数据隐私与安全',
 'Big Data Analytics': '大数据分析',
 'Private Data and Analytics': '私有数据与分析',
 'Analytics Process Model': '分析过程模型',
 'Data Preprocessing': '数据预处理',
 'Types of Analytics': '分析类型',
 'Predictive Analytics': '预测分析',
 'Postprocessing of Analytical Models': '分析模型的后处理',
 'Evaluating Analytics': '分析评估',
 'Machine Learning': '机器学习',
 'Big Data Analytics Frameworks for Shallow Machine Learning': '面向浅层机器学习的大数据分析框架',
 'MapReduce': 'MapReduce',
 'Hadoop Framework': 'Hadoop 框架',
 'SQL on Hadoop': 'Hadoop 上的 SQL',
 'Apache Spark Framework': 'Apache Spark 框架',
 'Streaming Big Data Analytics': '流式大数据分析',
 'On-Premises vs. Cloud Solutions': '本地部署与云端方案',
 'Searching Unstructured Data and Enterprise Search': '非结构化数据检索与企业搜索',
 'Cognitive Analytics and Artificial Intelligence': '认知分析与人工智能',
 'Cognitive Computing': '认知计算',
 'Sample AI Applications': '人工智能应用示例',
 'Reinforcement and Transfer Learning': '强化学习与迁移学习',
 'Cognitive Analytics Frameworks for Deep Machine Learning': '面向深度机器学习的认知分析框架',
 'Spark MLlib': 'Spark MLlib',
 'MXNet': 'MXNet',
 'Google TensorFlow': 'Google TensorFlow',
 'Azure Machine Learning Platform and Microsoft Cognitive Toolkit': 'Azure 机器学习平台与 Microsoft Cognitive Toolkit',
 'MPP Is NYSE VIP': 'MPP 即纽约证券交易所 VIP',
 'Massively Parallel Processing (MPP) Databases': '大规模并行处理（MPP）数据库',
 'Footnotes': '脚注',
}
Z = h3map(slug, H3)
Z['page_3f1b759b-5dec-4721-9c75-37f3e2c58b24_titlecreatedbycookbook'] = '<h2 data-type="document-title" id="page_3f1b759b-5dec-4721-9c75-37f3e2c58b24_titlecreatedbycookbook" data-rex-keep="true"><span class="os-number">8.6</span>\n<span class="os-divider"> </span>\n<span data-type="" itemprop="" class="os-text">浅层与深度学习应用的数据管理</span></h2>'
Z.update(figmap2(slug, {
 'fig-00001': '大数据的 5V 为数据量、速度、多样性、真实性和价值',
 'fig-00002': '图中展示了分析过程模型的三个阶段',
 'fig-00003': '可用于分析数据以做出业务决策的技术有很多种',
 'fig-00004': '数据输入阶段之后，先执行 Map，再执行 Reduce 以产生输出',
 'fig-00005': '人工智能的组成部分包括语法、语义和推理',
 'fig-00006': '深度学习过程使用人工神经网络（来源：Loxaxs/Wikimedia Commons 的“NeuralNetwork”，CC0，经修改）',
}))
def para(bid, txt): Z[bid] = '<p id="%s">%s</p>' % (bid, txt)
para('para-00001', '学完本节后，你将能够：')
Z['list-00001'] = '<ul id="list-00001">' + ''.join('<li>%s</li>' % x for x in [
 '定义大数据并解释其相关功能',
 '讨论大数据分析及其对计算机系统的影响',
 '识别并描述用于执行浅层机器学习的工具',
 '描述认知分析与人工智能',
 '识别用于执行深度学习的工具',
 '解释大规模并行处理（MPP）数据库管理系统',
]) + '</ul>'
para('para-00002', '近几年，许多企业的数据量呈指数级增长，达到大数据规模。存储、分析和检索数据已变得复杂而富有挑战性。传统数据库与存储无法应对大数据，由此催生了新的软件与硬件商业机会。数据集成旨在对异构且可能分布的数据源提供统一视图和/或统一访问。流程集成处理业务流程中任务的先后顺序，同时也管控这些流程中的数据流。数据集成同时考虑数据与流程两方面。商业智能与分析的兴起，催生了将数据整合到数据仓库中的需求。')
para('para-00003', '“大数据”一词自 20 世纪 90 年代初开始使用，通常归功于被誉为大数据之父的计算机科学家 John R. Mashey。大数据是结构化、半结构化或非结构化形式的高数据量数据。每分钟产生超过 30 万条推文，Netflix 订阅者同时流式播放超过 7 万小时视频，Apple 用户下载 3 万个应用，Instagram 用户点赞近 200 万张照片。本节研究大数据的 5V、大数据示例、新的数据来源、数据与流程集成、数据质量与数据治理，以及数据的隐私、安全与合乎伦理的使用。')
para('para-00004', '大数据帮助决策者改进决策，进而提升其产品与服务质量。大数据有许多特征。研究者将大数据的范围定义为 5V（图 8.24）：')
Z['list-00002'] = '<ul id="list-00002">' + ''.join('<li>%s</li>' % x for x in [
 '<span data-type="term" id="term-00005" group-by="v">数据量（volume）</span>：数据的规模；也称静态数据',
 '<span data-type="term" id="term-00006" group-by="v">速度（velocity）</span>：数据流入与流出的速率；也称动态数据',
 '<span data-type="term" id="term-00007" group-by="v">多样性（variety）</span>：所使用的数据类型与来源范围；即数据的多种形态',
 '<span data-type="term" id="term-00008" group-by="v">真实性（veracity）</span>：数据的不确定性；存疑的数据',
 '<span data-type="term" id="term-00009" group-by="v">价值（value）</span>：通过总拥有成本（TCO）与投资回报率（ROI）得出的实际价值',
]) + '</ul>'
para('para-00006', '传统上，企业各部门拥有彼此独立的数据与系统（即信息孤岛）。人力资源与财务等部门并未集成，也不共享现有资源，使得回答查询或核查更新十分困难。要启动分析型数据与操作型数据的融合，需要数据集成，它提供组织全部数据的一致视图。数据集成模式有多种，如数据整合、数据联邦和数据传播。使用 ETL 从多个来源捕获数据并集成到单一存储（如数据仓库）中，称为数据整合。使用企业信息集成（EII）对数据源提供统一视图，称为数据联邦。使用企业应用集成（EAI）实现源系统向目标系统同步或异步传播更新，称为数据传播。')
para('para-00009', '组织越来越广泛地实施全公司范围的数据治理计划，以规范并监督数据质量与数据集成。在数据治理中，组织旨在建立全公司范围受控且受支持的数据质量方法，并配套数据质量管理流程（即将数据作为资产而非负债来管理）。针对数据治理已提出不同框架与标准。表述清晰的数据治理计划是良好的起点。方式包括集中式（由数据科学家中心部门处理所有分析请求）、分散式（所有数据科学家直接派驻业务单元）以及混合式（集中协调的分析卓越中心，分析工作按业务单元组织）。企业应以自上而下、数据驱动的文化来催化层层传导的效应。董事会与高级管理层应积极参与分析模型的构建、实施与监控过程。')
para('para-00011', '数据安全的概念涉及以下关注点：保证数据完整性与可用性（即确保数据准确且需要时可用）、身份验证（即核实用户身份）、访问控制（即控制谁可访问数据及其可执行的操作）、保证机密性（即确保数据保密、不向未授权用户泄露）、审计（即追踪与数据相关的所有访问和活动）以及漏洞管理（即识别系统与数据中的漏洞）。为更好理解隐私，应从 RACI（负责、问责、咨询、知会）入手。<em data-effect="italics">负责（Responsible）</em>界定谁负责开发数据。<em data-effect="italics">问责（Accountable）</em>界定决定应如何处理数据的人员。<em data-effect="italics">咨询（Consulted）</em>界定为数据科学家提供建议的领域专家。<em data-effect="italics">知会（Informed）</em>界定需要及时了解工作进展的人员集合。')
para('para-00013', '尽管过去几十年存储与计算需求飞速增长，传统硬件的进步却不足以跟上。企业数据已无法妥帖容纳于标准存储中，处理大多数大数据分析任务所需的计算能力可能耗时数周或数月，甚至根本无法完成。为克服这一不足，许多新技术逐步发展起来，让多台计算机协同工作，将数据库分布到数千台商用服务器上。当计算机网络互连并协同完成同一任务时，这些计算机便构成集群。集群可视为一台计算机，但借助商用硬件，它能以更低成本大幅超越单台更强大机器的性能、可用性与可扩展性。')
para('para-00015', '分析过程模型通过一组流程提供统计分析，以解决系统问题并发掘新的市场机会。数据分析的示例应用很多，如风险分析（信用评分、欺诈检测）、营销分析（利用数据评估营销策略成效）、响应建模（对客户响应与预测值之间关系建模的统计平台）、客户细分（将客户划分为具有共同特征的群体以改进营销策略）、推荐系统（基于客户评分为产品提供建议的过滤系统）以及文本分析（识别模式以理解数据）。')
para('para-00016', '为分析应用构建可行的管理基础设施，远不只是建立一个简单的机器学习模型。它需要理解企业生态系统的所有部分如何协同工作——数据如何/从何处流入数据团队、数据处理/转换的环境、企业可视化/呈现数据的惯例，以及模型输出如何转换为其他企业应用的输入。主要目标是构建一个易于维护的流程，使模型能够迭代、性能可复现，且模型输出便于其他利益相关方理解与可视化，从而做出有依据的业务决策。实现这些目标需要选择合适的工具，并了解行业同行的做法与最佳实践。图 8.25 展示了分析过程模型的三个阶段，下文将逐一讨论。')
para('para-00018', '完成预处理后，进入分析步骤（图 8.26）。该步骤旨在从预处理后的数据中提取决策模型。构建此类模型有多种方法，如预测分析、预测模型评估、描述性分析和社会网络分析。')
para('para-00019', '使用回归（如线性回归、逻辑回归）和分类（如决策树）预测目标度量称为预测分析。评估预测模型会使用特定性能度量划分数据集。客户行为模式（如关联规则、序列规则和聚类）则属于描述性分析。')
para('para-00022', '分析模型应能解决其开发所针对的业务问题（业务相关性），在统计上应可接受（统计性能与有效性）。分析模型应便于决策者理解（可解释性），且运行时高效。衡量模型性能使用 TCO 与 ROI。总拥有成本（TCO）表示随时间拥有和运营分析模型的成本。投资回报率（ROI）的计算确定净利润与资源投入之比。')
para('para-00023', '给你一个与患有某种特定疾病的医院患者相关的数据集，要求你创建一个预测模型，用于评估对新个体进行该疾病检测。')
para('para-00025', '你会使用浅层机器学习还是深度学习来解决这个问题？请说明你的数据集以及解决这一医疗问题的思路。')
para('para-00027', '大数据分析从一组数据中创建模型，而要从数据中学习，需要机器学习（ML）算法。本节讨论 MapReduce、Hadoop 框架、Hadoop 上的 SQL、Apache Spark 框架、流式大数据分析、本地部署与云端方案，以及非结构化数据检索和企业搜索。')
para('para-00028', 'MapReduce 是一种两步计算方法，用于以可靠、容错的方式处理分布在大型商用硬件集群上的大规模（数 TB 或更大）数据集（图 8.27）。第一步是将数据分布到多台计算机上（Map），每台计算机并行对其数据分片执行计算。下一步以成对方式合并这些结果（Reduce）。')
para('para-00029', 'Hadoop 是利用集群存储和处置海量数据的分布式数据基础设施。这个用于分布式存储与处理大数据集的开源软件框架，可搭建在由普通商用硬件组成的计算机集群之上。亚马逊、Cloudera、戴尔、Oracle 和微软等许多厂商都提供了各自的 Hadoop 技术栈实现。')
para('para-00030', 'Hadoop 利用分布式特性，由三个主要组件构成：')
Z['list-00003'] = '<ul id="list-00003">' + ''.join('<li>%s</li>' % x for x in [
 'Hadoop 分布式文件系统（HDFS）：在多个（分布式）物理硬盘上存储并跟踪数据的一种方式',
 'MapReduce：跨分布式处理器处理数据的框架',
 '<span data-type="term" class="no-emphasis" id="term-00046" group-by="Y">Yet Another Resource Negotiator（YARN）</span>：一种集群管理框架，负责编排分布式计算机之间的 CPU 使用、内存和网络带宽分配',
]) + '</ul>'
para('para-00035', '另一项彻底改变企业大数据分析能力的创新是云服务的兴起。在云服务出现之前，企业不得不向软硬件厂商购买本地数据存储与分析方案，预付永久软件许可费和年度硬件维护费，还要支付服务费以及电力、制冷、安全、灾难防护和 IT 人员等建设与维护本地基础设施的成本。即使技术上能够存储和处理大数据，多数企业也发现规模化实施成本高得令人望而却步。基于本地基础设施进行扩展还需要漫长的设计与采购流程，实施周期长且需要大量前期资本。因此，许多本具价值的数据采集与分析机会被放弃。云计算的主要优势包括可扩展性、灵活性、成本节约、可靠性与灾难恢复。')
para('para-00038', '试图模拟人类解决问题方式的技术（如 Siri 和 Alexa）称为认知计算。人工智能（AI）是一种系统，它创造出智能方法来解决此前需要人工交互才能解决的问题。')
para('para-00039', '实现人工智能需要三个组成部分相互作用（图 8.28）：语法（结构）、语义（含义）和推理（推理/规划）。人类智能要求这三个组成部分依赖某种形式的数据管理，并关联到对其他大脑功能的深度学习，如受限玻尔兹曼机、堆叠自编码器和深度信念网络。受限玻尔兹曼机是能够利用一组输入学习概率分布的人工网络。堆叠自编码器是通过高效编码学习无标签数据的人工网络。深度信念网络是在传统智能网络无法解决某特定问题时，用于为该问题构思解决方案的智能网络。')
para('para-00041', '基于鼓励期望行为、消除非期望行为的机器学习方法称为强化学习。基于复用特定任务结果以启动新任务的机器学习方法称为迁移学习。深度学习网络是基于人工神经网络的一类机器学习方法（图 8.29）。人工神经网络模拟神经元网络，使计算机像人脑一样学习和决策（例如循环神经网络 RNN 就是一种使用时间序列数据的人工神经网络）。深度学习网络有多种类别，例如：')
Z['list-00004'] = '<ul id="list-00004">' + ''.join('<li>%s</li>' % x for x in [
 '基于云的深度学习框架，如 Microsoft Cognitive Toolkit，这是一个用于商业级分布式深度学习的开源工具包',
 'Google TensorFlow 系统应用，用于神经网络计算与深度学习，如手写数字识别和认知服务',
 '面向认知应用的预测软件库，如 Keras，这是一个为人工神经网络提供 Python 接口的开源软件库',
]) + '</ul>'
para('para-00042', '本节介绍面向深度机器学习应用的认知分析框架示例，如 Spark MLlib、Amazon Machine Learning Platform 与 MXNet、Google TensorFlow、Azure 机器学习平台以及 Microsoft Cognitive Toolkit。')
para('para-00046', 'Microsoft Cognitive Toolkit 软件提供多种格式供下载，使深度学习示例能够作为 Docker 容器集群（即通过特殊配置连接的多个节点）在 Azure 上运行。')
Z['blk-00075'] = '<ul data-list-type="bulleted" data-bullet-style="none"><li id="foot-00001" data-type="footnote-ref"><a role="doc-backlink" href="#footnote-ref1">3</a><span data-type="footnote-ref-content">IBM. Parallel processing technologies. 最后更新于 2023 年 3 月 21 日。参见 <a href="https://www.ibm.com/docs/en/iis/11.5?topic=topologies-parallel-processing" aria-label="前往 https://www.ibm.com/docs/en/iis/11.5?topic=topologies-parallel-processing" data-bare-link="true">https://www.ibm.com/docs/en/iis/11.5?topic=topologies-parallel-processing</a>。</span></li></ul>'
run2(slug, '8.6 浅层与深度学习应用的数据管理', Z)
