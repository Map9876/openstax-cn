# -*- coding: utf-8 -*-
"""D36-033 表格中文译文"""
import re, sys
sys.path.insert(0, 'tools/translations')
from d36_033_core import cite_aria, put, finish, load, setup, inline_fill

TABLES = {
'9-2-the-two-party-system': {
'fs-id1171472063400': [
 ['时期', '政党体系与重组'],
 ['1796—1824', '第一政党体系：联邦党人（城市精英、南方种植园主、新英格兰）对抗民主共和党人（乡村、小农与工匠、南方与西部）。'],
 ['1828—1856', '第二政党体系：民主党人（南方、城市、农民与工匠、移民）对抗辉格党人（前联邦党人、北方、中产阶级、本土出生美国人）。'],
 ['1860—1892', '第三政党体系：共和党人（前辉格党人加非裔美国人）掌控总统职位。仅有一位民主党人格罗弗·克利夫兰当选总统（1884、1892）。'],
 ['1896—1932', '第四政党体系：共和党人掌控总统职位。仅有一位民主党人伍德罗·威尔逊当选总统（1912、1916）。平民党人与进步党人向两大党发起挑战。'],
 ['1932—1964', '第五政党体系：民主党人掌控总统职位。仅有一位共和党人德怀特·艾森豪威尔当选总统（1952、1956）。随着非裔美国人加入民主党联盟，两大党发生重要重组。'],
 ['1964—至今', '第六政党体系：无一政党单独掌控总统职位。随着南方白人与许多北方工人阶级开始投票支持共和党，重组持续进行。拉美裔与亚裔移民大量涌入，其中多数投票支持民主党。'],
]},
'10-3-interest-groups-as-political-participation': {
'fs-id1171473160291': [
 ['游说公司', '游说年度总收入'],
 ['Akin, Gump 等', '49,870,000 美元'],
 ['Brownstein, Hyatt 等', '48,365,000 美元'],
 ['BGR Group', '31,630,000 美元'],
 ['Cornerstone Government Affairs', '28,020,000 美元'],
 ['Holland & Knight', '27,990,000 美元'],
 ['Ballard Partners', '24,420,000 美元'],
 ['Squire Patton Boggs', '24,215,000 美元'],
 ['Invariant LLC', '21,140,000 美元'],
 ['Forbes Tate Partners', '19,400,000 美元'],
 ['Capitol Counsel', '19,110,000 美元'],
 ['K&L Gates', '18,330,000 美元'],
 ['Mehlman, Castagnetti 等', '17,836,000 美元'],
 ['Peck Madigan Jones', '17,150,000 美元'],
 ['Van Scoyoc Assoc', '17,130,000 美元'],
 ['Crossroads Strategies', '16,550,000 美元'],
 ['Cassidy & Assoc', '16,430,000 美元'],
 ['Covington & Burling', '16,340,000 美元'],
 ['American Continental Group', '15,000,000 美元'],
 ['Alpine Group', '14,600,000 美元'],
 ['Subject Matter', '14,550,000 美元'],
]},
'11-1-the-institutional-design-of-congress': {
'fs-id1171473133675': [
 ['', '众议院', '参议院'],
 ['议员总数', '435', '100'],
 ['每州议员数', '1 名或以上，依人口而定', '2'],
 ['任期', '2 年', '6 年'],
 ['最低年龄', '25 岁', '30 岁'],
]},
}


def run():
    for slug, tbls in TABLES.items():
        d = load(slug); setup(d, slug)
        for bid, rows in tbls.items():
            en = [b['en'] for b in d['blocks'] if b['id'] == bid][0]
            en_rows = re.findall(r'<tr[^>]*>([\s\S]*?)</tr>', en)
            assert len(en_rows) == len(rows), (slug, bid, len(en_rows), len(rows))
            new_rows = []
            for r_en, r_zh in zip(en_rows, rows):
                cells = re.findall(r'(<t[dh][^>]*>)([\s\S]*?)(</t[dh]>)', r_en)
                assert len(cells) == len(r_zh), (slug, bid, len(cells), len(r_zh))
                new_rows.append('<tr>' + ''.join(o + z + c for (o, _, c), z in zip(cells, r_zh)) + '</tr>')
            z = re.sub(r'<tbody[^>]*>[\s\S]*?</tbody>',
                       lambda m: '<tbody>' + ''.join(new_rows) + '</tbody>', en, count=1)
            if '{{' in z:
                put(d, bid, inline_fill(en, z))
            else:
                put(d, bid, z)
            print('  set', bid, len([b for b in d['blocks'] if b['zh']]), '/', len(d['blocks']))
        finish(d, slug)


if __name__ == '__main__':
    run()
