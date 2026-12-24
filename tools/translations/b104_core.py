# -*- coding: utf-8 -*-
"""B104 concepts-biology translation helpers (preserve OpenStax markup)."""
import json, re, sys
sys.path.insert(0, 'tools/translations')
from b103_core import load, clean, text_nodes, strip_empty_markup, p, p_keep, ul, dl, problem, table, toc_ul

BOOK = 'concepts-biology'

def fix_attrs(zh):
    z = zh.replace('aria-label="View Figure ', 'aria-label="查看图 ')
    z = z.replace('aria-label="View Table ', 'aria-label="查看表 ')
    z = re.sub(r'aria-label="Go to (\d+)"', r'aria-label="前往 \1"', z)
    z = re.sub(r'aria-label="Go to Section ', 'aria-label="前往第 ', z)
    return z

def save(slug, title_zh, blocks_zh):
    path = f'data/books/{BOOK}/pages/{slug}.json'
    d = json.load(open(path))
    ids = [b['id'] for b in d['blocks']]
    missing = set(ids) - set(blocks_zh)
    extra = set(blocks_zh) - set(ids)
    assert not missing and not extra, (slug, 'missing', missing, 'extra', extra)
    if title_zh:
        d['title']['zh'] = title_zh
    for b in d['blocks']:
        z = fix_attrs(blocks_zh[b['id']])
        assert isinstance(z, str) and z.strip(), (slug, b['id'])
        b['zh'] = z
        b['text_zh'] = clean(z)
    d['status'] = 'translated'
    json.dump(d, open(path, 'w'), ensure_ascii=False, indent=2)
    tr = {'title_zh': d['title']['zh'], 'blocks': {b['id']: b['zh'] for b in d['blocks']}}
    import os
    os.makedirs(f'data/translations/{BOOK}', exist_ok=True)
    json.dump(tr, open(f'data/translations/{BOOK}/{slug}.json', 'w'), ensure_ascii=False, indent=2)
    print(f'OK {slug}: {len(ids)} blocks')

def heading(en, zh):
    parts = re.split(r'(<[^>]+>)', en)
    idx = [i for i, x in enumerate(parts) if not x.startswith('<') and x.strip()]
    assert idx, en[:80]
    parts[idx[0]] = zh
    for i in idx[1:]:
        parts[i] = ''
    return ''.join(parts)

def comp_head(en, zh):
    return re.sub(r'(<span class="os-text">)[\s\S]*?(</span>)', lambda m: m.group(1) + zh + m.group(2), en)

def page_head(en, zh):
    return re.sub(r'(<span data-type="" itemprop="" class="os-text">)[\s\S]*?(</span>)', lambda m: m.group(1) + zh + m.group(2), en)

def title_block(slug, num, zh):
    return {f'title-{slug}': f'<h2 data-type="document-title"><span class="os-number">{num}</span> <span class="os-text">{zh}</span></h2>'}

def fig(en, caption_zh, alt_zh=None):
    z = en.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
    m = re.search(r'(<span class="os-caption">)([\s\S]*?)(</span>)', z)
    assert m, en[:120]
    z = z[:m.start(2)] + caption_zh + z[m.end(2):]
    if alt_zh:
        a = alt_zh.replace('"', '&quot;')
        z = re.sub(r'(data-alt=")[^"]*(")', lambda m: m.group(1) + a + m.group(2), z)
        z = re.sub(r'(alt=")[^"]*(")', lambda m: m.group(1) + a + m.group(2), z)
        z = re.sub(r'(aria-label="Click to enlarge image of )[^"]*(")', lambda m: m.group(1) + a + m.group(2), z)
    return z
