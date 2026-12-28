# -*- coding: utf-8 -*-
"""D36-122: Biology for AP® Courses 2e 第 23.6–26 章 36 页批量翻译。"""
import html as H
import json, os, re, sys
sys.path.insert(0, 'tools/translations')
import d36_122_manual as M
import d36_122_sp as SP
import d36_118_tables as T

B1 = 'biology-ap-courses'
B2 = 'biology-ap-courses-2e'
SLUGS = [l.strip() for l in open('/tmp/d36_122_slugs.txt') if l.strip()]
REG = json.load(open('data/registry/books.json'))
TOC = json.load(open(f'data/books/{B2}/toc.json'))
TITLES = {s: json.load(open(f'data/translations/{B1}/{s}.json'))['title_zh'] for s in SLUGS}
TITLES['23-science-practice-challenge-questions'] = '科学实践挑战题'
TITLES['25-science-practice-challenge-questions'] = '科学实践挑战题'

clean = lambda h: re.sub(r'\s+', ' ', re.sub('<[^>]+>', ' ', h).replace('\xa0', ' ')).strip()
norm = lambda h: re.sub(r'\s+', ' ', h.replace('\xa0', ' ')).strip()

# 1e 同 slug 与全局译文池、2e 已译译文池
byid1, bytext1, pool2 = {}, {}, {}
cap1, cap2, alt_pool, para_pool = {}, {}, {}, {}
for book in [B1, B2]:
    for f in sorted(os.listdir(f'data/books/{book}/pages')):
        if not f.endswith('.json'): continue
        s = f[:-5]
        tp = f'data/translations/{book}/{s}.json'
        if not os.path.exists(tp): continue
        d = json.load(open(f'data/books/{book}/pages/{f}'))
        tr = json.load(open(tp))['blocks']
        capd = cap1 if book == B1 else cap2
        for b in d['blocks']:
            k = norm(b['text_en'])
            z = tr.get(b['id'], '')
            if k and z:
                bytext1.setdefault(k, z)
                if book == B2: pool2.setdefault(k, z)
                else: byid1.setdefault((s, b['id']), z)
            m = re.search(r'<span class="os-caption">([\s\S]*?)</span>', b['en'])
            zm = re.search(r'<span class="os-caption">([\s\S]*?)</span>', z)
            if m and zm: capd.setdefault(norm(m.group(1)), zm.group(1))
            for am in re.finditer(r'(?:data-alt|alt)="([^"]*)"', b['en']):
                a = H.unescape(am.group(1)).strip()
                if len(a) > 40:
                    az = re.search(r'(?:data-alt|alt)="([^"]*)"', z)
                    if az: alt_pool.setdefault(a, az.group(1))
            ep = re.findall(r'<p\b[^>]*>([\s\S]*?)</p>', b['en'])
            zp = re.findall(r'<p\b[^>]*>([\s\S]*?)</p>', z)
            if len(ep) == len(zp):
                for e, zz in zip(ep, zp):
                    kk = clean(H.unescape(e))
                    if kk: para_pool.setdefault(kk, zz)
caps = {**cap2, **cap1}
LABELS = {'Figure': '图', 'Table': '表'}
TD_LABELS = {'Big Idea': '大观念', 'Topic': '主题', 'Learning Objective': '学习目标',
             'Essential Knowledge': '必备知识', 'Science Practice': '科学实践'}

def localize_attrs(h):
    for attr in ('data-alt', 'alt', 'aria-label'):
        h = re.sub(r'(\b' + attr + r'=")([^"]*)(")',
                   lambda m: m.group(1) + H.escape(
                       M.SP_ALT_ZH.get(H.unescape(m.group(2)).strip()) or
                       alt_pool.get(H.unescape(m.group(2)).strip()) or m.group(2), quote=True) + m.group(3), h)
    return re.sub(r'(<span class="os-title-label">)(Figure|Table)(</span>)',
                  lambda m: m.group(1) + LABELS[m.group(2)] + m.group(3), h)

def translate_para_text(k):
    for prefix, zh in SP.PARAS.items():
        if k.startswith(prefix): return zh
    return para_pool.get(k)

def translate_problem(en):
    z = localize_attrs(en)
    def tr_p(m):
        full = m.group(0)
        k = clean(H.unescape(m.group(1)))
        zh = translate_para_text(k)
        if zh:
            om = re.match(r'^(<p\b[^>]*>)', full)
            zm = re.match(r'^(<p\b[^>]*>)', zh)
            return om.group(1) + zh[zm.end():] if (om and zm) else zh
        return full
    z = re.sub(r'<p\b[^>]*>([\s\S]*?)</p>', tr_p, z)
    for e, zh in SP.CELL_ZH.items():
        z = z.replace('>' + e + '<', '>' + zh + '<')
    return z

