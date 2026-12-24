# -*- coding: utf-8 -*-
"""S059 introduction-computer-science batch translation helpers (question pages)."""
import sys, re, json
sys.path.insert(0, 'tools/translations')
from s057_core import run2, pmap_full, block_map, hmap, figmap3, listmap_full
from s047_core import save2

BOOK = 'introduction-computer-science'

def qpage(slug, title_zh, h3_zh, items):
    bm = block_map(slug)
    Z = {}
    t = bm['title-' + slug]['en']
    m = re.search(r'(<span class="os-text">)([^<]*)(</span>)', t)
    Z['title-' + slug] = t[:m.start(2)] + title_zh + t[m.end(2):]
    h = bm['blk-00001']['en']
    m = re.search(r'(<span class="os-text">)([^<]*)(</span>)', h)
    Z['blk-00001'] = h[:m.start(2)] + h3_zh + h[m.end(2):]
    ids = [b['id'] for b in bm.values() if b['id'].startswith('blk-') and b['id'] != 'blk-00001']
    assert len(ids) == len(items), (slug, len(ids), len(items))
    for bid, zh in zip(ids, items):
        Z[bid] = '<div data-type="question-stem">%s</div>' % zh
    run2(slug, title_zh, Z)

def olmap(slug, maps):
    """Replace <div data-type="answer-content"> inner text for specified ol blocks."""
    bm = block_map(slug)
    Z = {}
    for bid, answers in maps.items():
        en = bm[bid]['en']
        vals = iter(answers)
        def repl(m):
            try: return m.group(1) + next(vals) + m.group(3)
            except StopIteration: return m.group(0)
        Z[bid] = re.sub(r'(<div data-type="answer-content">)([\s\S]*?)(</div>)', repl, en)
        assert next(vals, None) is None, (slug, bid, 'extra answers')
    return Z

def hmap2(slug, mapping):
    """Translate h2/h3/h4 heading blocks including bare-text <h3>/<h4> title blocks."""
    bm = block_map(slug)
    out = {}
    for bid, b in bm.items():
        if b['tag'] not in ('h2', 'h3', 'h4'):
            continue
        txt = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', b['en'])).strip()
        mnum = re.search(r'<span class="os-number">([^<]+)</span>', b['en'])
        key = txt[len(mnum.group(1)):].strip() if (mnum and txt.startswith(mnum.group(1))) else txt
        zh = mapping.get(key) or mapping.get(txt)
        if not zh:
            continue
        if 'class="os-text"' in b['en'] or 'class="os-subtitle-label"' in b['en']:
            z = re.sub(r'(<span[^>]*class="os-(?:text|subtitle-label)"[^>]*>)[^<]*(</span>)',
                       lambda m: m.group(1) + zh + m.group(2), b['en'], count=1)
        else:
            z = re.sub(r'(<h[234][^>]*>)[^<]*(</h[234]>)',
                       lambda m: m.group(1) + zh + m.group(2), b['en'], count=1)
        out[bid] = z
    return out

def fig_cap(slug, caps, alt=None):
    """Figure caption/alt translator preserving all markup; captions include attribution as needed."""
    import json, html as H, re
    d = json.load(open('data/books/%s/pages/%s.json' % (BOOK, slug), encoding='utf-8'))
    out = {}
    for b in d['blocks']:
        if b['tag'] != 'div' or 'os-figure' not in b['en']:
            continue
        en = b['en']
        m = re.search(r'id="(fig-\d+)"', en)
        fid = m.group(1) if m else None
        assert fid in caps, (slug, 'missing cap', b['id'], fid)
        z = en.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
        z = re.sub(r'aria-label="Click to enlarge image of [^"]+"', 'aria-label="点击放大图片"', z)
        z = re.sub(r'aria-label="View Figure [^"]+"', 'aria-label="查看图"', z)
        cap = caps[fid]
        if '（来源：' not in cap and '（经' not in cap:
            cap += '（来源：Copyright Rice University, OpenStax，CC BY-NC-SA 4.0 许可）'
        m2 = re.search(r'(<span class="os-caption">)([\s\S]*?)(</span>)', z)
        assert m2, ('no caption', slug, b['id'])
        z = z[:m2.start(2)] + cap + z[m2.end(2):]
        a = (alt or {}).get(fid) or re.sub(r'<[^>]+>', '', cap.split('（')[0]).strip().replace('"', '')
        ea = H.escape(a, quote=True)
        for pat in [r'(data-alt=")[^"]*(")', r'(?<![a-zA-Z-])(alt=")[^"]*(")']:
            z = re.sub(pat, lambda m: m.group(1) + ea + m.group(2), z, count=1)
        z = z.replace('aria-label="点击放大图片"', 'aria-label="点击放大图片：' + ea + '"')
        out[b['id']] = z
    return out

def tablemap2(slug, cells_zh, headers_zh=None):
    """Replace th and td text nodes in order for given table block ids (preserving <br> markup)."""
    bm = block_map(slug)
    out = {}
    for bid, cells in cells_zh.items():
        en = bm[bid]['en']
        vals = iter(cells)
        z = re.sub(r'(<t[dh]\b[^>]*>)([\s\S]*?)(</t[dh]>)',
                   lambda m: m.group(1) + next(vals) + m.group(3), en)
        assert next(vals, None) is None, (slug, bid, 'extra cells')
        out[bid] = z
    return out
