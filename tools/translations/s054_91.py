# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, 'tools/translations')
from s054_core import run2, h3map, figmap2, listmap, pmap, block_map

slug = '9-1-software-engineering-fundamentals'
Z = {}
Z.update(h3map(slug, {
 'Learning Objectives': '学习目标',
 'The Intent of Software Engineering': '软件工程的宗旨',
 'Software and Our Daily Lives': '软件与我们的日常生活',
 'Software Engineering Teams': '软件工程团队',
 'Cost Management': '成本管理',
 'Software Engineering and Computer Science': '软件工程与计算机科学',
 'The Nature and Impact of Software': '软件的性质与影响',
 'Categories of Software': '软件的类别',
 'The Ever-Changing World of Software Platforms': '不断变化的软件平台世界',
 'Software Requirements': '软件需求',
 'Professional Responsibility in Software Engineering': '软件工程中的职业责任',
 'Software Engineer Skills': '软件工程师的技能',
 'Programming Languages: A Software Engineer’s Toolkit': '编程语言：软件工程师的工具箱',
 'Footnotes': '脚注',
}))
Z['title-' + slug] = '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">9.1 软件工程基础</span></h2>'
Z['page_07b820b4-ad38-463e-b374-4ad4a2307e19_titlecreatedbycookbook'] = '<h2 data-type="document-title" id="page_07b820b4-ad38-463e-b374-4ad4a2307e19_titlecreatedbycookbook" data-rex-keep="true"><span class="os-number">9.1</span>\n<span class="os-divider"> </span>\n<span data-type="" itemprop="" class="os-text">软件工程基础</span></h2>'
Z.update(figmap2(slug, {
 'fig-00001': '各类软件需求可依据软件所做的事以及软件的质量，按层次组织为功能需求与非功能需求（来源：Copyright Rice University, OpenStax，CC BY-NC-SA 4.0 许可）',
 'fig-00002': '这些是软件工程师所需具备的一些软技能（来源：Copyright Rice University, OpenStax，CC BY-NC-SA 4.0 许可）',
}))
Z.update(listmap(slug, {
 'list-00001': [
  '描述软件工程的宗旨及其与计算机科学的关系',
  '识别软件的各种类别',
  '确定软件工程师所需的技能',
 ],
 'list-00002': [
  '待解决问题的难度',
  '问题可模块化的程度',
  '待构建系统所需的质量、可靠性及其他非功能需求',
  '交付日期',
  '预算限制',
  '团队存续期（即团队成员共同工作的总时长）',
 ],
 'list-00003': [
  '<span data-type="term" class="no-emphasis" id="term-00004" group-by="p">项目经理</span>，负责确保项目按时、按预算完成',
  '<span data-type="term" class="no-emphasis" id="term-00005" group-by="e">企业或解决方案组合架构师</span>，就高层建模或解决方案设计的构件及其互连作出高层设计决策，以最佳方式满足功能需求以及性能、可用性等非功能需求',
  '<span data-type="term" class="no-emphasis" id="term-00006" group-by="u">用户体验（UX）设计师</span>，规划用户与软件系统的交互方式；其任务包括设计用户界面（UI）、制作线框图和原型，以及开展用户测试以确保软件易用并满足用户需求',
  '<span data-type="term" class="no-emphasis" id="term-00007" group-by="s">软件开发人员</span>，分析需求、细化设计、编写并测试代码，并与运维团队协作将软件部署到测试和生产环境',
  '<span data-type="term" class="no-emphasis" id="term-00008" group-by="q">质量保证测试人员</span>，检查<span data-type="term" class="no-emphasis" id="term-00009" group-by="b">缺陷</span>并验证系统满足需求',
 ],
 'list-00004': [
  '<span data-type="term" class="no-emphasis" id="term-00010" group-by="p">产品负责人</span>，通常是项目发起方，提供需求以及对方案预期目标的总体指导',
  '<span data-type="term" class="no-emphasis" id="term-00011" group-by="s">领域专家（SME）</span>，是业务、技术、产品或其他所需领域的专门人员',
  '<span data-type="term" class="no-emphasis" id="term-00012" group-by="d">数据库管理员</span>，专注于与软件解决方案相关的数据存储、组织和访问等方面',
  '<span data-type="term" class="no-emphasis" id="term-00013" group-by="o">运维专家</span>，是侧重计算机硬件与软件运行的 IT 和/或 DevOps 专业人员',
 ],
 'list-00005': [
  '为团队成员留足时间以完整完成任务的截止期限，确保成果符合需求',
  '制定业务与技术决策的标准，避免因业务或技术产生分歧',
  '便于团队成员协调活动的流程与规程',
  '清晰界定每位成员的角色与权限，使每个人都知道各项任务由谁负责、问题应向谁提出',
 ],
 'list-00006': [
  '软件系统是人类创造的最复杂的系统类型。',
  '计算机与软件技术变化迅速。个人或小团队中行之有效的编程技术与相关流程，在大型团队开发大型复杂系统时会失效。',
  '合格的软件工程师数量不足，因此软件系统常由背景或经验不足的人员设计与开发。',
 ],
 'list-00007': [
  '软件工程侧重应用技术来创造解决方案，而计算机科学更侧重理解技术本身。',
  '软件工程侧重软件；计算机科学可涵盖软件、硬件以及二者之间的相互作用。',
  '软件工程师侧重开发满足组织或项目需求的解决方案；计算机科学家侧重以最优或最高效方式构建方案所需的基础计算过程。',
 ],
 'list-00008': ['理解问题。', '制订计划。', '执行计划。', '回顾并检查解决方案。'],
 'list-00009': [
  '早期（20 世纪 80 年代）：大型机与小型机体积庞大，甚至占满整间机房，软件常通过命令行运行。',
  '桌面兴起（20 世纪 90 年代）：欢迎来到 Windows 与 Mac 时代！图形界面让计算机更易用，客户机/服务器系统使应用可跨多台机器运行。',
  'Web 主导（21 世纪初）：互联网爆发，Java 与 C# 成为构建 Web 应用的热门语言。',
  '移动热潮（21 世纪 10 年代）：iPhone 等智能手机改变了格局，软件开发转向充分利用持续联网能力的移动应用。',
 ],
 'list-00010': [
  '<span data-type="term" id="term-00033" group-by="m">可维护性</span>，衡量修复缺陷、改进性能及维持系统运行所需的工作量',
  '<span data-type="term" id="term-00034" group-by="e">可扩展性</span>，衡量为软件添加新功能所需的工作量与成本',
  '<span data-type="term" id="term-00035" group-by="f">灵活性</span>，衡量为适应变化的需求而更新系统的难易程度',
  '<span data-type="term" id="term-00036" group-by="p">可移植性</span>，衡量迁移软件解决方案所需的工作量与成本',
  '<span data-type="term" id="term-00037" group-by="u">可用性</span>，衡量用户界面对用户而言是否直观易用',
 ],
 'list-00011': [
  '<span data-type="term" id="term-00038" group-by="p">性能</span>，衡量系统响应所收到请求的速度',
  '<span data-type="term" id="term-00039" group-by="t">吞吐量</span>，衡量系统在给定时间内可处理的输入量',
  '<span data-type="term" id="term-00040" group-by="a">可用性</span>，衡量系统可供用户就绪并运行的频繁程度',
  '<span data-type="term" id="term-00041" group-by="s">可伸缩性</span>，衡量提高系统吞吐量所需的工作量与成本',
  '<span data-type="term" id="term-00042" group-by="s">安全性</span>，衡量数据免受未授权泄露、系统免受未授权访问的置信程度',
 ],
 'list-00012': [
  '问题解决与算法：软件工程师就像解开谜题的侦探。他们使用算法（即逐步执行的指令）高效解决问题。理解不同算法使他们能为特定任务选择最佳方法。有许多算法可视为必备，要全部掌握并不容易。理解算法的重要性并愿意学习新事物，是软件工程师必备的技能。',
  '数据结构：想象一个摆放整齐的工具箱，每件工具都有固定位置。数据结构对数据而言就像这样的工具箱！了解不同数据结构（如数组、列表、树、栈和队列）并能评估其优缺点，有助于软件工程师为程序高效组织信息。掌握基础数据结构至关重要，因为没有高效的数据结构，就无法写出高效的代码。',
  '编程语言：编程语言众多，各有优劣。软件工程师应至少熟悉几种核心语言，如 Java、Python 或 C++。最重要的是，他们应具备适应性，愿意按需学习新语言。',
  '软件工程过程：软件通常由团队遵循一定过程开发。该过程描述如何有效组织开发团队以及如何开展软件创建工作。团队驱动的软件开发有多种方式，软件工程过程可以是连续的，也可以是离散的。离散过程（如敏捷开发<sup id="footnote-ref2" data-type="footnote-number"><a href="9-1-software-engineering-fundamentals#foot-00002" role="doc-noteref" epub:type="noteref" aria-label="前往 2" data-type="footnote-link">2</a></sup>所倡导的）鼓励在特定项目中灵活决定需要哪些活动以及活动执行的程度。使用连续过程时，通常会执行全部活动。软件工程师应熟悉各种软件工程过程的优缺点，以便为自身开发项目选用最合适的一种。本章后文将更详细介绍传统与敏捷软件开发生命周期（SDLC）过程，以及相关的各种模型与框架。',
  '测试：测试的目的是确保软件系统没有缺陷，并满足功能与非功能需求。要认识到测试是贯穿整个软件工程过程的持续活动。例如，软件工程师可在软件构建活动中对网站的结账功能进行<span data-type="term" class="no-emphasis" id="term-00043" group-by="u">单元测试</span>，以确保软件正确计算客户订单总额；在集成其他团队成员开发的组件时，他们也可能参与集成测试。',
  '工具：软件开发中可使用许多工具，这些工具不仅用于编写软件代码。例如，它们可以促进团队内部沟通、支持工程任务，并保存源代码版本的历史记录。每位软件工程师都应熟悉主要工具及其基本原理，以便有效使用。',
  '计算机技术：软件工程师至少需要对可能适用于其需创建或参与的软件解决方案的计算机技术有高层理解，包括操作系统、云服务、安全、网络、通信、数据库技术以及 UI/UX 等领域。有时还可能要求使用机器学习（ML）及其在人工智能（AI）、<span data-type="term" class="no-emphasis" id="term-00044" group-by="b">商业智能（BI）</span>中的应用，以及当今层出不穷的各类计算机技术应用。成功的软件工程师了解当前计算机技术，并懂得如何利用它们。',
  '软技能：软件工程师应具备承担其角色所需的软技能，如问题解决、沟通与时间管理，如<a href="9-1-software-engineering-fundamentals#fig-00002" class="autogenerated-content" aria-label="查看图 9.3">图 9.3</a>所示。软技能往往更偏向先天特质，但通常与前述技能同样关键。例如，软件工程师可能承担在十二个月内开发一套软件解决方案的任务，用于在新款汽车挡风玻璃的抬头显示上追踪并显示相关驾驶信息。为按时交付，软件工程师需要管理进度；作为团队项目的一员，还需懂得如何与其他成员有效沟通协作；此外，还需针对需求进行问题分析，运用恰当的<span data-type="term" class="no-emphasis" id="term-00045" group-by="a">算法</span>与<span data-type="term" class="no-emphasis" id="term-00046" group-by="p">模式</span>推导解决方案。问题解决还包括明白何时以及如何引入领域专家或非软件工程师资源。能否运用这些软技能，与运用正确的过程、方法、工具及数据结构/算法一样，对软件工程师的成功至关重要。',
 ],
 'list-00013': ['移动应用（如 Instagram）', '网站（如维基百科）', '电子游戏'],
}))
Z['blk-00029'] = '<ul data-list-type="bulleted" data-bullet-style="none"><li id="foot-00001" data-type="footnote-ref"><a role="doc-backlink" href="#footnote-ref1">1</a><span data-type="footnote-ref-content">虽然 IEEE 是电气与电子工程师协会（Institute of Electrical and Electronics Engineers）的缩写，但该组织已扩展至涵盖所有技术专业人员。这一全球性组织“致力于推动技术以造福人类”。其工作包括出版期刊以传播最新研究、制定示范课程体系帮助高校提供最新学位项目，以及定义标准以确保电子设备能够互操作。更多关于 IEEE 的信息见 <a href="https://www.ieee.org" aria-label="前往 www.ieee.org" data-bare-link="true">www.ieee.org</a>。</span></li><li id="foot-00002" data-type="footnote-ref"><a role="doc-backlink" href="#footnote-ref2">2</a><span data-type="footnote-ref-content">敏捷开发的最初目标载于 <em data-effect="italics">敏捷宣言（Agile Manifesto）</em>，见 <a href="https://AgileManifesto.org" aria-label="前往 https://AgileManifesto.org" data-bare-link="true">https://AgileManifesto.org</a>。</span></li></ul>'
P = {
 'para-00001': '学完本节后，你将能够：',
 'para-00002': '本节介绍软件工程，以及软件创建与演进过程中伴随的挑战。我们将呈现软件工程的各个基本方面，包括正确开展软件工程所需的技能，以及软件工程师在软件团队中应扮演的角色。',
 'para-00003': '<span data-type="term" class="no-emphasis" id="term-00001" group-by="I">IEEE</span><sup id="footnote-ref1" data-type="footnote-number"><a href="9-1-software-engineering-fundamentals#foot-00001" role="doc-noteref" epub:type="noteref" aria-label="前往 1" data-type="footnote-link">1</a></sup> 将软件工程定义为：将系统化、规范化、可量化的方法应用于软件的开发、运行与<span data-type="term" class="no-emphasis" id="term-00003" group-by="m">维护</span>；亦即把工程学应用于软件。理解软件工程在更广义的计算机科学背景中的位置很重要，理解软件工程师的角色及其在组织中的定位同样重要。',
 'para-00004': '所谓“系统化、规范化、可量化的方法”，并不意味着官僚化、文档堆积的方式。软件工程依赖各种方法论/过程、方法和工具，以便专业地开发和维护高质量软件，同时优化时间与成本等资源的利用。为项目选择恰当的过程和方法，并使用工具加速方案的持续开发，并非易事，尤其是在需求不断变化、众多开发人员共同攻克大型项目时。部分问题在于，软件工程作为一个过程通常无法完全自动化，因此很难让所有活动始终与按时、按预算交付方案这一最终目标保持一致。',
 'para-00005': '选择并裁剪软件工程过程与方法，以及以恰当方式使用合适工具来实现这一目标，实质上构成了软件工程师大部分工作内容；本章将对此详细展开。',
 'para-00007': '在大多数组织中，软件由一支软件工程师团队以及具有不同背景与技能的其他人员共同开发。为提高效率，项目团队的组织方式必须最大限度发挥每个人的技能与能力，并强调团队协作对处理项目各个方面的重要性。复杂项目尤其如此。有效的项目经理关注问题解决与最终产品质量，因此可能以多种方式组织软件团队。选择团队组织模式时考虑的关键因素如下：',
 'para-00008': '在创建软件解决方案的过程中，软件工程师团队成员可能承担 various 角色，例如：',
 'para-00009': '一名团队成员兼任多个角色很常见（例如解决方案架构师也可能兼任软件开发人员），某些角色也可能由多名成员共同承担（例如一个项目通常有多名软件开发人员）。此外，软件工程师还可能直接与以下人员协作：',
 'para-00010': '由于项目可能涉及大量人员承担多种不同角色，团队成员之间的沟通与交互对项目成功至关重要。为使团队顺畅运转，理想情况下项目结构应包含以下内容：',
 'para-00011': '软件工程师职责的重要一环，是处理项目管理三角形：及时性、质量与成本。目标是以最快速度、最高质量和最低成本交付项目。这需要良好的沟通、计划与专注，并设定切合实际的期望。此外，由于软件解决方案长期维护的成本可能相当可观，必须采用多种成本管理策略来有效控制成本。这些策略包括估算技术、资源分配和成本跟踪工具。估算技术有助于准确估计项目范围、工作量和成本，从而支持预算编制与资源分配；资源分配是将具备必要技能的合适人员分配到各项任务，有助于优化效率与成本；成本跟踪工具帮助追踪项目成本并发现潜在节约空间。',
 'para-00012': '计算技术的持续演进（如 Web、移动与云计算）深刻影响了现代软件工程的开展方式。尽管如此，在按时、按预算设计开发高质量软件时仍常常陷入困境，主要原因如下：',
 'para-00013': '软件工程在计算机科学中处于什么位置？软件工程与计算机科学都涉及软件的创建，虽然这两个学科看似有所重叠，但软件工程更侧重软件应用，更具体地说，侧重软件解决方案的设计与开发。这使软件工程成为计算机科学的一个分支或子领域。',
 'para-00014': '计算机科学侧重研究算法及其在计算机、计算机系统与相关计算过程中的实现，高度重视算法与数据结构创建中的理论与数学原理。计算机科学虽包含软件工程，但也涵盖众多其他学科。相比之下，软件工程专门关注将工程原理应用于理解、设计、构建和部署生产软件：它从获取与分析需求开始，最终交付满足这些需求的实用软件解决方案。计算机科学不止于创建软件解决方案，还包括<span data-type="term" class="no-emphasis" id="term-00014" group-by="s">软件设计</span>与开发。虽然软件工程师需要扎实掌握计算机科学基础（如算法与数据结构基础），但对其理论水平的要求不像计算机科学家那样高。例如，计算机科学家需要能够确定所选算法的渐近时间复杂度，而软件工程师通常不需要。',
 'para-00015': '软件工程与计算机科学的一般关注点有所区别，并在以下方面形成互补：',
 'para-00016': '软件工程实践的精髓建立在众多研究者的成果之上，例如数学家乔治·<span data-type="term" class="no-emphasis" id="term-00015" group-by="P">波利亚（George Pólya）</span>。波利亚提出的通用问题解决启发法包括以下步骤：',
 'para-00017': '软件已成为我们生活中不可或缺的一部分。它彻底改变了我们交流、工作、学习和娱乐的方式。从口袋里的智能手机，到支撑医院与交通网络的复杂系统，软件无处不在。',
 'para-00018': '由于软件工程的核心是构建软件，理解什么是软件十分重要。一段<span data-type="term" id="term-00016" group-by="s">软件</span>由可执行的指令组成，通常还包括描述软件操作与使用的文档。这些指令告诉计算机该做什么，就像告诉厨师如何做菜的食谱一样发挥作用。软件旨在完成特定目标或用途：文字处理软件的目标是帮助用户创建文档，游戏的目标是提供娱乐；汽车中内置的软件则有多种用途，包括帮助驾驶员驾驶车辆、帮助车主保养车辆，以及帮助驾驶员和/或乘客避免迷路。',
 'para-00019': '软件通常基于一组需求创建；虽然软件不会磨损，但这些需求常随时间变化，因此软件必须频繁更新以响应变化。此外，软件可能包含缺陷（即<span data-type="term" class="no-emphasis" id="term-00017" group-by="b">错误/bug</span>），通常应在报告后合理时间内予以修复。',
 'para-00020': '多年来，软件工程研究者与实践者逐渐形成了一个通用的软件工程过程模型（即过程框架），可用作模板来刻画所有用于支持<span data-type="term" id="term-00018" group-by="s">软件开发生命周期（SDLC）</span>的软件工程过程模型所执行的通用活动。SDLC 是为基于一组需求开发软件解决方案所需框架活动构成的结构化集合。过程框架通常包含四项框架（或通用）活动：启动、细化、构建和<span data-type="term" class="no-emphasis" id="term-00019" group-by="d">部署</span>。这些活动也称阶段。',
 'para-00021': '本章后文将更详细介绍每一阶段。在此需要指出，部署阶段涵盖集成与用户<span data-type="term" class="no-emphasis" id="term-00020" group-by="a">验收测试</span>、安装以及维护/支持活动。这意味着维护是软件工程过程不可分割的一部分。事实上，当今软件维护/持续部署的成本往往超过软件构建的成本，尤其是当软件长期使用的时候。',
 'para-00022': '软件主要有三大类别。使你能够控制硬件并为其他软件提供运行环境的软件称为<span data-type="term" id="term-00021" group-by="s">系统软件</span>，例如在笔记本或手机上运行、通常控制并提供计算机基本功能访问权限的<span data-type="term" id="term-00022" group-by="o">操作系统</span>（如 Microsoft Windows、Android 和 MacOS）。系统软件还包括驱动程序，即硬件设备用来与操作系统交互的代码。',
 'para-00023': '使你能够完成常见任务（如创建文本文档、绘图或播放音乐）的软件称为<span data-type="term" id="term-00023" group-by="a">应用软件</span>，例如 <span data-type="term" class="no-emphasis" id="term-00024" group-by="M">Microsoft Word</span> 与 Paint、<span data-type="term" class="no-emphasis" id="term-00025" group-by="M">MacOS Pages</span> 以及 <span data-type="term" class="no-emphasis" id="term-00026" group-by="i">iOS 文件</span>。应用软件可包含专门类别，如科学（或工程）软件，即帮助解决数学、科学与工程问题（如求方程根）的软件；也可包含软件服务，即根据请求提供特定响应或动作的程序，如返回股价、获取天气状况或查询当前招聘岗位。',
 'para-00024': '与硬件集成在一起、可兼具应用软件和系统软件特征的软件称为<span data-type="term" id="term-00027" group-by="e">嵌入式软件</span>，例如智能手表、汽车控制系统或微波炉中的软件。用户与嵌入式软件的交互通常很有限，且往往意识不到自己正在与软件交互。随着物联网（IoT）日益普及，嵌入式软件开发不断增长。',
 'para-00025': '软件工程师常常需要处理<span data-type="term" id="term-00028" group-by="l">遗留软件</span>：即过去编写、依赖过时技术但至今仍在使用的软件。这类软件给维护者带来特殊挑战，尤其是在需要使其适应新计算环境或新技术，以及扩展其功能以与新软件系统互操作时。遗留软件需要维护的根源在于硬件的快速变化。例如，一部普通智能手机的处理器和内存都比二十年前的计算机更强大。硬件变化的同时软件技术也在变化，用户迅速采纳新技术后便不愿再使用原样保留的遗留软件。例如，二十年前开发的软件系统的图形用户界面如今显得过时，会带来不愉快的用户体验。',
 'para-00026': '处理器技术也发生了巨大变化。二十年前，大多数处理器为单核，如今一个处理器拥有多个核心和协处理器已很常见。这要求改变软件的编程方式，因为能利用多核的软件相比仅使用单核的软件具有竞争优势。为支持这些新能力，主流编程语言已演进到支持多线程，这使得遗留代码库的维护更具挑战。',
 'para-00027': '想象一下 20 世纪 80 年代软件工程师开发程序的情景：需要在终端上键入程序，再打印穿孔卡片送入大型机！软件开发世界不断演进，软件运行的平台也迅速变化。软件工程师需要紧跟当前平台，并留意即将出现的新趋势。',
 'para-00028': '<strong>穿越时光之旅</strong>',
 'para-00029': '你能想象使用一台没有鼠标或图形界面的计算机吗？让我们回顾软件平台随时间的演变：',
 'para-00030': '<strong>未来未知却令人兴奋</strong>',
 'para-00032': '软件基于需求开发，需求分为功能需求与非功能需求，如<a href="9-1-software-engineering-fundamentals#fig-00001" class="autogenerated-content" aria-label="查看图 9.2">图 9.2</a>所示。功能需求以具体功能说明软件需要做什么，例如使用户能够访问某款软件（如 Facebook 账户）的登录或注册功能。非功能需求是软件可度量的质量属性，如可用性、性能及其他质量方面。',
 'para-00033': '如前所述，<span data-type="term" id="term-00029" group-by="f">功能需求</span>涉及系统向用户提供的服务，反映用户对软件内在特性（即必须执行的功能）的期望。功能需求可包括使用软件解决方案时通常可见或执行的现象，例如输入或由软件生成的信息、使用软件的身份验证规则，或选择某项操作时是否应发出声音提示（如蜂鸣声）。<span data-type="term" id="term-00030" group-by="n">非功能需求</span>描述期望的质量或特性（即约束），涵盖软件的灵活性、可维护性、性能、可移植性、可靠性、可伸缩性、安全性等方面。例如，非功能需求可规定软件响应必须在特定时间范围内完成，或软件系统必须能在任意给定时刻处理一定数量的事务。非功能需求可能表达的另一种约束是需要采用特定编程语言或遵循特定标准。',
 'para-00034': '非功能特性有时按静态质量或动态质量分类。<span data-type="term" id="term-00031" group-by="s">静态质量</span>是不可改变的非功能特性，例如可能与源代码及相关文档，或与法律或项目环境特定要求相关。<span data-type="term" id="term-00032" group-by="d">动态质量</span>是与软件运行时的定性行为相关的非功能特性，这意味着它也取决于系统所运行的硬件。两类质量都是可度量的特征，而非简单存在或缺失的功能。静态质量的例子包括：',
 'para-00035': '动态质量的例子包括：',
 'para-00036': '上述特性的相对重要性取决于解决方案需求及其使用环境。例如，在网上银行应用中，可用性与易用性通常是向客户宣传的关键特性；安全性也很重要，因为解决方案需要符合监管要求。在经纪交易系统中，性能是关键需求，因为软件系统需要实时显示价格并处理用户订单。',
 'para-00037': '鉴于软件工程师在全球各类项目中的职业责任，你认为在软件工程情境下，下列事项哪些是对、哪些是错：为军方开发系统（如研制自主军用无人机）；向现有系统加入后门（如为执法部门提供解锁锁定手机的方法）；建模患者的用药需求（如依据历史数据为每位住院患者开具止痛药）。',
 'para-00039': '如前所述，软件工程师参与软件的创建，与他人协作并属于团队的一员。他们必须能够理解并落实大量需求。要完成所需工作，成功的软件工程师必须具备较强的分析与问题解决能力，能与同事良好沟通，具备团队合作精神，对自己的承诺负责，注重细节，并能根据具体情况务实地调整软件工程实践。此外，软件工程师在采纳新技术时必须保持灵活。因此，在技术技能方面，软件工程师必须在以下领域具备扎实基础：',
 'para-00040': '想象一个装有专用工具的工具箱——木工用锤子，绘画用画笔。软件工程师也使用各种工具，其中一些工具就是编程语言！正如合适的工具让工作更轻松，正确的编程语言帮助工程师构建不同的软件应用。',
 'para-00041': '<strong>你能猜出是哪种语言吗？</strong>',
 'para-00042': '请指出通常用于构建下列应用类型的编程语言：',
 'para-00043': '可能的答案包括 JavaScript、Python、C++、Java。',
 'para-00044': '<strong>为什么有这么多语言？</strong>',
 'para-00045': '每种编程语言都有其优势。有些语言擅长构建应用的核心功能（如 C++ 或 Java），另一些则更适合添加交互性（如 JavaScript）。理解不同语言使软件工程师能够为工作选择合适的工具。',
 'para-00046': '<strong>软件工程师应掌握多少种语言？</strong>',
 'para-00047': '这个问题没有对错之分。仅掌握一种编程语言也可能受聘为软件工程师，但并不常见。通常，成功的软件工程师会理解编程语言的不同类别，以及各类语言的共同结构和设计特征。',
 'para-00048': '通常建议软件工程师掌握一门可用于系统级编程的主语言，如 <span data-type="term" class="no-emphasis" id="term-00047" group-by="C">C</span>、<span data-type="term" class="no-emphasis" id="term-00048" group-by="C">C#</span> 或 <span data-type="term" class="no-emphasis" id="term-00049" group-by="C">C++</span>。此外，当今世界的软件工程师还应理解面向对象编程，这可通过 Python、C++ 和 Java 等语言实现。由于 Web 开发常常是解决方案的一部分，掌握脚本语言（如 JavaScript、Python、PHP、Perl 或 Ruby）也很有益。最后，理解 HTML 和 XML 等标记语言同样重要。',
}
P['para-00008'] = P['para-00008'].replace('承担 various 角色', '承担各种角色')
Z.update(pmap(slug, P))
run2(slug, '9.1 软件工程基础', Z)
