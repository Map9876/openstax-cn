# -*- coding: utf-8 -*-
import sys, re
sys.path.insert(0, 'tools/translations')
from s051_core import run, set_nodes, block_map, title_block, figmap
from s050_core import set_nodes

slug = '7-introduction'
B = block_map(slug)
Z = {
 'title-' + slug: title_block(slug, '导言'),
 'blk-00001': '<h2 class="os-title">章节大纲</h2>',
 'blk-00003': re.sub(r'(<span[^>]*class="os-text"[^>]*>)([^<]*)(</span>)',
   lambda m: m.group(1) + {
     'Programming Language Foundations': '编程语言基础',
     'Programming Language Constructs': '编程语言构造',
     'Alternative Programming Models': '替代编程模型',
     'Programming Language Implementation': '编程语言实现',
   }.get(m.group(2), m.group(2)) + m.group(3), B['blk-00003']['en']),
 'page_d5564cca-6036-4a0c-bccd-e811d4282fd5_titlecreatedbycookbook':
   '<h2 data-type="document-title" id="page_d5564cca-6036-4a0c-bccd-e811d4282fd5_titlecreatedbycookbook" data-rex-keep="true"><span data-type="" itemprop="" class="os-text">导言</span></h2>',
 'para-00001': '编程是编写程序的科学，它使实现利用数学和/或科学知识的算法成为可能。编程也是一门需要创造力、运用想象力的艺术。高级语言（HLL）使程序员能够借助便于人机交互的记号系统，用语言形式实现算法。',
 'para-00002': 'TechWorks 是一家专注于新技术的公司举例；为了利用技术并实现其既定使命，它需要定期决定使用哪种高级语言、具体用途是什么，以及其他许多高级语言适用性因素，例如：',
 'list-00001': '<ul id="list-00001">\n    <li>应用类型</li>\n    <li>目标平台</li>\n    <li>可维护性</li>\n    <li>可扩展性</li>\n    <li>性能</li>\n    <li>安全性</li></ul>',
}
F = figmap(slug, cap_zh={
 'fig-00001': '高级语言使程序员能在高于计算机体系结构的层次上更轻松地解决问题、设计软件。（来源：改编自“BVECJordan”/维基共享资源的“Computer science and engineering”，CC0）',
}, alt_zh={'fig-00001': '背景为超级计算机、前景可见代码的图像。'})
Z.update(F)
run(slug, '导言', Z)
