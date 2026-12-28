# -*- coding: utf-8 -*-
"""D36-117: Biology for AP® Courses 2e 第 7-10 章 36 页批量翻译。"""
import html as H
import json, os, re, sys
sys.path.insert(0, 'tools/translations')
import d36_114_core as C
import d36_114_patch as P
import d36_114_qa as Q
import d36_117_dict as D
import d36_117_tables as T
import d36_117_manual  # noqa: F401  加载人工精译补充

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

def translate_figure(slug, blk, en):
    """Translate figure caption: curated by caption text, else reuse reviewed 1e caption."""
    m = re.search(r'(<span class="os-caption">)([\s\S]*?)(</span>\s*</figcaption>)', en)
    if not m:
        return None
    cap = clean(m.group(2))
    zh = D.BLOCKS.get('FIG|' + cap)
    if zh:
        z = en[:m.start(2)] + H.escape(zh, quote=False) + en[m.end(2):]
        return re.sub(r'(<span class="os-title-label">)([^<]*)(</span>)',
                      lambda x: x.group(1) + D.STANDARDS_LABELS.get(x.group(2).strip(), '图') + x.group(3), z)
    b1 = BY1.get(slug, {}).get(blk['id'])
    curated = D.CH_CHANGES.get((slug, blk['id']))
    if curated:
        z = en[:m.start(2)] + curated + en[m.end(2):]
        return re.sub(r'(<span class="os-title-label">)([^<]*)(</span>)',
                      lambda x: x.group(1) + D.STANDARDS_LABELS.get(x.group(2).strip(), '图') + x.group(3), z)
    if b1 and 'os-figure' in b1['en']:
        om = re.search(r'(<span class="os-caption">)([\s\S]*?)(</span>\s*</figcaption>)', b1['en'])
        oz = OLDTR.get(slug, {}).get(blk['id'], '')
        zm = re.search(r'(<span class="os-caption">)([\s\S]*?)(</span>\s*</figcaption>)', oz)
        if om and zm and clean(om.group(2)) == cap:
            zh = zm.group(2)
        else:
            return None
    else:
        return None
    z = en[:m.start(2)] + H.escape(zh, quote=False) + en[m.end(2):]
    return re.sub(r'(<span class="os-title-label">)([^<]*)(</span>)',
                  lambda x: x.group(1) + D.STANDARDS_LABELS.get(x.group(2).strip(), '图') + x.group(3), z)


def localize_figure(en):
    """仅替换 os-caption / os-title-label 与图片 alt、aria-label，保留所有其它标记。"""
    m = re.search(r'(<span class="os-caption">)([\s\S]*?)(</span>\s*</figcaption>)', en)
    if not m:
        return None
    cap = re.sub(r'\s+', ' ', re.sub('<[^>]+>', ' ', m.group(2))).strip()
    cap_key = re.sub(r'\s+', '', cap)
    zh = next((v for k, v in D.FIGURES.items() if v and re.sub(r'\s+', '', k) == cap_key), None)
    if not zh:
        return None
    z = en[:m.start(2)] + zh + en[m.end(2):]
    z = re.sub(r'(<span class="os-title-label">)([^<]*)(</span>)',
               lambda x: x.group(1) + D.STANDARDS_LABELS.get(x.group(2).strip(), '图') + x.group(3), z)
    for attr in ('data-alt', 'alt', 'aria-label'):
        z = re.sub(r'(\b' + attr + r'=")([^"]*)(")',
                   lambda x: x.group(1) + H.escape(D.FIGURE_ALTS.get(x.group(2), x.group(2)), quote=True) + x.group(3), z)
    return z

def localize_attrs(en):
    """仅替换英文图片 alt/data-alt/aria-label 属性，保留其余标记。"""
    z = en
    for attr in ('data-alt', 'alt', 'aria-label'):
        z = re.sub(r'(\b' + attr + r'=")([^"]*)(")',
                   lambda x: x.group(1) + H.escape(D.FIGURE_ALTS.get(x.group(2), x.group(2)), quote=True) + x.group(3), z)
    return z

