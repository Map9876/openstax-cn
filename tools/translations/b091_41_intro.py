# -*- coding: utf-8 -*-
import re
from b091_core import load, save, title, fig, nodes

slug = '41-introduction'
d = load(slug)
B = {b['id']: b['en'] for b in d['blocks']}
SECS = [
 ('41.1', '渗透调节与渗透平衡'),
 ('41.2', '肾脏与渗透调节器官'),
 ('41.3', '排泄系统'),
 ('41.4', '含氮废物'),
 ('41.5', '渗透调节功能的激素控制'),
]
z = {
 'title-41-introduction': title(slug, '41', '导言'),
 'fig-ch41_00_01': fig(B['fig-ch41_00_01'],
   '正如人类回收可利用的物品并将剩余物倾倒进垃圾填埋场一样，我们的身体也会利用并回收可利用的物质，而将剩余的代谢废物排出体外。机体复杂的系统已经发展出处理废物、维持稳定内环境的方式。（来源：Redwin Law 作品的修改版）',
   '照片显示两辆垃圾车正将所载垃圾倾倒入垃圾填埋场。'),
 'blk-00001': '<h2 class="os-title">本章大纲</h2>',
}
ol = nodes(B['blk-00003'], [x for pair in SECS for x in pair])
ol = re.sub(r'aria-label="Go to Section ([0-9.]+) ([^"]+)"',
            lambda m: 'aria-label="前往第 ' + m.group(1) + ' 节 ' + next((t for nn, t in SECS if nn == m.group(1)), m.group(2)) + '"', ol)
z['blk-00003'] = ol
z['page_0709b4f0-956a-4faa-892c-bd8af2f99f40_titlecreatedbycookbook'] = B['page_0709b4f0-956a-4faa-892c-bd8af2f99f40_titlecreatedbycookbook'].replace('>Introduction</span>', '>导言</span>')
save(slug, '导言', z)
