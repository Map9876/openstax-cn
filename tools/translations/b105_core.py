# -*- coding: utf-8 -*-
"""B105 concepts-biology translation helpers (preserve OpenStax markup)."""
import json, re, sys, os
sys.path.insert(0, 'tools/translations')
from b104_core import load, clean, text_nodes, strip_empty_markup, p, p_keep, ul, dl, problem, table, toc_ul, fig, heading, comp_head, page_head, title_block, fix_attrs

BOOK = 'concepts-biology'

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
    os.makedirs(f'data/translations/{BOOK}', exist_ok=True)
    json.dump(tr, open(f'data/translations/{BOOK}/{slug}.json', 'w'), ensure_ascii=False, indent=2)
    print(f'OK {slug}: {len(ids)} blocks')

def fig105(en, caption_zh, alt_zh=None):
    z = en.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
    z = re.sub(r'aria-label="View Figure ', 'aria-label="查看图 ', z)
    m = re.search(r'(<span class="os-caption">)([\s\S]*?)(</span>)', z)
    assert m, en[:120]
    z = z[:m.start(2)] + caption_zh + z[m.end(2):]
    if alt_zh:
        a = alt_zh.replace('"', '&quot;')
        z = re.sub(r'(data-alt=")[^"]*(")', lambda m: m.group(1) + a + m.group(2), z)
        z = re.sub(r'(alt=")[^"]*(")', lambda m: m.group(1) + a + m.group(2), z)
        z = re.sub(r'(aria-label="Click to enlarge image of )[^"]*(")', lambda m: m.group(1) + a + m.group(2), z)
    return z

def h_head(en, zh):
    z = re.sub(r'(<span class="os-text">)[\s\S]*?(</span>)', lambda m: m.group(1) + zh + m.group(2), en)
    return z

def q_problem(en, stem, opts=None):
    z = en
    m = re.search(r'(<p\b[^>]*>)([\s\S]*?)(</p>)', z)
    assert m, en[:120]
    inner = m.group(2)
    tn = [x for x in re.split(r'(<[^>]+>)', inner) if not x.startswith('<') and x.strip()]
    if len(tn) > 1 and re.match(r'^Figure\s+\d', tn[0].strip()):
        texts = [stem.replace('@@FIG@@', tn[0].strip().replace('Figure ', '图 '))]
    else:
        texts = [stem]
    z = z[:m.start(2)] + text_nodes(inner, texts) + z[m.end(2):]
    if opts is not None:
        ol = re.search(r'(<ol\b[^>]*>)([\s\S]*?)(</ol>)', z)
        assert ol, en[:120]
        lis = re.findall(r'(<li\b[^>]*>)([\s\S]*?)(</li>)', ol.group(2))
        assert len(lis) == len(opts), (len(lis), len(opts))
        new_ol = ol.group(1) + ''.join(a + text_nodes(b, [t]) + c for (a, b, c), t in zip(lis, opts)) + ol.group(3)
        z = z[:ol.start()] + new_ol + z[ol.end():]
    return z
