# -*- coding: utf-8 -*-
"""D36-118: Biology for AP® Courses 2e 第 10-14 章 36 页批量翻译。"""
import html as H
import json, os, re, sys
sys.path.insert(0, 'tools/translations')
import d36_114_core as C
import d36_114_patch as P
import d36_114_qa as Q
import d36_118_dict as D
import d36_118_tables as T

E = C.E
B2 = 'biology-ap-courses-2e'
B1 = 'biology-ap-courses'
SLUGS = [l.strip() for l in open('/tmp/relay/slugs.txt') if l.strip()]
REG = json.load(open('data/registry/books.json'))
TOC = json.load(open(f'data/books/{B2}/toc.json'))

# 复用 1e 已审校的节标题
for p in json.load(open(f'data/books/{B1}/toc.json'))['pages']:
    if not re.match(r'^\d+\.\d+\s', p['title']):
        continue
    d = json.load(open(f'data/books/{B1}/pages/{p["slug"]}.json'))
    en = re.search(r'class="os-text"[^>]*>([^<]+)</span>', d['blocks'][0]['en'])
    zh = re.search(r'class="os-text"[^>]*>([^<]+)</span>', d['blocks'][0]['zh'])
    if en and zh:
        k = re.sub(r'^\d+\.\d+\s*', '', en.group(1).replace('\xa0', ' ').strip())
        v = re.sub(r'^\d+\.\d+\s*', '', zh.group(1).strip())
        if not re.search(r'[A-Za-z]{4}', v):
            D.SECTION_ZH[k] = v

BY1, OLDTR = {}, {}
CAPTION_ZH = json.load(open('/tmp/relay/caption_zh.json'))
for slug in SLUGS:
    if os.path.exists(f'data/books/{B1}/pages/{slug}.json'):
        BY1[slug] = {x['id']: x for x in json.load(open(f'data/books/{B1}/pages/{slug}.json'))['blocks']}
        if os.path.exists(f'data/translations/{B1}/{slug}.json'):
            OLDTR[slug] = json.load(open(f'data/translations/{B1}/{slug}.json'))['blocks']

clean = E.clean
norm = lambda h: re.sub(r'\s+', ' ', h.replace('\xa0', ' ')).strip()
norm_blk = lambda h, t: (re.sub(r'(<(?:table|tr|td|th)\b[^>]*) class="ost-tag-[^"]*"', r'\1', h)
                         if t == 'table' else
                         (re.sub(r'<figure([^>]*)>', lambda m: '<figure' + re.sub(r'\s+class="[^"]*"', '', m.group(1)) + '>',
                                 h, count=1) if t == 'div' and 'os-figure' in h else h))

def cap_of(en):
    m = re.search(r'(<span class="os-caption">)([\s\S]*?)(</span>\s*</figcaption>)', en)
    return m, (clean(m.group(2)) if m else None)

def localize_attrs(en):
    z = en
    for attr in ('data-alt', 'alt', 'aria-label'):
        z = re.sub(r'(\b' + attr + r'=")([^"]*)(")',
                   lambda x: x.group(1) + H.escape(D.FIGURE_ALTS.get(x.group(2), x.group(2)), quote=True) + x.group(3), z)
    z = re.sub(r'(<span class="os-title-label">)([^<]*)(</span>)',
               lambda x: x.group(1) + D.STANDARDS_LABELS.get(x.group(2).strip(), '图') + x.group(3), z)
    return z

def localize_paragraph(en, mapping):
    n = lambda h: re.sub(r'\s+', '', re.sub(r'\s+([,.;:!?])', r'\1', re.sub(r'\s+', ' ',
                        re.sub('<[^>]+>', ' ', h).replace('\xa0', ' '))).strip())
    raw = n(en)
    key = next((k for k in mapping if n(k) == raw), None)
    if key is None:
        return None
    zh = mapping[key]
    open_tag = re.match(r'^\s*(<p\b[^>]*>)', en)
    head = open_tag.group(1) if open_tag else '<p>'
    return head + zh + '</p>'

