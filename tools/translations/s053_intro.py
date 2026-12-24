# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, 'tools/translations')
from s053_core import run2, figmap2, h3map

slug = '8-introduction'
Z = {}
Z.update(h3map(slug, {'Chapter Outline': '章节大纲', 'Introduction': '导言'}))
Z.update(figmap2(slug, {
 'fig-00001': '大数据分类体系包括数据提供者、数据消费者、数据所有者和数据浏览者，并展示它们之间的数据流（来源：美国国防高级研究计划局（DARPA）“DARPA Big Data”，Wikimedia Commons，公有领域，经修改）',
}))
Z['blk-00003'] = '<ul class="os-chapter-objectives">' + ''.join(
 '<li class="os-chapter-objective"><a class="os-chapter-objective" href="%s" aria-label="前往第 %s 节" data-page-slug="%s" data-page-uuid="%s" data-page-fragment=""><span class="os-number">%s</span><span class="os-divider"> </span><span data-type="" itemprop="" class="os-text">%s</span></a></li>' % (href, num, href, uuid, num, name)
 for href, uuid, num, name in [
  ('8-1-data-management-focus','a17fe897-45af-4106-be54-9535af6d3820','8.1','数据管理关注点'),
  ('8-2-data-management-systems','90f6c9d7-d223-4d91-97be-229daecea06d','8.2','数据管理系统'),
  ('8-3-relational-database-management-systems','daaac4dc-e30b-4bc8-b251-82e84d1c3084','8.3','关系数据库管理系统'),
  ('8-4-nonrelational-database-management-systems','72cbc6b8-56a1-4a29-b540-f508c10c4dec','8.4','非关系数据库管理系统'),
  ('8-5-data-warehousing-data-lakes-and-business-intelligence','e786f206-2760-47d6-85c8-185fa1efab2e','8.5','数据仓库、数据湖与商业智能'),
  ('8-6-data-management-for-shallow-and-deep-learning-applications','3f1b759b-5dec-4721-9c75-37f3e2c58b24','8.6','浅层与深度学习应用的数据管理'),
  ('8-7-informatics-and-data-management','312556d0-bc8c-4cda-8645-697691f5bb46','8.7','信息学与数据管理'),
 ]) + '</ul>'
P = {
 'para-00001': '当今管理数据需要端到端的视角，以及整合使用各类数据的能力。例如，亚马逊既要开展日常业务、向客户销售商品、处理退货、向零售商和批发商支付佣金、开发新产品并定价，这些都是日常运营的一部分。大多数零售公司都力求实现运营卓越，因为这是客户满意度的关键驱动力。为此，零售商通常使用传统关系数据库和结构化数据来支撑运营。与此同时，零售商还需保持竞争力，制定吸引并留住客户的定价策略。要做到这一点，就必须在向客户投放广告前分析市场价格。在这一部分，企业通常依赖数据集和大数据分析来预测竞争价格，以优化销售。总体而言，向客户交付产品和服务的企业与组织需要利用元数据带来的洞见实现转型，在维持运营的同时保持竞争力。仅靠运营卓越已无法确保持续成功。',
 'para-00002': '本章将涵盖数据管理活动的完整范围，包括各类数据的存储与检索。换言之，本章讨论当今如何从端到端的角度管理大数据。',
 'para-00003': '以 TechWorks 为例，这是一家 100% 致力于将创新技术作为可复制商业模式与业务增长推动力的初创公司。TechWorks 设有人力资源、财务、销售、市场营销、运营管理和信息技术等多个部门。每个部门都有自己的信息系统和数据库，彼此不共享任何资源。TechWorks 在市场上已有不少成功案例，但在整合报表以辅助决策方面存在巨大问题。TechWorks 面临诸多影响其市场竞争力和生存能力的挑战，包括传统数据库运行不正常；数据收集、管理与分析实践未能促进更好的商业决策；服务器陈旧，有时无法充分处理公司数据。TechWorks 的首席执行官（CEO）决定开发一个新的数据库管理系统，目标如下：',
}
Z['para-00001'] = '<p id="para-00001">%s</p>' % P['para-00001']
Z['para-00002'] = '<p id="para-00002">%s</p>' % P['para-00002']
Z['para-00003'] = '<p id="para-00003">%s</p>' % P['para-00003']
Z['list-00001'] = '<ul id="list-00001">' + ''.join('<li>%s</li>' % x for x in [
 '将所有部门的实践整合到一个系统中。',
 '使用云来存储、管理、分析和维护数据。',
 '聘请数据科学家、计算机科学家和信息架构师，与数据库设计人员和数据库管理员组成团队协作。',
 '对数据应用抽取、转换和加载（ETL）流程。',
 '使用商业智能和机器学习工具基于数据做出决策。',
]) + '</ul>'
run2(slug, '导言', Z)
