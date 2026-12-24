# -*- coding: utf-8 -*-
"""S051 introduction-computer-science batch translation helpers."""
import json, re, sys
sys.path.insert(0, 'tools/translations')
from s047_core import save2, figmap, title_block, nodes, audit2
from s046_core import finish_one
from s050_core import set_nodes

BOOK = 'introduction-computer-science'

def zhfile(slug):
    return 'data/books/%s/pages/%s.json' % (BOOK, slug)

def block_map(slug):
    return {b['id']: b for b in json.load(open(zhfile(slug), encoding='utf-8'))['blocks']}

def run(slug, title_zh, zh_map, h3=None):
    d = json.load(open(zhfile(slug), encoding='utf-8'))
    Z = dict(zh_map)
    Z['title-' + slug] = title_block(slug, title_zh)
    if h3:
        Z['blk-00001'] = '<h3 data-type="title"><span class="os-text">%s</span></h3>' % h3
    save2(slug, title_zh, Z)

def defs(slug, mapping):
    """mapping: block id -> (term zh, definition zh)"""
    out = {}
    for bid, (term, desc) in mapping.items():
        out[bid] = '<dl id="%s">\n  <dt>%s</dt>\n  <dd>%s</dd></dl>' % (bid, term, desc)
    return out

def qmap(slug, stems, answers=None, extra=None):
    byid = block_map(slug)
    Z = {}
    for bid, b in byid.items():
        if bid in ('title-' + slug, 'blk-00001'):
            continue
        elif bid in stems:
            Z[bid] = '<div data-type="question-stem">%s</div>' % stems[bid]
        elif answers and bid in answers:
            Z[bid] = re.sub(r'(<div data-type="answer-content">)[\s\S]*?(</div>)',
                            lambda m, q=iter(answers[bid]): m.group(1) + next(q) + m.group(2),
                            b['en'])
        elif extra and bid in extra:
            Z[bid] = extra[bid]
        else:
            raise AssertionError((slug, 'unmapped', bid))
    assert set(stems) <= set(byid), (slug, 'extra stems', set(stems) - set(byid))
    return Z
