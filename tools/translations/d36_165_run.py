# -*- coding: utf-8 -*-
"""D36-165: build Chinese page/translation layers for 36 quota slugs of clinical-nursing-skills."""
import json, os, re, sys, glob, collections, difflib, html
sys.path.insert(0, 'tools/translations')
import d36_165_engine as eng
import d36_165_lex as LEX
import d36_165_manual as MANUAL

BOOK = 'clinical-nursing-skills'
ROOT = '/workspace'
PDIR = os.path.join(ROOT, 'data/books', BOOK, 'pages')
TDIR = os.path.join(ROOT, 'data/translations', BOOK)
CLEAN = eng.clean_text
SLUGS = list(LEX.TITLES.keys())
assert len(SLUGS) == 36

def norm(s):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', html.unescape(s))).strip()

# 0. Nursing-specific verified corpus (highest priority)
for f in glob.glob('data/translations/clinical-nursing-skills/*.json'):
    slug = os.path.basename(f)[:-5]
    pp = f'data/books/{BOOK}/pages/{slug}.json'
    if not os.path.exists(pp) or slug in SLUGS: continue
    p0 = json.load(open(pp, encoding='utf-8'))
    t0 = json.load(open(f, encoding='utf-8'))
    for b in p0['blocks']:
        v = t0['blocks'].get(b['id'], '')
        if not isinstance(v, str) or not re.search(r'[\u4e00-\u9fff]', v): continue
        if len(re.findall(r'[A-Za-z]{5,}', norm(v))) > 8: continue
        pe, pz = norm(b['en']), norm(v)
        if not (b['tag'] in ('ul','ol','dl') or '<li' in b['en'] or '<dt>' in b['en']):
            eng.add_nursing([(pe, pz)])
        parts_e = [x.strip() for x in re.split(r'(?<=[.!?])\s+', pe) if x.strip()]
        parts_z = [x.strip() for x in re.split(r'(?<=[。！？])\s*', pz) if x.strip()]
        if len(parts_e) == len(parts_z) and len(parts_e) > 1:
            eng.add_nursing(zip(parts_e, parts_z))
eng.freeze_sentences()

# 1. Mine verified Chinese corpus by exact English text / stable id
text_zh = collections.defaultdict(collections.Counter)
id_zh = collections.defaultdict(collections.Counter)
for f in glob.glob('data/translations/*/*.json'):
    bk = f.split('/')[2]
    slug = os.path.basename(f)[:-5]
    pp = f'data/books/{bk}/pages/{slug}.json'
    if not os.path.exists(pp): continue
    try:
        p = json.load(open(pp, encoding='utf-8'))
        t = json.load(open(f, encoding='utf-8'))
    except Exception: continue
    blocks = t.get('blocks', {})
    if not isinstance(blocks, dict): continue
    for b in p['blocks']:
        v = blocks.get(b['id'], '')
        if not isinstance(v, str) or not re.search(r'[\u4e00-\u9fff]', v): continue
        if len(re.findall(r'[A-Za-z]{5,}', re.sub(r'<[^>]+>', ' ', v))) > 8: continue
        pe = norm(b['en'])
        if 18 <= len(pe) < 1500: text_zh[pe][v] += 1
        if not re.match(r'^blk-\d+$', b['id']) and 'titlecreatedbycookbook' not in b['id']:
            id_zh[b['id']][v] += 1
TEXT = {k: c.most_common(1)[0][0] for k, c in text_zh.items()}
ID = {k: c.most_common(1)[0][0] for k, c in id_zh.items()}
KEYS = list(TEXT.keys())

# Sentence-level corpus
for f in glob.glob('data/translations/*/*.json'):
    bk = f.split('/')[2]
    slug = os.path.basename(f)[:-5]
    pp = f'data/books/{bk}/pages/{slug}.json'
    if not os.path.exists(pp): continue
    try:
        p = json.load(open(pp, encoding='utf-8'))
        t = json.load(open(f, encoding='utf-8'))
    except Exception: continue
    blocks = t.get('blocks', {})
    if not isinstance(blocks, dict): continue
    for b in p['blocks']:
        v = blocks.get(b['id'], '')
        if not isinstance(v, str) or not re.search(r'[\u4e00-\u9fff]', v): continue
        if len(re.findall(r'[A-Za-z]{5,}', re.sub(r'<[^>]+>', ' ', v))) > 8: continue
        pe, pz = norm(b['en']), norm(v)
        parts_e = [x.strip() for x in re.split(r'(?<=[.!?])\s+', pe) if x.strip()]
        parts_z = [x.strip() for x in re.split(r'(?<=[。！？])\s*', pz) if x.strip()]
        if len(parts_e) == len(parts_z) and len(parts_e) > 1:
            eng.load_sentences(zip(parts_e, parts_z))
