# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, 'tools/translations')
from s055_core import run2, figmap2, h3map, pmap, block_map
import re

slug = '10-introduction'
Z = {}
Z.update(figmap2(slug, {
 'fig-00001': '隐喻式建筑将象征性元素与模式融入设计，以在空间中创建叙事，例如这栋政府建筑中象征透明性的窗户。计算机科学同样运用模式来解决问题并构建叙事。（图片来源：修改自 Dylan/Flickr 的“Keep ‘em coming”，CC BY 2.0）',
}))
Z['blk-00001'] = '<h2 class="os-title">章节大纲</h2>'
Z['blk-00003'] = '''<ul class="os-chapter-objectives"><li class="os-chapter-objective">
  <a class="os-chapter-objective" href="10-1-patterns-management" aria-label="前往第 10.1 节 模式管理" data-page-slug="10-1-patterns-management" data-page-uuid="204935e9-9c8e-4c9e-b997-d8f1dc342f9b" data-page-fragment="">
    <span class="os-number">10.1</span>
    <span class="os-divider"> </span>
    <span data-type="" itemprop="" class="os-text">模式管理</span>
  </a>
</li>
<li class="os-chapter-objective">
  <a class="os-chapter-objective" href="10-2-enterprise-architecture-management-frameworks" aria-label="前往第 10.2 节 企业架构管理框架" data-page-slug="10-2-enterprise-architecture-management-frameworks" data-page-uuid="180613df-5d15-4af8-83a2-3d26cff1a997" data-page-fragment="">
    <span class="os-number">10.2</span>
    <span class="os-divider"> </span>
    <span data-type="" itemprop="" class="os-text">企业架构管理框架</span>
  </a>
</li>
<li class="os-chapter-objective">
  <a class="os-chapter-objective" href="10-3-solution-architecture-management" aria-label="前往第 10.3 节 解决方案架构管理" data-page-slug="10-3-solution-architecture-management" data-page-uuid="84aa08d8-c76b-4063-908e-f26806f1ee73" data-page-fragment="">
    <span class="os-number">10.3</span>
    <span class="os-divider"> </span>
    <span data-type="" itemprop="" class="os-text">解决方案架构管理</span>
  </a>
</li></ul>'''
Z['page_3e5679ad-196f-46d1-8403-426c41a15abe_titlecreatedbycookbook'] = '<h2 data-type="document-title" id="page_3e5679ad-196f-46d1-8403-426c41a15abe_titlecreatedbycookbook" data-rex-keep="true"><span data-type="" itemprop="" class="os-text">导言</span></h2>'
Z['para-00001'] = '<p id="para-00001">TechWorks 正面临许多技术问题，例如各部门之间数据传输困难、资源共享困难以及最终用户培训困难。首席信息官（CIO）建议聘请一位<span data-type="term" class="no-emphasis" id="term-00001" group-by="s">解决方案架构经理</span>，由其负责组建团队、建立关系、制定战略，并为当前问题提出解决方案，同时发掘任何可用机会。</p>'
Z['blk-00005'] = '<h3 data-type="footnote-refs-title">脚注</h3>'
Z['blk-00007'] = '<ul data-list-type="bulleted" data-bullet-style="none"><li id="foot-00001" data-type="footnote-ref"><a role="doc-backlink" href="#footnote-ref1">1</a><span data-type="footnote-ref-content">将问题分解为子问题，再将各子问题的解组合为最终解。</span></li></ul>'
run2(slug, '导言', Z)
