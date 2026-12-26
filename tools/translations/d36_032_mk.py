# -*- coding: utf-8 -*-
"""D36-032 段落级译文生成器：把 {{0}} 占位与中文文本合成为保留行内标签的 HTML。"""
import re, sys, json
sys.path.insert(0, 'tools/translations')
from d36_032_core import inline_tokens, render_token, cite_aria, fig_localize, html_para, put, finish, load, setup
from d36_032_caps import CAPTIONS
from d36_032_terms_map import TERM_ZH

# 单独的行内译名覆盖（按 block id 与 token 序号）
TOKEN_OVERRIDE = {}


def inline_fill(en, zh):
    toks = inline_tokens(en)
    segs = re.split(r'\{\{(\d+)\}\}', zh)
    assert len(segs) == 2 * len(toks) + 1, (len(segs), len(toks), zh[:120])
    out = [segs[0]]
    for i, t in enumerate(toks):
        tag, attrs, inner = t[0], t[1], t[2]
        key = (en[:0], i)
        if tag == 'a' and 'href="references"' in attrs:
            out.append(render_token(t, i))
        else:
            m = TOKEN_OVERRIDE.get((None, i))
            zinner = TERM_ZH.get(inner, inner)
            if (tag == 'span' and 'data-type="term"' in attrs) or (tag == 'em' and inner in TERM_ZH):
                zinner = TERM_ZH.get(inner, inner)
            if tag == 'a' and inner.startswith('Figure '):
                zinner = inner.replace('Figure ', '图 ')
            if tag == 'strong' and inner == 's':
                zinner = ''
            out.append(render_token((tag, attrs, zinner, t[3], t[4]), i))
        out.append(segs[2 * i + 2])
    return cite_aria(''.join(out))


def trans_page(slug, P):
    d = load(slug); setup(d, slug)
    B = {b['id']: b['en'] for b in d['blocks']}
    for bid, zh in P.items():
        assert bid in B, (slug, bid)
        en = B[bid]
        if bid.startswith(('OSC_', 'OSX_')):
            put(d, bid, fig_localize(en, zh))
        else:
            put(d, bid, inline_fill(en, zh))
    finish(d, slug)


def load_json(path):
    return json.load(open(path, encoding='utf-8'))
