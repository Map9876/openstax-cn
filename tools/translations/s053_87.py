# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, 'tools/translations')
from s053_core import run2, h3map

slug = '8-7-informatics-and-data-management'
H3 = {
 'Learning Objectives': '学习目标',
 'Definition and Applications': '定义与应用',
 'Informatics as a Data Management Solution': '作为数据管理解决方案的信息学',
 'Informatics Information Systems': '信息学信息系统',
 'Informatics Approach': '信息学方法',
 'Information System Creation Life Cycle': '信息系统创建生命周期',
}
Z = h3map(slug, H3)
Z['page_312556d0-bc8c-4cda-8645-697691f5bb46_titlecreatedbycookbook'] = '<h2 data-type="document-title" id="page_312556d0-bc8c-4cda-8645-697691f5bb46_titlecreatedbycookbook" data-rex-keep="true"><span class="os-number">8.7</span>\n<span class="os-divider"> </span>\n<span data-type="" itemprop="" class="os-text">信息学与数据管理</span></h2>'
def para(bid, txt): Z[bid] = '<p id="%s">%s</p>' % (bid, txt)
para('para-00001', '学完本节后，你将能够：')
Z['list-00001'] = '<ul id="list-00001">' + ''.join('<li>%s</li>' % x for x in [
 '定义信息学并讨论其在各行业中的应用',
 '解释信息系统的作用与生命周期',
]) + '</ul>'
para('para-00002', '如前所述，数据分析过程会生成报告，帮助各管理层的决策者。信息学是人与技术协同开展的活动，用于应用数据管理工具。')
para('para-00003', '信息学一词广义上指为个人、组织和社会福祉而进行的信息技术研究、设计与开发。信息学从以用户为中心的视角关注计算机系统，研究存储、处理和传递信息的自然系统与人造系统的结构、行为及相互作用。')
para('para-00004', '信息学的应用领域广泛，包括体育信息学、行为信息学、商业信息学、隐私信息学、社区信息学、地理信息学、健康信息学、影像信息学、博物馆信息学、研究信息学、社会信息学和城市信息学。')
para('para-00008', '信息系统支撑信息学，并为使用数据库系统提供组织语境，帮助收集、组织、存储、分析、保存、检索和治理与组织相关的数据和记录。这些系统还帮助信息学专业人员在特定学科或行业（如医疗或体育）的语境下，以用户为中心将数据和信息转化为可付诸行动的知识。帮助发掘能够改善用户体验的关键信息，最终可能促成公司目标的实现，这正是信息学对业务价值的一个例证。')
para('para-00009', '假设你供职于一家医疗服务机构，任务是开发并上线一个新的患者门户，帮助患者更好地与医疗服务提供者沟通，同时让患者便捷地访问自己的医疗数据。')
run2(slug, '8.7 信息学与数据管理', Z)
