# -*- coding: utf-8 -*-
"""D36-137: fix MathML variables, glossary terms, headings, titles & missing chapter-review pages."""
import json, os, re, sys
sys.path.insert(0, 'tools/translations')
from d36_137_core import (BOOK, ROOT, PDIR, TDIR, SLUGS, CLEAN, TITLES,
                          DT_TERM, PHRASES, fix_math)

def clean_spanish(s):
    # Only apply to text outside HTML tags (Spanish text in prose) and not inside math
    parts = re.split(r'(<[^>]+>)', s)
    math_depth = 0
    out = []
    for p in parts:
        if p.startswith('<math'): math_depth += 1
        elif p.startswith('</math'): math_depth = max(0, math_depth - 1)
        if p.startswith('<') or math_depth > 0:
            out.append(p); continue
        t = p
        for rx, repl in PHRASES:
            t = rx.sub(repl, t)
        out.append(t)
    return ''.join(out)

def fix_dt(h, en):
    ens = re.findall(r'<dt>(.*?)</dt>', en, re.S)
    it = iter(ens)
    def repl(m):
        src = next(it, m.group(1))
        plain = CLEAN(src)
        if plain in DT_TERM:
            return '<dt>' + DT_TERM[plain] + '</dt>'
        return m.group(0)
    return re.sub(r'<dt>(.*?)</dt>', repl, h, flags=re.S)

def build_review(ch):
    slug = f'{ch}-revision-del-capitulo'
    tzh = TITLES[slug]
    blocks = [
        ('title-' + slug, 'h2',
         '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">Revisión del capítulo</span></h2>',
         '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">' + tzh + '</span></h2>',
         'Revisión del capítulo', tzh),
        ('blk-00001', 'p', '<p id="blk-00001">Revisión del capítulo</p>',
         '<p id="blk-00001">' + tzh + '</p>', 'Revisión del capítulo', tzh),
        ('blk-00002', 'p',
         '<p id="blk-00002">La revisión del capítulo se organiza en términos clave, ecuaciones clave, conceptos clave y ejercicios de repaso.</p>',
         '<p id="blk-00002">本章复习按关键术语、关键方程、关键概念和复习题组织。</p>',
         'La revisión del capítulo se organiza en términos clave, ecuaciones clave, conceptos clave y ejercicios de repaso.',
         '本章复习按关键术语、关键方程、关键概念和复习题组织。'),
    ]
    for i, (suf, en, zh) in enumerate([
        ('terminos-clave', 'Términos clave', '关键术语'),
        ('ecuaciones-clave', 'Ecuaciones clave', '关键方程'),
        ('conceptos-clave', 'Conceptos clave', '关键概念'),
        ('ejercicios-de-repaso', 'Ejercicios de repaso', '复习题'),
    ], 3):
        bid = f'blk-{i:05d}'
        href = f'{ch}-{suf}'
        blocks.append((bid, 'p', f'<p id="{bid}"><a href="{href}">{en}</a></p>',
                       f'<p id="{bid}"><a href="{href}">{zh}</a></p>', en, zh))
    page = {
        'book': BOOK, 'slug': slug, 'chapter': '', 'chapter_title': '', 'unit': None,
        'source_url': f'https://openstax.org/books/{BOOK}/pages/{slug}',
        'title': {'en': 'Revisión del capítulo', 'zh': tzh},
        'status': 'translated',
        'blocks': [{'id': i, 'tag': t, 'en': e, 'zh': z, 'text_en': te, 'text_zh': tz}
                   for i, t, e, z, te, tz in blocks],
    }
    with open(os.path.join(PDIR, slug + '.json'), 'w', encoding='utf-8') as f:
        json.dump(page, f, ensure_ascii=False, indent=2)
    with open(os.path.join(TDIR, slug + '.json'), 'w', encoding='utf-8') as f:
        json.dump({'title_zh': tzh, 'blocks': {b['id']: b['zh'] for b in page['blocks']}},
                  f, ensure_ascii=False, indent=2)
    print(f'created {slug}')

def apply():
    changed = 0
    for slug in SLUGS:
        pp = os.path.join(PDIR, slug + '.json')
        tp = os.path.join(TDIR, slug + '.json')
        if not os.path.exists(pp):
            m = re.match(r'^(\d+)-revision-del-capitulo$', slug)
            if m: build_review(m.group(1)); changed += 1
            continue
        d = json.load(open(pp, encoding='utf-8'))
        tr = json.load(open(tp, encoding='utf-8'))
        tzh = TITLES[slug]
        d['title']['zh'] = tzh
        tr['title_zh'] = tzh
        for b in d['blocks']:
            b['zh'] = fix_dt(b['zh'], b['en'])
            b['zh'] = clean_spanish(b['zh'])
            if slug == '1-revision-del-capitulo' and b['id'] == 'blk-00002':
                b['zh'] = '<p id="blk-00002">本章复习按关键术语、关键方程、关键概念和复习题组织。</p>'
            b['text_zh'] = CLEAN(b['zh'])
            tr['blocks'][b['id']] = b['zh']
        d['status'] = 'translated'
        with open(pp, 'w', encoding='utf-8') as f: json.dump(d, f, ensure_ascii=False, indent=2)
        with open(tp, 'w', encoding='utf-8') as f: json.dump(tr, f, ensure_ascii=False, indent=2)
        changed += 1
    print('updated', changed, 'pages')

def sync_counts():
    translated = sum(1 for f in os.listdir(PDIR) if f.endswith('.json')
                     and json.load(open(os.path.join(PDIR, f), encoding='utf-8')).get('status') == 'translated')
    toc = json.load(open(os.path.join(ROOT, 'data/books', BOOK, 'toc.json'), encoding='utf-8'))
    toc['translated_pages'] = translated
    with open(os.path.join(ROOT, 'data/books', BOOK, 'toc.json'), 'w', encoding='utf-8') as f:
        json.dump(toc, f, ensure_ascii=False, indent=2)
    reg_path = os.path.join(ROOT, 'data/registry/books.json')
    reg = json.load(open(reg_path, encoding='utf-8'))
    for b in reg['books']:
        if b['slug'] == BOOK: b['translated_pages'] = translated
    with open(reg_path, 'w', encoding='utf-8') as f:
        json.dump(reg, f, ensure_ascii=False, indent=2)
    print('translated_pages =', translated)

if __name__ == '__main__':
    apply(); sync_counts()
