# -*- coding: utf-8 -*-
"""S018: chapter summary, key terms, key concepts, videos"""
import sys, re
sys.path.insert(0, 'tools/translations')
from s018_common import *

# 10-chapter-summary (sub-book-tree node, not on OpenStax; mirrors 7/8/9-chapter-summary)
s = '10-chapter-summary'
summary = {
 'title': '本章小结',
 'title-10-chapter-summary': title3(s, '本章小结'),
 'blk-00001': '<p>第 10 章 几何：点、直线与平面，角，三角形，多边形、周长与圆周，镶嵌，面积，体积与表面积，以及直角三角形三角学小结。</p>',
}
out = {f'title-{s}': summary['title-'+s], 'blk-00001': summary['blk-00001']}
page = {
  'book': BOOK, 'slug': s, 'title': {'en': 'Chapter Summary', 'zh': '本章小结'},
  'chapter': '', 'chapter_title': '10 Geometry', 'unit': None,
  'source_url': f'https://openstax.org/books/{BOOK}/pages/{s}', 'status': 'translated',
  'blocks': [
    {'id': f'title-{s}', 'tag': 'h2', 'en': title3(s, 'Chapter Summary'), 'zh': out[f'title-{s}'],
     'text_en': 'Chapter Summary', 'text_zh': '本章小结'},
    {'id': 'blk-00001', 'tag': 'p', 'en': '<p>Chapter 10 Geometry: Summary of points, lines, and planes, angles, triangles, polygons, perimeter, and circumference, tessellations, area, volume and surface area, and right triangle trigonometry.</p>',
     'zh': out['blk-00001'],
     'text_en': 'Chapter 10 Geometry: Summary of points, lines, and planes, angles, triangles, polygons, perimeter, and circumference, tessellations, area, volume and surface area, and right triangle trigonometry.',
     'text_zh': clean(out['blk-00001'])},
  ]
}
import json, os
json.dump(page, open(f'data/books/{BOOK}/pages/{s}.json', 'w'), ensure_ascii=False, indent=2)
json.dump({'title_zh': '本章小结', 'blocks': out},
          open(f'data/translations/{BOOK}/{s}.json', 'w'), ensure_ascii=False, indent=2)
print(f'OK {s}: 2 blocks')

# 10-key-terms
s = '10-key-terms'
d = load(s); B = {b['id']: b['en'] for b in d['blocks']}
m = {f'title-{s}': title3(s, '关键术语'), 'blk-00001': H34(B['blk-00001'], '关键术语')}
TERMS = {
 'list-00012': ['线段', '平面', '并集', '交集', '平行', '垂直'],
 'list-00002': ['顶点', '直角', '锐角', '钝角', '平角', '互余', '互补'],
 'list-00003': ['锐角三角形', '钝角三角形', '等腰三角形', '等边三角形', '斜边', '全等', '相似', '比例因子'],
 'list-00004': ['周长', '多边形', '五边形', '六边形', '七边形', '八边形', '四边形', '梯形', '平行四边形', '圆周'],
 'list-000030': ['镶嵌', '平移', '反射', '旋转', '滑移反射'],
 'list-000031': ['三角形', '正方形', '矩形', '菱形', '边心距', '半径', '圆'],
 'list-000021': ['表面积', '体积', '直棱柱', '直圆柱'],
 'list-000032': ['直角三角形', '正弦', '余弦', '正切'],
}
for bid, items in TERMS.items():
    m[bid] = LI_flat(B[bid], items)
apply(s, '关键术语', m, auto_figs=False)

# 10-videos
s = '10-videos'
d = load(s); B = {b['id']: b['en'] for b in d['blocks']}
m = {f'title-{s}': title3(s, '视频'), 'blk-00001': H34(B['blk-00001'], '视频')}
m['list-00005'] = LI_flat(B['list-00005'], [
  'M.C. 埃舍尔：如何创作镶嵌', 'M.C. 埃舍尔的数学艺术'])
apply(s, '视频', m, auto_figs=False)
