# -*- coding: utf-8 -*-
"""S052 introduction-computer-science batch translation helpers."""
import json, re, sys, html as H
sys.path.insert(0, 'tools/translations')
from s047_core import save2, title_block, nodes, audit2
from s046_core import finish_one, set_nodes
from s051_core import run, defs, qmap

BOOK = 'introduction-computer-science'
ATTR = '（来源：Copyright Rice University, OpenStax，CC BY-NC-SA 4.0 许可）'

def zhfile(slug):
    return 'data/books/%s/pages/%s.json' % (BOOK, slug)

def block_map(slug):
    return {b['id']: b for b in json.load(open(zhfile(slug), encoding='utf-8'))['blocks']}

def figmap(slug, cap_zh, alt_zh=None):
    """Translate figure captions & alt text, preserving all markup."""
    d = json.load(open(zhfile(slug), encoding='utf-8'))
    out = {}
    for b in d['blocks']:
        if b['tag'] != 'div' or 'os-figure' not in b['en']: continue
        en = b['en']
        m = re.search(r'id="(fig-\d+)"', en)
        fid = m.group(1) if m else None
        assert fid in cap_zh, (slug, 'missing cap', b['id'], fid)
        z = en.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
        z = re.sub(r'aria-label="Click to enlarge image of ([^"]+)"', r'aria-label="点击放大图片：\1"', z)
        cap = cap_zh[fid] + ' ' + ATTR
        m2 = re.search(r'(<span class="os-caption">)([\s\S]*?)(</span>)', z)
        assert m2, ('no caption', slug, b['id'])
        z = z[:m2.start(2)] + cap + z[m2.end(2):]
        alt = (alt_zh or {}).get(fid)
        if alt:
            e = H.escape(alt, quote=True)
            for pat in [r'(data-alt=")[^"]*(")', r'(?<![a-zA-Z-])(alt=")[^"]*(")', r'(aria-label="点击放大图片：)[^"]*(")']:
                z = re.sub(pat, lambda m: m.group(1) + e + m.group(2), z, count=1)
        else:
            a = re.sub(r'<[^>]+>', '', cap_zh[fid].replace('"', ''))
            for pat in [r'(data-alt=")[^"]*(")', r'(?<![a-zA-Z-])(alt=")[^"]*(")', r'(aria-label="点击放大图片：)[^"]*(")']:
                z = re.sub(pat, lambda m: m.group(1) + H.escape(a, quote=True) + m.group(2), z, count=1)
        out[b['id']] = z
    return out

def simple(slug, title_zh, mapping, h3=None):
    """Full explicit block-id -> zh mapping."""
    Z = dict(mapping)
    Z['title-' + slug] = title_block(slug, title_zh)
    if h3:
        Z['blk-00001'] = '<h3 data-type="title"><span class="os-text">%s</span></h3>' % h3
    save2(slug, title_zh, Z)
