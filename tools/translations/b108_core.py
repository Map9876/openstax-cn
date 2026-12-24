# -*- coding: utf-8 -*-
"""B108 concepts-biology translation helpers."""
import sys, re
sys.path.insert(0, 'tools/translations')
from b105_core import save, load, clean, p_keep, ul, dl, fig105, heading, comp_head, page_head, title_block, q_problem, fix_attrs, toc_ul

BOOK = 'concepts-biology'

def H(en, zh):
    """Translate an <h3>/<h4> heading preserving all tags and attributes."""
    parts = re.split(r'(<[^>]+>)', en)
    idx = [i for i, x in enumerate(parts) if not x.startswith('<') and x.strip()]
    assert idx, en[:80]
    parts[idx[0]] = zh
    for i in idx[1:]:
        parts[i] = ''
    return ''.join(parts)

def P(en, zh):
    """Translate a <p> body with inline figure/table citation links kept intact."""
    cites = re.findall(r'(<a\b[^>]*>)(Figure|Table)\s+(\d+(?:\.\d+)?)(</a>)', en)
    label = '图 ' if 'Figure' in [c[1] for c in cites] else '表 '
    for a, kind, num, c in cites:
        l = '图 ' if kind == 'Figure' else '表 '
        en = en.replace(a + kind + ' ' + num + c, a + l + num + c, 1)
    def repl(m):
        return m.group(1) + zh + m.group(3)
    z = re.sub(r'^(\s*<p\b[^>]*>)([\s\S]*)(</p>\s*)$', repl, en)
    assert z != en, en[:80]
    return z

def FIG(en, cap, alt=None):
    return fig105(en, cap, alt)

def PQ(en, stem, opts=None):
    return q_problem(en, stem, opts)

def TBL(en, rows):
    parts = re.split(r'(<[^>]+>)', en)
    idx = [i for i, x in enumerate(parts) if not x.startswith('<') and x.strip()]
    assert len(idx) == len(rows), (len(idx), len(rows), [parts[i][:40] for i in idx])
    for j, t in enumerate(rows):
        parts[idx[j]] = t
    return ''.join(parts)
