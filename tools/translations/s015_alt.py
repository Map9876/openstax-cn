# -*- coding: utf-8 -*-
"""S015: localize figure alt / aria-label attributes in chapter 8 pages."""
import sys, json, re
sys.path.insert(0, 'tools/translations')
from s015_core import *

ALT = {
'8-introduction': {
 'Three women playing basketball.': '三名女性正在打篮球。',
},
'8-1-gathering-and-organizing-data': {
 'A hand is shown holding a pen as it ticks off a box on a survey sheet.': '一只手拿着笔，在调查问卷上勾选一个方框。',
 'George Gallup gives a speech as he stands at a podium.': '乔治·盖洛普站在讲台发表演讲。',
},
'8-2-visualizing-data': {
 "A group of people are at a table, with their hands shown holding pens. They're all pointing to data on a piece of paper.": '一群人围坐在桌旁，手里拿着笔，都指着纸上的数据。',
 'A portrait of Florence Nightingale.': '弗洛伦斯·南丁格尔的肖像。',
 'A portrait of Minard’s Napoleon Map.': '米纳尔的拿破仑侵俄地图图像。',
},
'8-3-mean-median-and-mode': {
 'A group of four people are standing in a line in order by increasing height.': '四个人按身高从矮到高排成一列。',
},
'8-4-range-and-standard-deviation': {
 'A standardized test form with bubbles for options A, B, C, and D is shown. The answer choices for the first three questions are filled in.': '一张标准化考试答题卡，含 A、B、C、D 选项的涂圈，前三题的答案已涂填。',
},
'8-5-percentiles': {
 "A graduate's hand is holding a rolled certificate paper tied with a ribbon.": '一名毕业生的手拿着用丝带系好的卷轴毕业证书。',
},
'8-7-applications-of-the-normal-distribution': {
 'A hand is holding a pencil and filling in the scantron sheet.': '一只手拿着铅笔填写光电阅读答题卡。',
},
}

GENERAL = {
 'Go to Google Sheets': '前往 Google 表格',
 'Go to YOUR TURN 8.11': '前往轮到你了 8.11',
 'Go to Digest of Education Statistics': '前往《教育统计摘要》',
 'Go to The Normal Distribution': '前往正态分布',
 'View Figure 8.47': '查看图 8.47',
 'View Figure 8.48': '查看图 8.48',
}

def zh_alt(en, mapping):
    if en.startswith('Click to enlarge image of '):
        return '放大查看图片：' + zh_alt(en[len('Click to enlarge image of '):], mapping)
    return mapping.get(en, en)

for slug, mapping in ALT.items():
    d = load(slug)
    B = {b['id']: b['en'] for b in d['blocks']}
    tr = json.load(open(f'data/translations/{BOOK}/{slug}.json'))
    upd = {}
    for b in d['blocks']:
        z = tr['blocks'][b['id']]
        orig = z
        z = re.sub(r'\b(alt|data-alt|aria-label)="([^"]*)"',
                   lambda m: m.group(1) + '="' + zh_alt(m.group(2), mapping).replace('"','&quot;') + '"', z)
        for k, v in GENERAL.items(): z = z.replace(k, v)
        if z != orig: upd[b['id']] = z
    for b in d['blocks']:
        if b['id'] in upd:
            b['zh'] = upd[b['id']]
            b['text_zh'] = clean(b['zh'])
    tr['blocks'].update(upd)
    json.dump(d, open(f'data/books/{BOOK}/pages/{slug}.json', 'w'), ensure_ascii=False, indent=2)
    json.dump(tr, open(f'data/translations/{BOOK}/{slug}.json', 'w'), ensure_ascii=False, indent=2)
    print('alt', slug, len(upd))
