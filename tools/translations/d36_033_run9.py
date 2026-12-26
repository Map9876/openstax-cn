# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, 'tools/translations')
from d36_033_core import load, setup, inline_fill, html_para, fig_localize, put, finish
from d36_033_caps import CAPTIONS
from d36_033_p9 import P
from d36_033_tables import TABLES

for slug, P0 in P.items():
    d = load(slug); setup(d, slug)
    B = {b['id']: b['en'] for b in d['blocks']}
    for bid, zh in P0.items():
        assert bid in B, (slug, bid)
        en = B[bid]
        if bid.startswith(('OSC_', 'OSX_')):
            put(d, bid, fig_localize(en, zh))
        elif '{{' in zh:
            put(d, bid, inline_fill(en, zh))
        else:
            put(d, bid, html_para(bid, zh))
    if slug in TABLES:
        import re
        for bid, rows in TABLES[slug].items():
            en = [b['en'] for b in d['blocks'] if b['id'] == bid][0]
            en_rows = re.findall(r'<tr[^>]*>([\s\S]*?)</tr>', en)
            assert len(en_rows) == len(rows), (slug, bid)
            new_rows = []
            for r_en, r_zh in zip(en_rows, rows):
                cells = re.findall(r'(<t[dh][^>]*>)([\s\S]*?)(</t[dh]>)', r_en)
                assert len(cells) == len(r_zh), (slug, bid)
                new_rows.append('<tr>' + ''.join(o + z + c for (o, _, c), z in zip(cells, r_zh)) + '</tr>')
            z = re.sub(r'<tbody[^>]*>[\s\S]*?</tbody>',
                       lambda m: '<tbody>' + ''.join(new_rows) + '</tbody>', en, count=1)
            put(d, bid, z)
    finish(d, slug)
