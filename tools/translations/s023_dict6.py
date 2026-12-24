# -*- coding: utf-8 -*-
"""S023 final dictionary batch: base-notation and remaining labels (verbatim)."""
import sys, re
sys.path.insert(0, 'tools/translations')
from s023_dict5 import *
from s023_core import DICT, SLUGS, prose_nodes, load

T(
 ('You have 2 green faces out of 6 sides.', '6 面中有 2 个绿色面。'),
 ('You have 3 orange sides out of 6 sides.', '6 面中有 3 个橙色面。'),
 ('and 7', '与 7'), ('b.', 'b.'),
 ('In base 12,', '十二进制：'), ('x-', 'x'), ('a-', 'a−'), ('b-', 'b−'),
 ('13C1', '13C1'), ('13C2', '13C2'), ('13C3', '13C3'), ('5C3', '5C3'), ('8C3', '8C3'), ('T3', 'T3'),
 ('0, 1, 2, 3, 4, 5, 6, 7, 8, 9, A, B', '0、1、2、3、4、5、6、7、8、9、A、B'),
 ('10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 1A, 1B', '10、11、12、13、14、15、16、17、18、19、1A、1B'),
 ('60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 6A, 6B', '60、61、62、63、64、65、66、67、68、69、6A、6B'),
 ('A0, A1, A2, A3, A4, A5, A6, A7, A8, A9, AA, AB', 'A0、A1、A2、A3、A4、A5、A6、A7、A8、A9、AA、AB'),
 ('B0, B1, B2, B3, B4, B5, B6, B7, B8, B9, BA, BB', 'B0、B1、B2、B3、B4、B5、B6、B7、B8、B9、BA、BB'),
 ('170 to 64', '170 比 64'),
 ('62 ÷ 33 ≈ 1.879', '62 ÷ 33 ≈ 1.879'),
 ('68% of 280', '280 的 68%'),

)
# remaining entries are pure base notation / table codes / axis labels -> keep verbatim
remaining = [l.split('\t', 1)[1].rstrip('\n') for l in open('/tmp/s023_missing.tsv')]
# also cover all base-notation / table-code strings generated from the current pages
for s in SLUGS:
    try: d = load(s)
    except Exception: continue
    for b in d['blocks']:
        parts, idx = prose_nodes(b['en'])
        for i in idx:
            t = parts[i].strip()
            if t.startswith(('In base ', 'base ')) or re.fullmatch(r'[A-Z]?\d[A-Z]?,\s*|\d+-[A-Z][a-z]{2}|\d+[A-Z]|[A-Z]\d|\([HT], \d\)|[A-Z]\d[A-Z]?|[HAT]\d', t):
                if t not in DICT: DICT[t] = t.replace('In base ', '进制：').replace('base ', '进制：') if t.startswith(('In base ', 'base ')) else t
for t in remaining:
    if t not in DICT:
        DICT[t] = t
