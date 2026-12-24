# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, 'tools/translations')
from s050_core import save2, title_block, figmap

slug = '6-introduction'
Z = figmap(slug,
    cap_zh={'fig-00001': '操作系统运行在众多计算机和设备上，这意味着当它们需要更新（因错误或病毒）时，所有这些系统都需要相同的修复。（来源：Grj23/Wikimedia.com 对“Windows Blue Screen on room full of computers”的修改，CC0）'},
    alt_zh={'fig-00001': '一张彩色照片，显示多台计算机显示器出现蓝屏错误。'})
Z['title-' + slug] = title_block(slug, '导言')
Z['blk-00001'] = '<h2 class="os-title">章节大纲</h2>'
Z['blk-00003'] = '''<ul class="os-chapter-objectives"><li class="os-chapter-objective">
  <a class="os-chapter-objective" href="6-1-what-is-an-operating-system" aria-label="前往 6.1 什么是操作系统？" data-page-slug="6-1-what-is-an-operating-system" data-page-uuid="c4e8b337-73a3-4fa9-ae7a-538ff797c703" data-page-fragment="">
    <span class="os-number">6.1</span>
    <span class="os-divider"> </span>
    <span data-type="" itemprop="" class="os-text">什么是操作系统？</span>
  </a>
</li>
<li class="os-chapter-objective">
  <a class="os-chapter-objective" href="6-2-fundamental-os-concepts" aria-label="前往 6.2 操作系统基本概念" data-page-slug="6-2-fundamental-os-concepts" data-page-uuid="5128f132-4bbe-475d-b81d-29ad75215e01" data-page-fragment="">
    <span class="os-number">6.2</span>
    <span class="os-divider"> </span>
    <span data-type="" itemprop="" class="os-text">操作系统基本概念</span>
  </a>
</li>
<li class="os-chapter-objective">
  <a class="os-chapter-objective" href="6-3-processes-and-concurrency" aria-label="前往 6.3 进程与并发" data-page-slug="6-3-processes-and-concurrency" data-page-uuid="6b33208b-7bc6-4eec-b3a7-bb4bc693c5fd" data-page-fragment="">
    <span class="os-number">6.3</span>
    <span class="os-divider"> </span>
    <span data-type="" itemprop="" class="os-text">进程与并发</span>
  </a>
</li>
<li class="os-chapter-objective">
  <a class="os-chapter-objective" href="6-4-memory-management" aria-label="前往 6.4 内存管理" data-page-slug="6-4-memory-management" data-page-uuid="52f97c86-50e3-4d30-a7f9-e8d90b348ad2" data-page-fragment="">
    <span class="os-number">6.4</span>
    <span class="os-divider"> </span>
    <span data-type="" itemprop="" class="os-text">内存管理</span>
  </a>
</li>
<li class="os-chapter-objective">
  <a class="os-chapter-objective" href="6-5-file-systems" aria-label="前往 6.5 文件系统" data-page-slug="6-5-file-systems" data-page-uuid="8f90b720-7738-4585-99ee-2b6efb55a68c" data-page-fragment="">
    <span class="os-number">6.5</span>
    <span class="os-divider"> </span>
    <span data-type="" itemprop="" class="os-text">文件系统</span>
  </a>
</li>
<li class="os-chapter-objective">
  <a class="os-chapter-objective" href="6-6-reliability-and-security" aria-label="前往 6.6 可靠性与安全性" data-page-slug="6-6-reliability-and-security" data-page-uuid="58e216af-7529-4c4b-b0fd-3203e55c918b" data-page-fragment="">
    <span class="os-number">6.6</span>
    <span class="os-divider"> </span>
    <span data-type="" itemprop="" class="os-text">可靠性与安全性</span>
  </a>
</li></ul>'''
Z['page_ab548c8f-2100-4eb9-bf16-a7ef12cc5991_titlecreatedbycookbook'] = '<h2 data-type="document-title" id="page_ab548c8f-2100-4eb9-bf16-a7ef12cc5991_titlecreatedbycookbook" data-rex-keep="true"><span data-type="" itemprop="" class="os-text">导言</span></h2>'
save2(slug, '导言', Z)
