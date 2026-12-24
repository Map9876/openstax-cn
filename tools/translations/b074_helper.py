# -*- coding: utf-8 -*-
"""B074 biology-2e shared translation helpers."""
import sys, re, html as H
sys.path.insert(0, 'tools/translations')
from b073_helper import (by, p, ul, h_block, dl, problem, fig, fig_tr,
                         section_head, title_created_by_cookbook, save, title_block,
                         section_toc, list_block, table_tr)
from b066_common import localize_fig, localize_refs, localize_table

BOOK = 'biology-2e'

def obj(slug, items):
    b = by(slug)
    return {
      'abstract-1': p('abstract-1', '学完本节后，你将能够：'),
      'abstract-2': '<ul>' + ''.join('<li>' + x + '</li>' for x in items) + '</ul>',
      'para-00001': p('para-00001', '学完本节后，你将能够：'),
      'list-00001': ul(b['list-00001'], items),
    }

def sub_head(en, text):
    return re.sub(r'(<span class="os-subtitle-label">)([\s\S]*?)(</span>)',
                  lambda m: m.group(1) + text + m.group(3), en, count=1)

def ol_block(en, items):
    m = re.search(r'(<ol[^>]*>)([\s\S]*?)(</ol>)', en)
    assert m, 'no ol'
    it = iter(items)
    def repl(mm):
        try: return '<li>' + next(it) + '</li>'
        except StopIteration: return mm.group(0)
    inner = re.sub(r'<li[^>]*>[\s\S]*?</li>', repl, m.group(2))
    assert next(it, None) is None, 'too many items'
    return en[:m.start(2)] + inner + en[m.end(2):]

def tab(en, heads, cells, summary=None):
    z = localize_table(en, cells, dict(zip(
        re.findall(r'<th[^>]*>([\s\S]*?)</th>', en)[:len(heads)], heads)))
    if summary:
        z = z.replace('data-summary="' + summary[0] + '"', 'data-summary="' + summary[1] + '"')
    return z

def qa(slug, num, title, items, options_map=None):
    b = by(slug)
    options_map = options_map or {}
    z = {
        'title-' + slug: title_block(num, num, title),
        'blk-00001': h_block(b['blk-00001'], title),
    }
    for bid, stem in items:
        z[bid] = problem(b[bid], stem, options_map.get(bid, []))
    save(slug, title, z)