def localize_paragraph(en, mapping):
    """按规范化英文文本匹配段落精译；保留 <p> 开头标签并恢复术语标记。"""
    norm = lambda h: re.sub(r'\s+', '', re.sub(r'\s+([,.;:!?])', r'\1', re.sub(r'\s+', ' ',
                            re.sub('<[^>]+>', ' ', h).replace('\xa0', ' '))).strip())
    raw = norm(en)
    key = next((k for k in mapping if norm(k) == raw), None)
    if key is None:
        return None
    zh = mapping[key]
    open_tag = re.match(r'^\s*(<p\b[^>]*>)', en)
    head = open_tag.group(1) if open_tag else '<p>'
    from d36_117_dict import TERM_ZH
    term_spans = [(p, re.search(r'>([^<]+)</span>', p).group(1))
                  for p in re.split(r'(<[^>]+>)', en)
                  if p.startswith('<span') and 'data-type="term"' in p
                  and re.search(r'>([^<]+)</span>', p)]
    for tag_html, term_en in term_spans:
        v = TERM_ZH.get(term_en.strip().lower())
        if v and v in zh:
            zh = zh.replace(v, tag_html.split('>')[0] + '>' + v + '</span>', 1)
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
        fig = translate_figure(slug, b, b['en'])
        if fig:
            return fig
        fig = localize_figure(b['en'])
        if fig:
            return localize_attrs(fig)
        if 'os-caption' in b['en']:
            cur = D.CH_CHANGES.get(key)
            if cur:
                en = b['en']
                m = re.search(r'(<span class="os-caption">)([\s\S]*?)(</span>\s*</figcaption>)', en)
                if m:
                    return localize_attrs(en[:m.start(2)] + cur + en[m.end(2):])
    if b['tag'] == 'table' and 'ost-reading-discard' in b['en']:
        tab = T.translate_table(b['en'])
        # 仅在所有单元格均已有中文译文时采用逐格精译，否则回退通用引擎
        cells = re.findall(r'<t[dh][^>]*>([\s\S]*?)</t[dh]>', tab)
        plain = [clean(x) for x in cells]
        en_cells = re.findall(r'<t[dh][^>]*>([\s\S]*?)</t[dh]>', b['en'])
        if cells and all(any('\u4e00' <= c <= '\u9fff' for c in z) or not z for z in plain) and len(cells) == len(en_cells):
            return tab
    # 1e 相同英文块直接沿用已审校中文（仅按图号映射更新图号引用）
    b1 = BY1.get(slug, {}).get(b['id'])
    same = (b1 is not None and
            norm(norm_blk(b1['en'], b1['tag'])) == norm(norm_blk(b['en'], b['tag'])))
    if same:
        zhold = OLDTR[slug][b['id']]
        # 仅图号变化的块：按 FIG_NUMS 精确替换
        fmap = D.FIG_NUMS.get(key)
        if fmap:
            for old, new in fmap.items():
                zhold = (zhold.replace('图 ' + old, '图 ' + new)
                         .replace('图' + old, '图' + new)
                         .replace('Figure ' + old, '图 ' + new)
                         .replace('aria-label="观点图 ' + old, 'aria-label="查看图 ' + new)
                         .replace('aria-label="查看图 ' + old, 'aria-label="查看图 ' + new))
        if b['tag'] == 'div' and 'os-figure' in b['en']:
            zhold = re.sub(r'(<figure[^>]*)\s+class="ost-tag-[^"]*"', r'\1', zhold)
        elif b['tag'] == 'table':
            zhold = re.sub(r'(<(?:table|tr|td|th)\b[^>]*) class="ost-tag-[^"]*"', r'\1', zhold)
        return zhold
    # 仅图号变化的正文段落：复用 1e 译文并修正图号
    if b1 is not None and b['tag'] == 'p':
        e2 = re.sub(r'\(?\s*Figure\s+\d+\.\d+\s*\)?', '', norm(norm_blk(b['en'], b['tag'])))
        e1 = re.sub(r'\(?\s*Figure\s+\d+\.\d+\s*\)?', '', norm(norm_blk(b1['en'], b1['tag'])))
        if e2.replace('\xa0', ' ').strip() == e1.replace('\xa0', ' ').strip():
            z1 = OLDTR[slug][b['id']]
            f1 = re.findall(r'图\s*(\d+\.\d+)', z1)
            f2 = re.findall(r'Figure\s+(\d+\.\d+)', norm(b['en']))
            if len(f1) == 1 and len(f2) == 1:
                return z1.replace('图 ' + f1[0], '图 ' + f2[0]).replace('图' + f1[0], '图' + f2[0])
            return z1
    if 'os-figure' in b['en'] and b['tag'] == 'div':
        return localize_attrs(b['en'])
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