def translate_table(en, key):
    if key in M.MANUAL_TABLES:
        vals = iter(M.MANUAL_TABLES[key])
        def repl(m):
            inner = m.group(1)
            plain = clean(inner)
            if plain in TD_LABELS:
                return m.group(0).replace(inner, TD_LABELS[plain], 1)
            if plain:
                return m.group(0).replace(inner, next(vals), 1)
            return m.group(0)
        return re.sub(r'<td\b[^>]*>([\s\S]*?)</td>', repl, en)
    return T.translate_table(en)

def translate_block(b, slug):
    key = (slug, b['id'])
    if key in M.BLOCKS: return M.BLOCKS[key]
    if b['tag'] == 'div' and 'os-problem-container' in b['en']:
        return translate_problem(b['en'])
    k = norm(b['text_en'])
    z = pool2.get(k) or byid1.get(key) or bytext1.get(k)
    if z and '.xhtml' in z and b['tag'] == 'p':
        hrefs = re.findall(r'href="([^"]*)"', b['en'])
        zhrefs = re.findall(r'href="([^"]*)"', z)
        if len(hrefs) == len(zhrefs):
            for old, new in zip(zhrefs, hrefs):
                z = z.replace('href="' + old + '"', 'href="' + new + '"')
    if not z and b['tag'] == 'div' and 'os-figure' in b['en']:
        m = re.search(r'<span class="os-caption">([\s\S]*?)</span>', b['en'])
        if m:
            z = caps.get(norm(m.group(1)))
            if z: return localize_attrs(b['en'][:m.start(1)] + z + b['en'][m.end(1):])
    if not z and b['tag'] == 'table' and 'ost-reading-discard' in b['en']:
        return translate_table(b['en'], key)
    if not z and b['tag'] == 'div' and 'os-problem-container' in b['en']:
        return translate_problem(b['en'])
    if not z: raise RuntimeError('no translation for ' + str(key))
    if b['tag'] == 'div' and 'os-figure' in b['en'] and z == b['en']:
        return localize_attrs(z)
    if b['tag'] == 'ul' and 'os-chapter-objectives' in b['en']:
        hrefs = re.findall(r'<a class="os-chapter-objective" href="([^"]*)"', b['en'])
        zhrefs = re.findall(r'<a class="os-chapter-objective" href="([^"]*)"', z)
        if len(hrefs) == len(zhrefs):
            for old, new in zip(zhrefs, hrefs):
                z = z.replace('href="' + old + '"', 'href="' + new + '"')
    return z

def run():
    os.makedirs(f'data/translations/{B2}', exist_ok=True)
    total = 0
    for slug in SLUGS:
        pp = f'data/books/{B2}/pages/{slug}.json'
        tp = f'data/translations/{B2}/{slug}.json'
        d = json.load(open(pp))
        tz = TITLES[slug]
        d['title']['zh'] = tz
        tr = {'title_zh': tz, 'blocks': {}}
        for b in d['blocks']:
            zh = translate_block(b, slug)
            if not zh or not zh.strip(): raise RuntimeError('empty zh ' + slug + '/' + b['id'])
            b['zh'] = zh
            b['text_zh'] = clean(zh)
            tr['blocks'][b['id']] = zh
        d['status'] = 'translated'
        with open(pp, 'w') as f: json.dump(d, f, ensure_ascii=False, indent=2)
        with open(tp, 'w') as f: json.dump(tr, f, ensure_ascii=False, indent=2)
        total += len(d['blocks'])
        print(f'✓ {slug}: {len(d["blocks"])} blocks -> {tz}')
    print('TOTAL', total, 'blocks across', len(SLUGS), 'pages')
    pages_dir = f'data/books/{B2}/pages'
    translated = sum(1 for f in os.listdir(pages_dir) if f.endswith('.json')
                     and json.load(open(os.path.join(pages_dir, f))).get('status') == 'translated')
    TOC['translated_pages'] = translated
    for b in REG['books']:
        if b['slug'] == B2: b['translated_pages'] = translated
    with open(f'data/books/{B2}/toc.json', 'w') as f: json.dump(TOC, f, ensure_ascii=False, indent=2)
    with open('data/registry/books.json', 'w') as f: json.dump(REG, f, ensure_ascii=False, indent=2)
    print('translated_pages=', translated)

if __name__ == '__main__': run()
