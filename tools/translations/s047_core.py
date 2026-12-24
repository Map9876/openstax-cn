# -*- coding: utf-8 -*-
"""S047 introduction-computer-science batch translation helpers."""
import json, re, sys, html as H
sys.path.insert(0, 'tools/translations')
from s046_core import finish_one, nodes, set_nodes, audit2

BOOK = 'introduction-computer-science'

def zhfile(slug):
    return 'data/books/%s/pages/%s.json' % (BOOK, slug)

def save2(slug, title_zh, blocks_zh):
    p = zhfile(slug)
    d = json.load(open(p, encoding='utf-8'))
    ids = [b['id'] for b in d['blocks']]
    missing = set(ids) - set(blocks_zh); extra = set(blocks_zh) - set(ids)
    assert not missing and not extra, (slug, 'missing', missing, 'extra', extra)
    if title_zh: d['title']['zh'] = title_zh
    for b in d['blocks']:
        z = blocks_zh[b['id']]
        assert isinstance(z, str) and z.strip(), (slug, b['id'])
        b['zh'] = finish_one(z)
        b['text_zh'] = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', b['zh'])).strip()
    d['status'] = 'translated'
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=2)
    trd = {'title_zh': d['title']['zh'], 'blocks': {b['id']: b['zh'] for b in d['blocks']}}
    with open('data/translations/%s/%s.json' % (BOOK, slug), 'w', encoding='utf-8') as f:
        json.dump(trd, f, ensure_ascii=False, indent=2)
    print('OK %s: %d blocks' % (slug, len(ids)))
    audit2(slug)

def figmap(slug, cap_zh=None, alt_zh=None):
    d = json.load(open(zhfile(slug), encoding='utf-8'))
    out = {}
    for b in d['blocks']:
        if b['tag'] != 'div' or 'os-figure' not in b['en']: continue
        en = b['en']
        m = re.search(r'id="(fig-\d+)"', en)
        fid = m.group(1) if m else None
        z = en.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
        z = re.sub(r'aria-label="View Figure ([^"]+)"', r'aria-label="查看图 \1"', z)
        z = re.sub(r'aria-label="Click to enlarge image of ([^"]+)"', r'aria-label="点击放大图片：\1"', z)
        cap = (cap_zh or {}).get(fid) or (cap_zh or {}).get(b['id'])
        if cap:
            m2 = re.search(r'(<span class="os-caption">)([\s\S]*?)(</span>)', z)
            assert m2, ('no caption', slug, b['id'])
            z = z[:m2.start(2)] + cap + z[m2.end(2):]
        alt = (alt_zh or {}).get(fid) or (alt_zh or {}).get(b['id'])
        if alt:
            e = H.escape(alt, quote=True)
            z = re.sub(r'(data-alt=")[^"]*(")', lambda m: m.group(1) + e + m.group(2), z, count=1)
            z = re.sub(r'(?<![a-zA-Z-])(alt=")[^"]*(")', lambda m: m.group(1) + e + m.group(2), z, count=1)
            z = re.sub(r'(aria-label="点击放大图片：)[^"]*(")', lambda m: m.group(1) + e + m.group(2), z, count=1)
        elif cap:
            a = re.sub(r'<[^>]+>', '', cap.split('（来源')[0]).strip().replace('"', '')
            z = re.sub(r'(data-alt=")[^"]*(")', lambda m: m.group(1) + a + m.group(2), z, count=1)
            z = re.sub(r'(?<![a-zA-Z-])(alt=")[^"]*(")', lambda m: m.group(1) + a + m.group(2), z, count=1)
            z = re.sub(r'(aria-label="点击放大图片：)[^"]*(")', lambda m: m.group(1) + a + m.group(2), z, count=1)
        out[b['id']] = z
    return out

def title_block(slug, title_zh):
    d = json.load(open(zhfile(slug), encoding='utf-8'))
    en = next(b['en'] for b in d['blocks'] if b['id'] == 'title-' + slug)
    m = re.search(r'(<span class="os-text">)([^<]*)(</span>)', en)
    return en[:m.start(2)] + title_zh + en[m.end(2):]
