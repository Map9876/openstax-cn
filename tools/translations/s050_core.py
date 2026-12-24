# -*- coding: utf-8 -*-
"""S050 introduction-computer-science batch translation helpers."""
import json, re, sys, html as H
sys.path.insert(0, 'tools/translations')
from s047_core import save2, figmap, title_block, nodes, audit2

def set_nodes(en, mapping):
    parts = re.split(r'(<[^>]+>)', en); idx = [0]
    for i, p in enumerate(parts):
        if p.startswith('<') or not p.strip(): continue
        if idx[0] in mapping: parts[i] = mapping[idx[0]]
        idx[0] += 1
    return ''.join(parts)

BOOK = 'introduction-computer-science'

def zhfile(slug):
    return 'data/books/%s/pages/%s.json' % (BOOK, slug)

def block_map(slug):
    return {b['id']: b for b in json.load(open(zhfile(slug), encoding='utf-8'))['blocks']}

def qmap(slug, stems, answers=None, tables=None, extra=None):
    """Build full block-id -> zh html mapping for exercise-type pages."""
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
        elif tables and bid in tables:
            Z[bid] = re.sub(r'(<td[^>]*>)([\s\S]*?)(</td>)',
                            lambda m, q=iter(tables[bid]): m.group(1) + next(q) + m.group(3),
                            b['en'])
        elif extra and bid in extra:
            Z[bid] = extra[bid]
        else:
            raise AssertionError((slug, 'unmapped', bid))
    assert set(stems) <= set(byid), (slug, 'extra stems', set(stems) - set(byid))
    return Z

def cells(en):
    return [x for x in re.findall(r'<td[^>]*>([\s\S]*?)</td>', en)]

def answers(en):
    return re.findall(r'<div data-type="answer-content">([\s\S]*?)</div>', en)

def textnodes(en):
    return [p for p in re.split(r'(<[^>]+>)', en) if not p.startswith('<') and p.strip()]
