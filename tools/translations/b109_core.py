# -*- coding: utf-8 -*-
"""B109 concepts-biology translation helpers."""
import sys, re
sys.path.insert(0, 'tools/translations')
from b108_core import save, load, clean, H, P, FIG, PQ, TBL
from b105_core import p_keep, ul, dl, fig105, heading, comp_head, page_head, title_block, q_problem, fix_attrs, toc_ul
from b103_core import text_nodes, strip_empty_markup

BOOK = 'concepts-biology'

def head(slug, num, zh):
    return {f'title-{slug}': f'<h2 data-type="document-title"><span class="os-number">{num}</span> <span class="os-text">{zh}</span></h2>',
            'blk-00001': f'<h2 data-type="document-title" data-rex-keep="true">\n    <span class="os-text">{zh}</span></h2>'}

def C(en, zh):
    """Translate <p> preserving inline citations/links/tags; replace with single Chinese text node."""
    return p_keep(en, zh)

def O(en, items):
    """Translate <ol>/<ul> text nodes in order."""
    parts = re.split(r'(<[^>]+>)', en)
    idx = [i for i, x in enumerate(parts) if not x.startswith('<') and x.strip()]
    assert len(idx) == len(items), (len(idx), len(items), [parts[i][:40] for i in idx])
    for j, t in enumerate(items):
        parts[idx[j]] = t
    return ''.join(parts)

def F(en, cap, alt=None):
    return fig105(en, cap, alt)

def Q(en, stem, opts=None):
    return q_problem(en, stem, opts)

def D(en, terms, defs):
    return dl(en, terms, defs)

def X(en, texts):
    """Replace all text nodes in order (generic)."""
    return text_nodes(en, texts)
