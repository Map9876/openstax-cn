# -*- coding: utf-8 -*-
import re
from s047_core import save2, title_block, figmap

slug = '4-introduction'
F = figmap(slug, cap_zh={
 'fig-00001': '低级编程语言几乎不支持抽象，也不提供抽象；它们让程序员用更接近英语的语言编写软件，适合为能量与计算资源有限的移动设备（如假肢）提供动力的系统软件。（来源：Sebastiaan ter Burg/Flicker 所作「Tilly Lockey at the SingularityU The Netherlands Summit 2016」的修改版，CC BY 2.0）',
}, alt_zh={
 'fig-00001': '一名佩戴机械臂的年轻女孩的照片。'
})
Z = dict(F)
Z.update({
 'title-' + slug: title_block(slug, '导言'),
 'blk-00001': '<h2 class="os-title">章节大纲</h2>',
 'blk-00003': '''<ul class="os-chapter-objectives"><li class="os-chapter-objective">
  <a class="os-chapter-objective" href="4-1-models-of-computation" aria-label="前往第 4.1 节" data-page-slug="4-1-models-of-computation" data-page-uuid="5a65eda0-da25-42ba-9ec9-75b8c534cd27" data-page-fragment="">
    <span class="os-number">4.1</span>
    <span class="os-divider"> </span>
    <span data-type="" itemprop="" class="os-text">计算模型</span>
  </a>
</li>
<li class="os-chapter-objective">
  <a class="os-chapter-objective" href="4-2-building-c-programs" aria-label="前往第 4.2 节" data-page-slug="4-2-building-c-programs" data-page-uuid="14b643d2-bbcd-4f07-a796-c917d958d378" data-page-fragment="">
    <span class="os-number">4.2</span>
    <span class="os-divider"> </span>
    <span data-type="" itemprop="" class="os-text">构建 C 程序</span>
  </a>
</li>
<li class="os-chapter-objective">
  <a class="os-chapter-objective" href="4-3-parallel-programming-models" aria-label="前往第 4.3 节" data-page-slug="4-3-parallel-programming-models" data-page-uuid="80bc2c09-3fae-4a9d-bdcb-29121e05190b" data-page-fragment="">
    <span class="os-number">4.3</span>
    <span class="os-divider"> </span>
    <span data-type="" itemprop="" class="os-text">并行编程模型</span>
  </a>
</li>
<li class="os-chapter-objective">
  <a class="os-chapter-objective" href="4-4-applications-of-programming-models" aria-label="前往第 4.4 节" data-page-slug="4-4-applications-of-programming-models" data-page-uuid="9bab4b43-0660-40b8-9efc-486f8c551b33" data-page-fragment="">
    <span class="os-number">4.4</span>
    <span class="os-divider"> </span>
    <span data-type="" itemprop="" class="os-text">编程模型的应用</span>
  </a>
</li></ul>''',
 'page_fdbf96bc-fbca-4605-b2b6-97356f00bb01_titlecreatedbycookbook': '<h2 data-type="document-title" id="page_fdbf96bc-fbca-4605-b2b6-97356f00bb01_titlecreatedbycookbook" data-rex-keep="true"><span data-type="" itemprop="" class="os-text">导言</span></h2>',
 'para-00001': '<p id="para-00001">我们称为「计算机」的机器，包括现代台式机、笔记本电脑和 Web 服务器，速度极快、容量巨大。然而，计算机硬件也嵌入在不符合传统计算机定义的设备中：家用电器、汽车、智能恒温器、工具和电视机。除了节能与价格低廉之外，这些设备还可能要求轻巧、便携，甚至可穿戴。因此，嵌入式系统的处理速度与内存容量都十分有限。本章聚焦低级编程语言，实践中常用它们为资源受限设备编写软件。效率对于让这些设备有用且在经济上可行至关重要。嵌入式软件的效率成败攸关；换句话说，如果我们能写出运行快速、占用内存极少的高效代码，就能让技术帮助人们的日常生活。因此，计算机科学家相当重视低级语言的效率与速度，这也是低级语言对社会如此重要的原因。出于效率考虑，低级编程语言的语法依赖以计算机为中心、对人类而言较难使用的指令。这促使计算机科学家创造了「中级」语言，在兼顾效率的同时强调人类可读性。</p>',
 'para-00002': '<p id="para-00002">以我们虚构的公司 TechWorks 为例，它正把一系列下一代假肢推向市场。传统假肢有时使用不便、功能受限，而「智能」假肢可能带来革命性变化。这些假肢由计算机控制、接入互联网并利用人工智能，让需要假肢的人享有达到或超出预期的生活质量。</p>',
})
save2(slug, '导言', Z)
