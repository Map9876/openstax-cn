# -*- coding: utf-8 -*-
"""S034 introduction-behavioral-neuroscience batch translation helpers."""
import json, re, sys, html as H

BOOK = 'introduction-behavioral-neuroscience'
sys.path.insert(0, 'tools/translations')
from fig_helpers import localize_fig

def clean(h):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h)).strip()

def load(slug):
    return json.load(open(f'data/books/{BOOK}/pages/{slug}.json'))

def save(slug, title_zh, blocks_zh):
    p = f'data/books/{BOOK}/pages/{slug}.json'
    d = json.load(open(p))
    ids = [b['id'] for b in d['blocks']]
    missing = set(ids) - set(blocks_zh)
    extra = set(blocks_zh) - set(ids)
    assert not missing and not extra, (slug, 'missing', missing, 'extra', extra)
    if title_zh:
        d['title']['zh'] = title_zh
    for b in d['blocks']:
        z = blocks_zh[b['id']]
        assert isinstance(z, str) and z.strip(), (slug, b['id'])
        b['zh'] = z
        b['text_zh'] = clean(z)
    d['status'] = 'translated'
    with open(p, 'w') as f:
        json.dump(d, f, ensure_ascii=False, indent=2)
    tr = {'title_zh': d['title']['zh'], 'blocks': {b['id']: b['zh'] for b in d['blocks']}}
    with open(f'data/translations/{BOOK}/{slug}.json', 'w') as f:
        json.dump(tr, f, ensure_ascii=False, indent=2)
    print(f'OK {slug}: {len(ids)} blocks')

def tr(en, pairs):
    """仅替换标签之间的文本节点，保留全部 HTML 标记。"""
    parts = re.split(r'(<[^>]+>)', en)
    for i, p in enumerate(parts):
        if p.startswith('<') or not p.strip():
            continue
        for a, b in pairs:
            if a in p:
                p = p.replace(a, b)
        parts[i] = p
    return ''.join(parts)

def fig(en, title_zh=None, cap_pairs=None, alt_zh=None):
    """Localize a figure title/caption/alt while retaining all links and markup."""
    z = en.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
    z = re.sub(r'aria-label="View Figure ([^"]+)"', r'aria-label="查看图 \1"', z)
    z = re.sub(r'aria-label="Click to enlarge image of ([^"]+)"', r'aria-label="点击放大图片：\1"', z)
    z = re.sub(r'aria-label="Go to ([^"]+)"', r'aria-label="前往 \1"', z)
    if title_zh:
        m = re.search(r'(<span class="os-title"[^>]*>)([\s\S]*?)(</span>)', z)
        if m:
            z = z[:m.start(2)] + title_zh + z[m.end(2):]
    if cap_pairs:
        m = re.search(r'(<span class="os-caption">)([\s\S]*?)(</span>)', z)
        if m:
            cap = m.group(2)
            for a, b in cap_pairs:
                cap = cap.replace(a, b)
            z = z[:m.start(2)] + cap + z[m.end(2):]
    if alt_zh:
        e = H.escape(alt_zh, quote=True)
        z = re.sub(r'(data-alt=")[^"]*(")', lambda m: m.group(1) + e + m.group(2), z, count=1)
        z = re.sub(r'(alt=")[^"]*(")', lambda m: m.group(1) + e + m.group(2), z, count=1)
        z = re.sub(r'(aria-label="点击放大图片：)[^"]*(")', lambda m: m.group(1) + e + m.group(2), z, count=1)
    return z

def auto_figs(d, title_map, cap_map=None, alt_map=None):
    cap_map = cap_map or {}
    alt_map = alt_map or {}
    return {
        b['id']: fig(b['en'], title_map.get(b['id']), cap_map.get(b['id']), alt_map.get(b['id']))
        for b in d['blocks'] if b['tag'] == 'div' and 'os-figure' in b['en']
    }

def fix_punct(s):
    parts = re.split(r'(<[^>]+>)', s)
    for i, p in enumerate(parts):
        if p.startswith('<'):
            continue
        p = re.sub(r'(?<=[\u4e00-\u9fff])\s*,\s*', '，', p)
        p = re.sub(r'(?<=[\u4e00-\u9fff])\s*\.\s*(?=$|[\s"<])', '。', p)
        parts[i] = p
    s = ''.join(parts)
    s = re.sub(r'(</(?:a|span|em|strong)>)\s*\.\s*(?=[\u4e00-\u9fff（<])', r'\1。', s)
    s = re.sub(r'(</(?:a|span|em|strong)>)\s*,\s*(?=[\u4e00-\u9fff（<])', r'\1，', s)
    return s

def finish(z):
    out = {}
    for k, v in z.items():
        v = fix_punct(v)
        v = re.sub(r'(>)(Figure |Table |Chapter )([0-9.]+)([^<]*)(<)',
                   lambda m: '>' + {'Figure ': '图 ', 'Table ': '表 ', 'Chapter ': '第 '}[m.group(2)]
                   + m.group(3) + (' 章' if m.group(2) == 'Chapter ' else '') + m.group(4) + '<', v)
        v = v.replace('aria-label="查看图 ', 'aria-label="查看图 ')
        v = v.replace('aria-label="Go to ', 'aria-label="前往 ')
        v = v.replace('aria-label="View Figure ', 'aria-label="查看图 ')
        v = v.replace('aria-label="Click to enlarge image of ', 'aria-label="点击放大图片：')
        v = v.replace('</a>).', '</a>）。').replace('</a>),', '</a>），').replace('</a>);', '</a>）；')
        v = v.replace('</span>.', '</span>。').replace('</span>,', '</span>，')
        v = v.replace('</em>,', '</em>，').replace('</em>.', '</em>。')
        v = v.replace('</strong>,', '</strong>，').replace('</strong>.', '</strong>。')
        v = re.sub(r'(?<=[\u4e00-\u9fff])\s*,\s*(?=or |and )', '，', v)
        v = re.sub(r'\s+or\s+(?=<span)', ' 或 ', v)
        v = re.sub(r'(?<=[\u4e00-\u9fff]), or ', '，或 ', v)
        v = re.sub(r'(?<=[\u4e00-\u9fff])\s*\.\s*(?=<)', '。', v)
        v = re.sub(r'\s*,\s*(?=<(?:span|a|em|strong))', '，', v)
        v = re.sub(r'(?<=[\u4e00-\u9fff])\s*,\s*(?=[\u4e00-\u9fff])', '，', v)
        v = re.sub(r'(?<=[\u4e00-\u9fff])\s*\.\s*(?=[\u4e00-\u9fff<（])', '。', v)
        v = re.sub(r' +', ' ', v).strip()
        out[k] = v
    return out

def audit(slug, min_words=4):
    d = json.load(open(f'data/translations/{BOOK}/{slug}.json'))
    bad = []
    for k, v in d['blocks'].items():
        txt = re.sub(r'<[^>]+>', ' ', v)
        words = re.findall(r'[A-Za-z]{4,}', txt)
        if len(words) >= min_words:
            bad.append((k, words[:12]))
    print(f'AUDIT {slug}: {len(bad)} block(s) with English')
    for k, w in bad:
        print('  ', k, w)
