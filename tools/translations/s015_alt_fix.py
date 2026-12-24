# -*- coding: utf-8 -*-
"""S015: replace remaining English alt/aria-label text in the 12 target pages."""
import sys, json, re
sys.path.insert(0, 'tools/translations')
from s015_core import *

EXTRA = {
 '8-2-visualizing-data': {
  'A bar graph titled, 2020 model year cars available in the US. The horizontal axis represents cars. The vertical axis representing percent ranges from 0 to 50, in increments of 5. The graph infers the following data. Hatchback: 4; Minivan: 6; Sedan: 34; Sports: 10; SUV: 44; Wagon: 4. Note: all values are approximate.':
  '一幅题为“美国 2020 款在售汽车”的条形图。横轴表示汽车类别，纵轴表示百分比，范围 0 至 50，每格 5。大致数据为：掀背车 4%；厢式车 6%；轿车 34%；跑车 10%；SUV 44%；旅行车 4%。注：所有数值均为近似值。',
 },
 '8-7-applications-of-the-normal-distribution': {
  'A histogram titled, average SAT scores at US institutions. The horizontal axis representing average SAT ranges from 750 to 1600, in increments of 50. The vertical axis representing frequency ranges from 0 to 300, in increments of 100. The histogram infers the following data. 750 to 800: 4. 800 to 850: 5. 850 to 900: 15. 900 to 950: 25. 950 to 1000: 85. 1000 to 1050: 170. 1050 to 1100: 230. 1100 to 1150: 275. 1150 to 1200: 230. 1200 to 1250: 110. 1250 to 1300: 70. 1300 to 1350: 50. 1350 to 1400: 40. 1400 to 1450: 40. 1450 to 1500: 20. 1500 to 1550: 25. 1550 to 1600: 5. Note: all values are approximate.':
  '一幅题为“美国各院校平均 SAT 成绩”的直方图。横轴表示平均 SAT 成绩，范围 750 至 1600，每格 50；纵轴表示频数，范围 0 至 300，每格 100。大致数据为：750–800: 4；800–850: 5；850–900: 15；900–950: 25；950–1000: 85；1000–1050: 170；1050–1100: 230；1100–1150: 275；1150–1200: 230；1200–1250: 110；1250–1300: 70；1300–1350: 50；1350–1400: 40；1400–1450: 40；1450–1500: 20；1500–1550: 25；1550–1600: 5。注：所有数值均为近似值。',
 },
}
PREFIX = '放大查看图片：'
for slug, mapping in EXTRA.items():
    d = load(slug); tr = json.load(open(f'data/translations/{BOOK}/{slug}.json'))
    upd = {}
    for b in d['blocks']:
        z = tr['blocks'][b['id']]
        def repl(m):
            val = m.group(2)
            pre = ''
            if val.startswith(PREFIX):
                pre, val = PREFIX, val[len(PREFIX):]
            return m.group(1) + '="' + (pre + mapping.get(val, val)).replace('"','&quot;') + '"'
        nz = re.sub(r'\b(alt|data-alt|aria-label)="([^"]*)"', repl, z)
        if nz != z: upd[b['id']] = nz
    for b in d['blocks']:
        if b['id'] in upd:
            b['zh'] = upd[b['id']]
            b['text_zh'] = clean(b['zh'])
    tr['blocks'].update(upd)
    json.dump(d, open(f'data/books/{BOOK}/pages/{slug}.json', 'w'), ensure_ascii=False, indent=2)
    json.dump(tr, open(f'data/translations/{BOOK}/{slug}.json', 'w'), ensure_ascii=False, indent=2)
    print('extra alt', slug, len(upd))