def translate_block(b, slug, tz):
    key = (slug, b['id'])
    if key in D.BLOCKS:
        return D.BLOCKS[key]
    if b['tag'] == 'p':
        para = localize_paragraph(b['en'], D.PARAS)
        if para:
            return para
    if b['tag'] == 'div' and 'os-figure' in b['en']:
        m, cap = cap_of(b['en'])
        if m:
            zh = D.CH_CHANGES.get(key)
            if zh:
                return localize_attrs(b['en'][:m.start(2)] + zh + b['en'][m.end(2):])
            if cap in CAPTION_ZH:
                return localize_attrs(b['en'][:m.start(2)] + CAPTION_ZH[cap] + b['en'][m.end(2):])
            b1 = BY1.get(slug, {}).get(b['id'])
            if b1:
                m1, cap1 = cap_of(b1['en'])
                z1 = OLDTR.get(slug, {}).get(b['id'], '')
                zm = re.search(r"(<span class=\"os-caption\">)([\s\S]*?)(</span>\s*</figcaption>)", z1)
                if m1 and zm and cap1 == cap and clean(m1.group(2)) == cap:
                    return localize_attrs(b['en'][:m.start(2)] + zm.group(2) + b['en'][m.end(2):])
            for c, v in D.FIGURE_ALTS.items():
                if clean(c) == cap:
                    return localize_attrs(b['en'][:m.start(2)] + H.escape(v, quote=False) + b['en'][m.end(2):])
        return localize_attrs(b['en'])
    if b['tag'] == 'table' and 'ost-reading-discard' in b['en']:
        return T.translate_table(b['en'])
    b1 = BY1.get(slug, {}).get(b['id'])
    if b1 and norm(norm_blk(b1['en'], b1['tag'])) == norm(norm_blk(b['en'], b['tag'])):
        zhold = OLDTR[slug][b['id']]
        if b['tag'] == 'div' and 'os-problem-container' in b['en']:
            zhold = re.sub(r'图\s*(\d+\.\d+)', lambda m: '图 ' + D.FIG_NUMS.get(key, {}).get(m.group(1), m.group(1)), zhold)
        if b['tag'] == 'div' and 'os-figure' in b['en']:
            zhold = re.sub(r'(<figure[^>]*)\s+class="ost-tag-[^"]*"', r'\1', zhold)
        elif b['tag'] == 'table':
            zhold = re.sub(r'(<(?:table|tr|td|th)\b[^>]*) class="ost-tag-[^"]*"', r'\1', zhold)
        return zhold
    if b1 is not None and b['tag'] == 'p':
        strip = lambda h: re.sub(r'(<span class="os-number">)\d+\.\d+(</span>)', r'\1\2',
                        re.sub(r'\(?\s*Figure\s+\d+\.\d+\s*\)?', '', norm(norm_blk(h, b['tag']))))
        e2, e1 = strip(b['en']), strip(b1['en'])
        if e2.replace('\xa0', ' ').strip() == e1.replace('\xa0', ' ').strip():
            z1 = OLDTR[slug][b['id']]
            o1 = re.findall(r'<span class="os-number">(\d+\.\d+)</span>', b1['en'])
            o2 = re.findall(r'<span class="os-number">(\d+\.\d+)</span>', b['en'])
            for old, new in zip(o1, o2):
                if old != new:
                    z1 = z1.replace('<span class="os-number">' + old + '</span>',
                                    '<span class="os-number">' + new + '</span>')
                    z1 = z1.replace('图 ' + old, '图 ' + new).replace('图' + old, '图' + new)
            return z1
    if b['tag'] == 'p':
        para = localize_paragraph(b['en'], D.PARAS)
        if para:
            return para
    return P.post(Q.apply(E.translate_block(b, tz)))

def run(write=True):
    os.makedirs(f'data/translations/{B2}', exist_ok=True)
    total = 0
    for slug in SLUGS:
        pp = f'data/books/{B2}/pages/{slug}.json'
        tp = f'data/translations/{B2}/{slug}.json'
        d = json.load(open(pp))
        tz = D.TITLES[slug]
        d['title']['zh'] = tz
        tr = {'title_zh': tz, 'blocks': {}}
        for b in d['blocks']:
            zh = translate_block(b, slug, tz)
            if not zh or not zh.strip():
                raise RuntimeError(f'empty zh for {slug}/{b["id"]}')
            b['zh'] = zh
            b['text_zh'] = clean(zh)
            tr['blocks'][b['id']] = zh
        if write:
            d['status'] = 'translated'
            json.dump(d, open(pp, 'w'), ensure_ascii=False, indent=2)
            json.dump(tr, open(tp, 'w'), ensure_ascii=False, indent=2)
        total += len(d['blocks'])
        print(f'{"✓" if write else "·"} {slug}: {len(d["blocks"])} blocks -> {tz}')
    print('TOTAL', total, 'blocks across', len(SLUGS), 'pages')
    pages_dir = f'data/books/{B2}/pages'
    translated = sum(1 for f in os.listdir(pages_dir) if f.endswith('.json')
                     and json.load(open(os.path.join(pages_dir, f))).get('status') == 'translated')
    TOC['translated_pages'] = translated
    for b in REG['books']:
        if b['slug'] == B2:
            b['translated_pages'] = translated
    if write:
        json.dump(TOC, open(f'data/books/{B2}/toc.json', 'w'), ensure_ascii=False, indent=2)
        json.dump(REG, open('data/registry/books.json', 'w'), ensure_ascii=False, indent=2)
    print('translated_pages=', translated)

if __name__ == '__main__':
    run('--check' not in sys.argv)
