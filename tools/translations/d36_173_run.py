# -*- coding: utf-8 -*-
"""D36-173: build Chinese page + translation layers for 36 clinical-nursing-skills slugs."""
import json, os, re, sys, html
sys.path.insert(0, 'tools/translations')
import d36_173_engine as eng
import d36_173_titles as T
import d36_173_terms as G
import d36_173_manual as MAN

BOOK = 'clinical-nursing-skills'
ROOT = '/workspace'
PDIR = os.path.join(ROOT, 'data/books', BOOK, 'pages')
TDIR = os.path.join(ROOT, 'data/translations', BOOK)
SLUGS = list(T.TITLES.keys())
assert len(SLUGS) == 36

TERM = {}
for k, v in G.TERMS.items():
    TERM[k.strip().lower()] = v
for k, v in eng.TERM.items():
    if k not in TERM:
        TERM[k] = v
for k, v in eng.PHRASE.items():
    if k not in TERM and isinstance(v, str) and re.search(r'[\u4e00-\u9fff]', v):
        TERM[k] = v

def norm(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()

def translate_plain(text):
    s = eng.translate_plain(text)
    s = re.sub(r'([\u4e00-\u9fff])\s+([\u4e00-\u9fff])', r'\1\2', s)
    s = re.sub(r'([，。；：、])\s+', r'\1', s)
    s = re.sub(r'：:+', '：', s)
    s = re.sub(r' {2,}', ' ', s)
    for ch in '的是与在为了':
        s = re.sub(ch + r'{2,}', ch, s)
    return s.strip()

def translate_html(en):
    protected = []
    def stash(m):
        protected.append(m.group(0))
        return f'\x01{len(protected)-1}\x02'
    s0 = eng.PROTECT.sub(stash, en)
    out = []
    for seg in re.split(r'(<[^>]+>)', s0):
        if seg.startswith('<') or seg.startswith('\x01') or not re.search(r'[A-Za-z]{2,}', seg):
            out.append(seg)
        else:
            out.append(translate_plain(seg))
    s = ''.join(out)
    for k, v in T.LABELS.items():
        s = s.replace('<span class="os-title-label">' + k + '</span>', '<span class="os-title-label">' + v + '</span>')
    s = re.sub(r'\x01(\d+)\x02', lambda m: protected[int(m.group(1))] if int(m.group(1)) < len(protected) else '', s)
    return s

ANSWER_LABELS = {
 'a': 'A', 'b': 'B', 'c': 'C', 'd': 'D', 'e': 'E', 'f': 'F',
}

def build_dl(en):
    dts = list(re.finditer(r'<dt>([\s\S]*?)</dt>', en))
    dds = list(re.finditer(r'<dd\b[^>]*>([\s\S]*?)</dd>', en))
    if len(dts) != len(dds):
        return None
    out, last = [], 0
    for dt, dd in zip(dts, dds):
        out.append(en[last:dt.start()])
        key = norm(dt.group(1)).strip().lower()
        zh_t = TERM.get(key) or translate_plain(norm(dt.group(1)))
        if isinstance(zh_t, tuple): zh_t = zh_t[0]
        zh_d = translate_html(dd.group(1)) if re.search(r'<(?:em|a|math|strong)\b', dd.group(1)) else translate_plain(dd.group(1))
        out.append('<dt>' + zh_t + '</dt><dd>' + zh_d + '</dd>')
        last = dd.end()
    out.append(en[last:])
    zh = ''.join(out).replace('""', '”')
    return zh if re.search(r'[\u4e00-\u9fff]', zh) else None

def fix_term_spans(en, zh):
    en_spans = list(re.finditer(r'(<span[^>]*data-type="term"[^>]*>)([\s\S]*?)(</span>)', en))
    zh_spans = list(re.finditer(r'(<span[^>]*data-type="term"[^>]*>)([\s\S]*?)(</span>)', zh))
    if not en_spans or len(en_spans) != len(zh_spans):
        return zh
    out, last = [], 0
    for em, zm in zip(en_spans, zh_spans):
        key = norm(em.group(2)).strip().lower()
        pair = TERM.get(key)
        if pair:
            val = pair if isinstance(pair, str) else pair[0]
            out.append(zh[last:zm.start(2)])
            out.append(val)
            last = zm.end(2)
        else:
            out.append(zh[last:zm.end()])
            last = zm.end()
    out.append(zh[last:])
    return ''.join(out)

def apply_title(zh, title_zh):
    if not title_zh:
        return zh
    for cls in ('os-text', 'os-title-label', 'os-term', 'os-subtitle', 'os-subtitle-label'):
        pat = r'(<span[^>]*\b' + cls + r'\b[^>]*>).*?(</span>)'
        if re.search(pat, zh, re.S):
            return re.sub(pat, lambda m: m.group(1) + html.escape(title_zh) + m.group(2), zh, count=1, flags=re.S)
    return re.sub(r'(<h[234][^>]*>).*?(</h[234])',
                  lambda m: m.group(1) + html.escape(title_zh) + m.group(2), zh, count=1, flags=re.S)

def translate_block(b, title_zh, slug):
    en, bid, tag = b['en'], b['id'], b['tag']
    plain = norm(en)
    if bid.startswith('title-') or (tag == 'h2' and 'data-type="document-title"' in en):
        if 'data-rex-keep="true"' in en and bid.startswith('title-'):
            m = re.search(r'<span class="os-number">([\d.]+)</span>', en)
            if m:
                return apply_title(en, m.group(1) + ' ' + title_zh.split(' ', 1)[-1])
        return apply_title(en, title_zh)
    if tag == 'dl' and '<dt>' in en:
        v = build_dl(en)
        if v:
            return v
    if tag in ('h2', 'h3', 'h4'):
        if plain in T.HEADINGS:
            return apply_title(en, T.HEADINGS[plain])
        label = re.search(r'<span class="os-(?:title|subtitle)-label">([\s\S]*?)</span>', en)
        if label:
            lab = norm(label.group(1))
            if lab in T.LABELS:
                return re.sub(r'(<span class="os-(?:title|subtitle)-label">)[\s\S]*?(</span>)',
                              lambda m: m.group(1) + T.LABELS[lab] + m.group(2), en, count=1)
        if plain.lower() in TERM:
            pair = TERM[plain.lower()]
            return apply_title(en, pair if isinstance(pair, str) else pair[0])
        m = re.fullmatch(r'(Figure|Table)\s*(\d+(?:\.\d+)?)', plain.strip())
        if m:
            return apply_title(en, ('图 ' if m.group(1) == 'Figure' else '表 ') + m.group(2))
        return apply_title(en, translate_plain(plain))
    if slug.endswith('-references') and tag == 'p':
        return translate_ref_para(en)
    if tag == 'table':
        return MAN.translate_table(en, translate_plain)
    if bid in MAN.PARAS and slug in MAN.PARAS[bid]:
        return MAN.PARAS[bid][slug]
    if bid == 'list-00001' and tag in ('ul', 'ol'):
        def do_li(m):
            txt = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', m.group(1)))).strip().lower()
            zh = MAN.OBJECTIVES.get(txt)
            return m.group(0).replace(m.group(1), zh, 1) if zh else m.group(0)
        return re.sub(r'<li[^>]*>([\s\S]*?)</li>', do_li, en)
    zh = translate_html(en)
    if '<span data-type="term"' in en:
        zh = fix_term_spans(en, zh)
    if 'os-figure' in en or '<figcaption' in en:
        zh = eng.localize_caption(zh)
        zh = eng.localize_attrs(zh)
    elif re.search(r'\b(?:data-alt|alt|aria-label)="[^"]*[A-Za-z]{3,}', zh):
        zh = eng.localize_attrs(zh)
    for k, v in T.LABELS.items():
        s = '<span class="os-title-label">' + k + '</span>'
        if s in zh:
            zh = zh.replace(s, '<span class="os-title-label">' + v + '</span>')
    return zh

def translate_ref_para(en):
    # References: preserve author names, year, URLs; translate italicized titles
    def tr_em(m):
        return m.group(1) + translate_plain(html.unescape(m.group(2))) + m.group(3)
    s = re.sub(r'(<em\b[^>]*>)([\s\S]*?)(</em>)', tr_em, en)
    return s

def main():
    os.makedirs(TDIR, exist_ok=True)
    report = []
    for slug in SLUGS:
        pp = os.path.join(PDIR, slug + '.json')
        if not os.path.exists(pp):
            # sub-book-tree container pages (e.g. <ch>-assessments) mirror previous chapters
            ch = slug.split('-')[0]
            page = {
                'book': BOOK, 'slug': slug,
                'title': {'en': 'Assessments', 'zh': T.TITLES[slug]},
                'chapter': '', 'chapter_title': '', 'unit': '',
                'source_url': f'https://openstax.org/books/{BOOK}/pages/{slug}',
                'status': 'translated',
                'blocks': [
                    {'id': 'title-' + slug, 'tag': 'h2',
                     'en': '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">Assessments</span></h2>',
                     'zh': '', 'text_en': 'Assessments', 'text_zh': ''},
                    {'id': 'sec-1', 'tag': 'h3',
                     'en': '<h3 data-type="title">\n    <span class="os-text">Assessments</span></h3>',
                     'zh': '', 'text_en': 'Assessments', 'text_zh': ''},
                ],
            }
        else:
            page = json.load(open(pp, encoding='utf-8'))
        title_zh = T.TITLES[slug]
        page['title']['zh'] = title_zh
        blocks = {}
        for blk in page['blocks']:
            zh = translate_block(blk, title_zh, slug)
            zh = zh.replace('=""', '="\x00"').replace('""', '”').replace('="\x00"', '=""')
            blocks[blk['id']] = zh
            blk['zh'] = zh
            blk['text_zh'] = eng.clean_text(zh)
        page['status'] = 'translated'
        tr = {'title_zh': title_zh, 'blocks': blocks}
        json.dump(page, open(pp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        json.dump(tr, open(os.path.join(TDIR, slug + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        plain_all = ' '.join(eng.clean_text(z) for z in blocks.values())
        residual = len(re.findall(r'[A-Za-z]{4,}', plain_all))
        report.append((slug, len(blocks), residual))
    print('TOTAL', sum(r[1] for r in report), 'blocks')
    for slug, n, lat in report:
        print(f'{slug:58s} {n:3d} blocks, residual Latin4 {lat:4d}')

if __name__ == '__main__':
    main()
