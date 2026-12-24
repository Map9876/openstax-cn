# -*- coding: utf-8 -*-
import sys, re
sys.path.insert(0, 'tools/translations')
from s057_core import run2, figmap3, listmap_full

slug = '14-introduction'
Z = {}
Z['title-' + slug] = '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">导言</span></h2>'
Z['blk-00001'] = '<h2 class="os-title">章节大纲</h2>'
Z['page_43810c0f-9b01-40b7-9ee2-d5ef0def1a31_titlecreatedbycookbook'] = '<h2 data-type="document-title" id="page_43810c0f-9b01-40b7-9ee2-d5ef0def1a31_titlecreatedbycookbook" data-rex-keep="true"><span data-type="" itemprop="" class="os-text">导言</span></h2>'
Z.update(listmap_full(slug, {
 'blk-00003': [
  '<a class="os-chapter-objective" href="14-1-cyber-resources-management-frameworks" aria-label="前往第 14.1 节 网络资源质量管理框架" data-page-slug="14-1-cyber-resources-management-frameworks" data-page-uuid="22ff9ab4-c0c6-41d2-9191-df079e5cae07" data-page-fragment="">\n    <span class="os-number">14.1</span>\n    <span class="os-divider"> </span>\n    <span data-type="" itemprop="" class="os-text">网络资源质量管理框架</span>\n  </a>',
  '<a class="os-chapter-objective" href="14-2-cybersecurity-deep-dive" aria-label="前往第 14.2 节 网络安全深入探讨" data-page-slug="14-2-cybersecurity-deep-dive" data-page-uuid="df657226-d212-42df-be39-1bf922f2c351" data-page-fragment="">\n    <span class="os-number">14.2</span>\n    <span class="os-divider"> </span>\n    <span data-type="" itemprop="" class="os-text">网络安全深入探讨</span>\n  </a>',
  '<a class="os-chapter-objective" href="14-3-governing-the-use-of-cyber-resources" aria-label="前往第 14.3 节 网络资源使用治理" data-page-slug="14-3-governing-the-use-of-cyber-resources" data-page-uuid="3aa1e7d8-8556-4268-998b-8989ea65c7c7" data-page-fragment="">\n    <span class="os-number">14.3</span>\n    <span class="os-divider"> </span>\n    <span data-type="" itemprop="" class="os-text">网络资源使用治理</span>\n  </a>',
 ],
}))
Z['para-00001'] = '<p id="para-00001">网络资源的大规模采用，在确保底层解决方案的质量（如安全性、性能、可靠性）以及当代与后代的负责任使用（如关注可持续性、伦理与职业素养）方面面临挑战。TechWorks 是一家虚构的初创公司，致力于将创新技术作为可复制商业模式与业务增长推动力。该公司面临本章讨论的各类挑战。尤其是，TechWorks 能否成功定义、度量并执行网络资源质量要求与网络计算治理机制，对公司运营卓越性有深远影响，并为其开发的创新解决方案带来竞争优势。</p>'
Z.update(figmap3(slug, {
 'fig-00001': '图 14.1 随着技术进步，不断演进的数字平台使我们在优化用户体验的同时保护社会与地球变得更加困难。（来源：改自 Shawn Miller/美国陆军工程研发中心、“140218-N-XX999-002”，公有领域）',
}))
run2(slug, '导言', Z)
