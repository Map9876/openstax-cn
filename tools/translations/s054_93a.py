# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, 'tools/translations')
from s054_core import run2, h3map, figmap2, listmap, pmap, block_map

slug = '9-3-special-topics'
Z = {}
Z.update(h3map(slug, {
 'Learning Objectives': '学习目标',
 'Testing': '测试',
 'Levels of Testing': '测试层次',
 'How Does Microsoft Test Windows Before Release?': '微软在发布前如何测试 Windows？',
 'Methodologies of Testing': '测试方法学',
 'Unit Testing': '单元测试',
 'Staying in Their Lane': '保持在车道内',
 'Test-Driven Development': '测试驱动开发',
 'System Testing': '系统测试',
 'Acceptance Testing': '验收测试',
 'Usability Testing': '易用性测试',
 'Usability and Acceptance Testing by Car Manufacturers': '汽车制造商的易用性测试与验收测试',
 'Software Engineering Tools': '软件工程工具',
 'Compiler': '编译器',
 'Debugger': '调试器',
 'Profiler': '性能分析器',
 'Integrated Development Environment (IDE)': '集成开发环境（IDE）',
 'Version Control System': '版本控制系统',
 'Bug Tracking System': '缺陷跟踪系统',
 'Bugs Not Caught': '未捕获的缺陷',
 'Software Reuse': '软件复用',
 'Libraries on Your Computer': '计算机上的库',
 'Patterns': '模式',
 'Refactoring': '重构',
 'Software Licensing': '软件许可',
 'Free and Open-Source Software (FOSS)': '自由与开源软件（FOSS）',
 'Software Engineering Ethics and Legal Aspects': '软件工程伦理与法律方面',
 'Applying the Concepts of Ethics': '应用伦理概念',
 'Road Ahead for Software Engineering': '软件工程的未来之路',
 'Evolution of Programming': '编程的演进',
 'Future of Software Development': '软件开发的未来',
 'Footnotes': '脚注',
}))
Z['title-' + slug] = '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">9.3 专题</span></h2>'
Z['page_569fb58b-c0ef-49c1-86da-ab005343de91_titlecreatedbycookbook'] = '<h2 data-type="document-title" id="page_569fb58b-c0ef-49c1-86da-ab005343de91_titlecreatedbycookbook" data-rex-keep="true"><span class="os-number">9.3</span>\n<span class="os-divider"> </span>\n<span data-type="" itemprop="" class="os-text">专题</span></h2>'
Z.update(figmap2(slug, {
 'fig-00001': '在软件开发项目的生命周期中，发现问题并修复的成本会不断上升；例如，缺陷发现得越晚，修复成本越高（来源：Copyright Rice University, OpenStax，CC BY-NC-SA 4.0 许可）',
 'fig-00002': '该活动图说明路径覆盖如何工作，共有四种可能路径：(i) <em data-effect="italics">x</em> 与 <em data-effect="italics">y</em> 均为正；(ii) <em data-effect="italics">x</em> 为正、<em data-effect="italics">y</em> 为负或零；(iii) <em data-effect="italics">x</em> 为负或零、<em data-effect="italics">y</em> 为正；(iv) <em data-effect="italics">x</em> 与 <em data-effect="italics">y</em> 均为负或零（来源：Copyright Rice University, OpenStax，CC BY-NC-SA 4.0 许可）',
 'fig-00003': '图中展示 NetBeans 集成开发环境（IDE）中的一个 JUnit 测试窗口，点击绿色箭头即可运行全部测试（来源：Copyright Rice University, OpenStax，CC BY-NC-SA 4.0 许可；图片来源：Sun Microsystems 的 NetBeans）',
 'fig-00004': '在测试驱动开发中，开发人员在编写代码之前先编写测试，因此首次运行测试时应当失败（来源：Copyright Rice University, OpenStax，CC BY-NC-SA 4.0 许可）',
 'fig-00005': '在这个 NetBeans 调试器工具中，程序停在第 6 行，使开发人员得以选择下一步操作；下方窗口显示程序当前使用的变量值（由 Sun Microsystems 的 NetBeans 渲染；来源：Copyright Rice University, OpenStax，CC BY-NC-SA 4.0 许可）',
 'fig-00006': '语法高亮是 IDE 帮助开发人员阅读代码的一项功能；此处 NetBeans IDE 正在高亮显示 Java 源代码（由 Sun Microsystems 的 NetBeans 渲染；来源：Copyright Rice University, OpenStax，CC BY-NC-SA 4.0 许可）',
 'fig-00007': 'GitHub 是促进开发人员之间代码共享的版本控制系统（来源：GitHub，CC0 1.0）',
 'fig-00008': 'Jira 问题跟踪系统展示了缺陷跟踪系统的常见工作流：检测到缺陷时创建新记录，经过分配与修复并验证修复后，记录关闭（来源：Copyright Rice University, OpenStax，CC BY-NC-SA 4.0 许可）',
 'fig-00009': 'GitHub 上的 jQuery 缺陷跟踪器记录待处理问题数（“86 Open”）及已解决问题（“602 Closed”）（来源：GitHub，CC0 1.0）',
 'fig-00010': '在 NetBeans IDE 中，重命名方法位于“重构（Refactor）”菜单项下（由 Sun Microsystems 的 NetBeans 渲染；来源：Copyright Rice University, OpenStax，CC BY-NC-SA 4.0 许可）',
}))