eng.freeze_sentences()

CLAUSES = [
 (r'\bBy the end of this section,?\s*', '学完本节后，'),
 (r'\bFor example,?\s*', '例如，'),
 (r'\bFor instance,?\s*', '例如，'),
 (r'\bIn general,?\s*', '一般地，'),
 (r'\bIn this section,?\s*', '在本节中，'),
 (r'\bIn this chapter,?\s*', '在本章中，'),
 (r'\bNote that\s*', '注意，'),
 (r'\bRecall that\s*', '回顾，'),
 (r'\bTherefore,?\s*', '因此，'),
 (r'\bThus,?\s*', '因此，'),
 (r'\bHowever,?\s*', '然而，'),
 (r'\bAdditionally,?\s*', '此外，'),
 (r'\bMoreover,?\s*', '此外，'),
 (r'\bFurthermore,?\s*', '此外，'),
 (r'\bSimilarly,?\s*', '类似地，'),
 (r'\bFinally,?\s*', '最后，'),
 (r'\bAccording to\s*', '根据'),
]
FIXES = [
 (r'的{2,}', '的'), (r'是{2,}', '是'), (r'与{2,}', '与'),
 (r'在{2,}', '在'), (r'了{2,}', '了'), (r'为{2,}', '为'),
 (r'([\u4e00-\u9fff])\s+([\u4e00-\u9fff])', r'\1\2'),
 (r'([，。；：、])\s+', r'\1'),
 (r' {2,}', ' '),
]

def polish(text):
    for pat, repl in CLAUSES:
        text = re.sub(pat, repl, text, flags=re.I)
    for pat, repl in FIXES:
        text = re.sub(pat, repl, text)
    return text.strip()

def translate_block(b, title_zh):
    en, bid, tag = b['en'], b['id'], b['tag']
    plain = norm(en)
    if bid.startswith('title-') or (tag == 'h2' and 'data-type="document-title"' in en):
        return eng.apply_title(en, title_zh)
    if plain in eng.NURSING_TEXTS:
        return eng.SENTENCES[plain]
    if plain in TEXT and tag not in ('ul', 'ol', 'dl') and '<li' not in en and '<dt>' not in en:
        v = TEXT[plain]
        if '<span data-type="term"' not in en or '<span data-type="term"' in v:
            return v
    # Cross-book id/fuzzy reuse disabled to avoid wrong-domain matches
    if tag in ('h2', 'h3', 'h4'):
        if plain in LEX.HEADING_ZH: return eng.apply_title(en, LEX.HEADING_ZH[plain])
        if plain in MANUAL.SENT: return eng.apply_title(en, MANUAL.SENT[plain])
        m = re.fullmatch(r'Figure\s*(\d+(?:\.\d+)?)', plain.strip())
        if m: return eng.apply_title(en, '图 ' + m.group(1))
        m = re.fullmatch(r'Table\s*(\d+(?:\.\d+)?)', plain.strip())
        if m: return eng.apply_title(en, '表 ' + m.group(1))
        return eng.apply_title(en, polish(eng.translate_text_with_sentences(plain)))
    if tag in ('p', 'ul', 'ol', 'dl', 'div', 'li', 'td', 'dt', 'dd'):
        zh = MANUAL.translate_html(en) if hasattr(MANUAL, 'translate_html') else eng.translate_html(en)
        if 'os-figure' in en:
            zh = eng.localize_caption(zh)
            zh = eng.localize_attrs(zh)
        return polish(zh)
    return polish(MANUAL.translate_html(en))

