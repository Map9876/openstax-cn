# -*- coding: utf-8 -*-
"""D36-044 通用题目渲染：按题干 <p> id 与选项列表 id 直接替换英文内容"""
import re, sys, json
sys.path.insert(0, 'tools/translations')
from d36_044_core import load, setup, put, finish, cite_aria, LINK_ZH, TERM_ZH
from d36_044_figs import FIGS

def para_render(en, zh):
    return re.sub(r'(<p[^>]*>)([\s\S]*?)(</p>)', lambda m: m.group(1)+zh+m.group(3), en, count=1)

def list_render(en, items):
    tag = 'ol' if re.search(r'<ol\b', en) else 'ul'
    return re.sub(r'<'+tag+r'\b[^>]*>[\s\S]*?</'+tag+r'>',
                  lambda m: '<'+tag+' id="'+re.search(r'id="([^"]+)"', m.group(0)).group(1)+'" type="a">'
                  + ''.join('<li>'+x+'</li>' for x in items) + '</'+tag+'>', en, count=1)

def render_page(slug, paras, lists=None, summary=None, figures=None):
    lists = lists or {}
    d = load(slug); setup(d, slug)
    B = {b['id']: b['en'] for b in d['blocks']}
    for b in d['blocks']:
        bid, en = b['id'], b['en']
        if bid in (figures if figures is not None else FIGS.get(slug, {})):
            F = figures if figures is not None else FIGS.get(slug, {})
            spec = F[bid]
            t, c = (spec[0], spec[1]) if isinstance(spec, (list, tuple)) else (None, spec)
            from d36_044_core import fig_localize
            put(d, bid, fig_localize(en, t, c))
        elif b['tag'] == 'div' and 'os-problem-container' in en:
            z = en
            m = re.search(r'<p id="([^"]+)">', z)
            if m and m.group(1) in paras:
                pidx = m.start()
                z = para_render(z, paras[m.group(1)])
                # substitute option lists within this problem block
                for ol in re.finditer(r'<(ol|ul)\b([^>]*)>', z):
                    oid = re.search(r'id="([^"]+)"', ol.group(2))
                    if oid and oid.group(1) in lists:
                        z = list_render(z, lists[oid.group(1)])
                put(d, bid, z)
        elif b['tag'] == 'p' and summary and bid in summary:
            put(d, bid, para_render(en, summary[bid]))
        elif b['tag'] == 'ul' and bid in lists:
            put(d, bid, list_render(en, lists[bid]))
    finish(d, slug)
