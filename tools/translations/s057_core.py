# -*- coding: utf-8 -*-
"""S057 introduction-computer-science batch translation helpers."""
import json, re, sys, html as H
sys.path.insert(0, 'tools/translations')
from s055_core import run2, h3map, figmap2, tablemap, listmap, pmap, block_map
from s047_core import save2, title_block, audit2
from s051_core import defs, qmap

BOOK = 'introduction-computer-science'
ATTR = '（来源：Copyright Rice University, OpenStax，CC BY-NC-SA 4.0 许可）'

def pmap_full(slug, paras):
    """Replace <p> block contents with translated HTML, preserving p id/class attributes."""
    bm = block_map(slug)
    out = {}
    for bid, txt in paras.items():
        b = bm[bid]
        assert b['tag'] in ('p', 'div'), (slug, bid, b['tag'])
        if b['tag'] == 'div':
            out[bid] = '<div data-type="question-stem">%s</div>' % txt
        else:
            m = re.match(r'^<p([^>]*)>', b['en'])
            out[bid] = '<p%s>%s</p>' % (m.group(1), txt)
    return out

def hmap(slug, mapping):
    """Translate h2 (including document-title and cookbook title) and h3/h4 title blocks."""
    bm = block_map(slug)
    out = {}
    for bid, b in bm.items():
        if b['tag'] not in ('h2', 'h3', 'h4'):
            continue
        txt = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', b['en'])).strip()
        mnum = re.search(r'<span class="os-number">([^<]+)</span>', b['en'])
        key = txt[len(mnum.group(1)):].strip() if (mnum and txt.startswith(mnum.group(1))) else txt
        if key not in mapping and txt in mapping:
            key = txt
        if key in mapping:
            z = re.sub(r'(<span[^>]*class="os-text"[^>]*>)[^<]*(</span>)',
                       lambda m: m.group(1) + mapping[key] + m.group(2), b['en'], count=1)
            if 'class="os-text"' not in z:
                z = re.sub(r'(<span class="os-subtitle-label">)[^<]*(</span>)',
                           lambda m: m.group(1) + mapping[key] + m.group(2), b['en'], count=1)
            out[bid] = z
    return out

def figmap3(slug, cap_zh, alt_zh=None):
    """Figure captions and alt text preserving all markup; keyed by fig id."""
    d = json.load(open('data/books/%s/pages/%s.json' % (BOOK, slug), encoding='utf-8'))
    alt_zh = alt_zh or {}
    out = {}
    for b in d['blocks']:
        if b['tag'] != 'div' or 'os-figure' not in b['en']:
            continue
        en = b['en']
        m = re.search(r'id="(fig-\d+)"', en)
        fid = m.group(1) if m else None
        assert fid in cap_zh, (slug, 'missing cap', b['id'], fid)
        z = en.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
        z = re.sub(r'aria-label="(Click to enlarge image of|View Figure) ([^"]+)"',
                   r'aria-label="点击放大图片：\2"', z)
        cap = cap_zh[fid] + (' ' + ATTR if ATTR not in cap_zh[fid] else '')
        m2 = re.search(r'(<span class="os-caption">)([\s\S]*?)(</span>)', z)
        assert m2, ('no caption', slug, b['id'])
        z = z[:m2.start(2)] + cap + z[m2.end(2):]
        a = alt_zh.get(fid) or re.sub(r'<[^>]+>', '', cap_zh[fid].replace('"', '')).strip()
        ea = H.escape(a, quote=True)
        for pat in [r'(data-alt=")[^"]*(")', r'(?<![a-zA-Z-])(alt=")[^"]*(")', r'(aria-label="点击放大图片：)[^"]*(")']:
            z = re.sub(pat, lambda m: m.group(1) + ea + m.group(2), z, count=1)
        out[b['id']] = z
    return out

def listmap_full(slug, lists_zh):
    """Replace <li> inner content (including nested lists/code) preserving li attributes."""
    bm = block_map(slug)
    out = {}
    for bid, items in lists_zh.items():
        if bid.startswith('blk-') and 'footnote-ref' in bm[bid]['en']:
            continue
        en = bm[bid]['en']
        vals = iter(items)
        def repl(m):
            try:
                return m.group(1) + next(vals) + m.group(3)
            except StopIteration:
                return m.group(0)
        out[bid] = re.sub(r'(<li[^>]*>)([\s\S]*?)(</li>)', repl, en)
        assert next(vals, None) is None, (slug, bid, 'extra items')
    return out