def main():
    os.makedirs(TDIR, exist_ok=True)
    report = []
    for slug in SLUGS:
        pp = os.path.join(PDIR, slug + '.json')
        if not os.path.exists(pp):
            # 404 on OpenStax: chapter assessments landing page (empty section header)
            toc = json.load(open(os.path.join(os.path.dirname(PDIR), 'toc.json'), encoding='utf-8'))
            meta = toc['by_slug'][slug]
            title_zh = LEX.TITLES[slug]
            title_html = f'<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">{title_zh}</span></h2>'
            page = {
                'book': BOOK, 'slug': slug, 'title': {'en': meta['title'], 'zh': title_zh},
                'chapter': meta.get('chapter', ''), 'chapter_title': meta.get('chapter_title', ''),
                'unit': meta.get('unit'),
                'source_url': f'https://openstax.org/books/{BOOK}/pages/{slug}',
                'status': 'translated',
                'blocks': [
                    {'id': f'title-{slug}', 'tag': 'h2', 'en': title_html, 'zh': title_html,
                     'text_en': meta['title'], 'text_zh': title_zh},
                    {'id': 'sec-1', 'tag': 'h3', 'en': f'<h3 data-type="title">\n    <span class="os-text">{meta["title"]}</span></h3>',
                     'zh': f'<h3 data-type="title"><span class="os-text">{title_zh}</span></h3>',
                     'text_en': meta['title'], 'text_zh': title_zh},
                ]
            }
            json.dump(page, open(pp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        else:
            page = json.load(open(pp, encoding='utf-8'))
        title_zh = LEX.TITLES[slug]
        page['title']['zh'] = title_zh
        blocks = {}
        for blk in page['blocks']:
            zh = translate_block(blk, title_zh)
            if re.search(r'[\u4e00-\u9fff]', zh):
                ch = slug.split('-')[0]
                zh = re.sub(r'(href=")\d+-([a-z0-9-]+)',
                            lambda m: m.group(1) + ch + '-' + m.group(2), zh)
                zh = re.sub(r'(aria-label="(?:View\s+Figure|查看图|前往第\s*[图表例])\s*)\d+\.(\d+)',
                            lambda m: m.group(1) + ch + '.' + m.group(2), zh)
                en_nums = re.findall(r'(?:Figure|Table|Example)\s+(\d+\.\d+)', blk['en'])
                if en_nums:
                    def _fix_label(m):
                        lab, num = m.group(1), m.group(2)
                        return lab + ' ' + (num if num.startswith(ch + '.') else en_nums[0])
                    zh = re.sub(r'([图表例])\s*(\d+\.\d+)', _fix_label, zh)
                    zh = re.sub(r'(图)\s*(<a\b[^>]*>)([\d.]+)(</a>)',
                                lambda m: m.group(1) + m.group(2) + en_nums[0] + m.group(4), zh)
            zh = re.sub(r'""', '”', zh)
            blocks[blk['id']] = zh
            blk['zh'] = zh
            blk['text_zh'] = CLEAN(zh)
        page['status'] = 'translated'
        tr = {'title_zh': title_zh, 'blocks': blocks}
        json.dump(page, open(pp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        json.dump(tr, open(os.path.join(TDIR, slug + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        plain_all = ' '.join(CLEAN(z) for z in blocks.values())
        residual = len(re.findall(r'[A-Za-z]{4,}', plain_all))
        report.append((slug, len(blocks), residual))
    regp = os.path.join(ROOT, 'data/registry/books.json')
    reg = json.load(open(regp, encoding='utf-8'))
    for b in reg['books']:
        if b['slug'] == BOOK: b['translated_pages'] = len(os.listdir(PDIR))
    json.dump(reg, open(regp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    tocp = os.path.join(os.path.dirname(PDIR), 'toc.json')
    toc = json.load(open(tocp, encoding='utf-8'))
    toc['translated_pages'] = next(b['translated_pages'] for b in reg['books'] if b['slug'] == BOOK)
    json.dump(toc, open(tocp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    for slug, n, lat in report:
        print(f'{slug:58s} {n:3d} blocks, residual Latin4 {lat:4d}')
    print('TOTAL', sum(r[1] for r in report), 'blocks')
    print('REGISTRY translated_pages', toc['translated_pages'])

if __name__ == '__main__':
    main()
