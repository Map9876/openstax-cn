# -*- coding: utf-8 -*-
"""D36-034 正文渲染器：按 id 写入译文并生成双层数据"""
import sys, re
sys.path.insert(0, 'tools/translations')
from d36_034_core import load, setup, inline_fill, html_ul, html_para, fig_localize, put, finish
from d36_034_caps import CAPTIONS
from d36_034_tables import TABLES

def run(page_dict, plain_slugs=()):
    for slug, P in page_dict.items():
        d = load(slug); setup(d, slug)
        B = {b['id']: b['en'] for b in d['blocks']}
        for bid, rows in TABLES.get(slug, {}).items():
            en = [b['en'] for b in d['blocks'] if b['id'] == bid][0]
            en_rows = re.findall(r'<tr[^>]*>([\s\S]*?)</tr>', en)
            assert len(en_rows) == len(rows), (slug, bid)
            new_rows = []
            for r_en, r_zh in zip(en_rows, rows):
                cells = re.findall(r'(<t[dh][^>]*>)([\s\S]*?)(</t[dh]>)', r_en)
                assert len(cells) == len(r_zh), (slug, bid, r_en[:200])
                new_rows.append('<tr>' + ''.join(o + z + c for (o, _, c), z in zip(cells, r_zh)) + '</tr>')
            z = re.sub(r'<tbody[^>]*>[\s\S]*?</tbody>', lambda m: '<tbody>' + ''.join(new_rows) + '</tbody>', en, count=1)
            put(d, bid, z)
        for b0 in d['blocks']:
            if b0['id'].startswith(('OSC_', 'OSX_')) and b0['id'] not in P:
                assert b0['id'] in CAPTIONS, (slug, b0['id'])
                put(d, b0['id'], fig_localize(b0['en'], CAPTIONS[b0['id']]))
            if False:
                put(d, b0['id'], fig_localize(b0['en'], CAPTIONS[b0['id']]))
        for bid, zh in P.items():
            assert bid in B, (slug, bid)
            en = B[bid]
            if bid.startswith(('OSC_', 'OSX_')):
                put(d, bid, fig_localize(en, CAPTIONS[bid]))
            elif isinstance(zh, list):
                put(d, bid, html_ul(bid, zh))
            elif '{{' in zh:
                put(d, bid, inline_fill(en, zh))
            elif en.lstrip().startswith('<table'):
                put(d, bid, zh)
            elif slug in plain_slugs or en.lstrip().startswith(('<p', '<ul', '<div', '<dl', '<h')):
                put(d, bid, zh)
            else:
                put(d, bid, html_para(bid, zh))
        finish(d, slug)

if __name__ == '__main__':
    from d36_034_p11 import P
    from d36_034_p12 import P as P12
    run(P12)
    from d36_034_p13 import P as P13
    run(P13)
    from d36_034_p14 import P as P14
    run(P14)
