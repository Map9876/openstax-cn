# -*- coding: utf-8 -*-
"""S053 introduction-computer-science batch translation helpers."""
import json, re, sys, html as H
sys.path.insert(0, 'tools/translations')
from s047_core import save2, title_block, audit2
from s052_core import figmap, block_map
from s051_core import run, defs

BOOK = 'introduction-computer-science'
ATTR = '（来源：Copyright Rice University, OpenStax，CC BY-NC-SA 4.0 许可）'

def run2(slug, title_zh, Z):
    """Full explicit block-id -> zh mapping, with h3 titles auto-filled."""
    bm = block_map(slug)
    Z = dict(Z)
    Z['title-' + slug] = title_block(slug, title_zh)
    for bid, b in bm.items():
        if b['tag'] == 'h3' and bid not in Z:
            txt = re.sub(r'<[^>]+>', '', b['en']).strip()
            Z[bid] = '<h3 data-type="title"><span class="os-text">%s</span></h3>' % txt
    save2(slug, title_zh, Z)

def h3map(slug, mapping):
    """Translate h3/h4 title blocks by their text_en via mapping."""
    bm = block_map(slug)
    out = {}
    for bid, b in bm.items():
        if b['tag'] in ('h3', 'h4'):
            txt = re.sub(r'<[^>]+>', '', b['en']).strip()
            if txt in mapping:
                z = b['en']
                z = re.sub(r'(<span class="os-text">)[^<]*(</span>)',
                           lambda m: m.group(1) + mapping[txt] + m.group(2), b['en'])
                if '<span class="os-text">' not in z:
                    z = re.sub(r'(<h[34][^>]*>)[^<]*(</h[34]>)',
                               lambda m: m.group(1) + mapping[txt] + m.group(2), z)
                out[bid] = z
        elif b['tag'] == 'h2' and bid != 'title-' + slug:
            txt = re.sub(r'<[^>]+>', '', b['en']).strip()
            if txt in mapping:
                out[bid] = '<h2 data-type="title">%s</h2>' % mapping[txt]
    return out

def figmap2(slug, cap_zh):
    """Figure captions/alt text preserving all markup; cap_zh keyed by fig id."""
    d = json.load(open('data/books/%s/pages/%s.json' % (BOOK, slug), encoding='utf-8'))
    out = {}
    for b in d['blocks']:
        if b['tag'] != 'div' or 'os-figure' not in b['en']:
            continue
        en = b['en']
        m = re.search(r'id="(fig-\d+)"', en)
        fid = m.group(1) if m else None
        assert fid in cap_zh, (slug, 'missing cap', b['id'], fid)
        z = en.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
        z = re.sub(r'aria-label="Click to enlarge image of ([^"]+)"', r'aria-label="点击放大图片：\1"', z)
        cap = cap_zh[fid] + (' ' + ATTR if ATTR not in cap_zh[fid] else '')
        m2 = re.search(r'(<span class="os-caption">)([\s\S]*?)(</span>)', z)
        assert m2, ('no caption', slug, b['id'])
        z = z[:m2.start(2)] + cap + z[m2.end(2):]
        a = re.sub(r'<[^>]+>', '', cap_zh[fid].replace('"', '')).strip()
        for pat in [r'(data-alt=")[^"]*(")', r'(?<![a-zA-Z-])(alt=")[^"]*(")', r'(aria-label="点击放大图片：)[^"]*(")']:
            z = re.sub(pat, lambda m: m.group(1) + H.escape(a, quote=True) + m.group(2), z, count=1)
        out[b['id']] = z
    return out

def tablemap(slug, cells_zh):
    """Replace td text nodes in order for given block ids."""
    bm = block_map(slug)
    out = {}
    for bid, cells in cells_zh.items():
        en = bm[bid]['en']
        vals = iter(cells)
        out[bid] = re.sub(r'(<td[^>]*>)([\s\S]*?)(</td>)',
                          lambda m: m.group(1) + next(vals) + m.group(3), en)
        assert next(vals, None) is None, (slug, bid, 'extra cells')
    return out

def listmap(slug, lists_zh):
    """Replace li text nodes in order for given block ids."""
    bm = block_map(slug)
    out = {}
    for bid, items in lists_zh.items():
        en = bm[bid]['en']
        vals = iter(items)
        out[bid] = re.sub(r'(<li[^>]*>)([\s\S]*?)(</li>)',
                          lambda m: m.group(1) + next(vals) + m.group(3), en)
        assert next(vals, None) is None, (slug, bid, 'extra lis')
    return out

def pmap(slug, paras):
    """Replace p block contents entirely by translated HTML."""
    bm = block_map(slug)
    out = {}
    for bid, txt in paras.items():
        assert bm[bid]['tag'] in ('p', 'div'), (slug, bid, bm[bid]['tag'])
        out[bid] = ('<p>%s</p>' % txt) if bm[bid]['tag'] == 'p' else ('<div data-type="question-stem">%s</div>' % txt)
    return out
