# -*- coding: utf-8 -*-
"""D36-045 batch runner: apply per-slug translation maps to page data."""
import sys, re, json
sys.path.insert(0, '/tmp/d36_045')
sys.path.insert(0, 'tools/translations')
from d36_045_core import (load, setup, put, finish, inline_fill, html_para, html_ul,
                          fig_localize, clean, TITLES)
from fig_titles import FIG_ZH

def apply(T, FIG=None, LIST=None, override_titles=None, tables=None):
    FIG = FIG or {}
    LIST = LIST or {}
    tables = tables or {}
    for slug, P in T.items():
        d = load(slug)
        setup(d, slug, (override_titles or {}).get(slug))
        B = {b['id']: b for b in d['blocks']}
        F = FIG.get(slug, {})
        for b in d['blocks']:
            bid, en, tag = b['id'], b['en'], b['tag']
            if bid in F:
                spec = F[bid]
                title_zh, cap_zh = (spec[0], spec[1]) if isinstance(spec, (list, tuple)) else (None, spec)
                alt_zh = spec[2] if isinstance(spec, (list, tuple)) and len(spec) > 2 else None
                put(d, bid, fig_localize(en, title_zh, cap_zh, alt_zh))
        for bid, zh in P.items():
            assert bid in B, (slug, bid, 'missing block')
            en, tag = B[bid]['en'], B[bid]['tag']
            if bid in F: continue
            if isinstance(zh, (list, tuple)):
                if tag in ('ul', 'ol'):
                    put(d, bid, html_ul(bid, list(zh)))
                elif tag == 'dl':
                    dt = re.search(r'<dt>([\s\S]*?)</dt>', en)
                    dd = re.search(r'(<dd\b[^>]*>)([\s\S]*?)(</dd>)', en)
                    assert dt and dd, (slug, bid)
                    put(d, bid, '<dl id="' + bid + '"><dt>' + zh[0] + '</dt> ' + dd.group(1) + zh[1] + dd.group(3) + '</dl>')
                else: raise ValueError('list for ' + tag + ' ' + bid)
            elif isinstance(zh, str) and '{{' in zh:
                put(d, bid, inline_fill(en, zh))
            elif isinstance(zh, str) and zh.startswith('<'):
                put(d, bid, zh)
            elif tag == 'p':
                put(d, bid, html_para(bid, zh))
            elif tag in ('h2','h3','h4'):
                put(d, bid, re.sub(r'(<h[234][^>]*>)([\s\S]*?)(</h[234]>)', lambda m: m.group(1)+zh+m.group(3), en, count=1))
            else:
                put(d, bid, zh)
        for bid, items in LIST.get(slug, {}).items():
            en = B[bid]['en']
            lis = re.findall(r'<li>([\s\S]*?)</li>', en)
            assert len(lis) == len(items), (slug, bid, len(lis), len(items), [clean(x) for x in lis])
            zh = re.sub(r'(<li>)[\s\S]*?(</li>)', lambda m, it=iter(items): m.group(1) + next(it) + m.group(2), en)
            put(d, bid, zh)
        finish(d, slug)
