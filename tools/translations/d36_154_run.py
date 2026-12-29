# -*- coding: utf-8 -*-
"""D36-154: build Chinese page/translation layers for 36 quota slugs of calculus-volume-3."""
import json, os, re, sys
sys.path.insert(0, 'tools/translations')
import d36_154_engine as eng
import d36_154_lex as LEX
import d36_154_polish as polish_mod

BOOK = 'calculus-volume-3'
ROOT = '/workspace'
PDIR = os.path.join(ROOT, 'data/books', BOOK, 'pages')
TDIR = os.path.join(ROOT, 'data/translations', BOOK)
CLEAN = eng.clean_text

SLUGS = [
 '6-key-terms', '6-key-equations', '6-key-concepts', '6-review-exercises',
 '7-introduction', '7-1-second-order-linear-equations', '7-2-nonhomogeneous-linear-equations',
 '7-3-applications', '7-4-series-solutions-of-differential-equations', '7-chapter-review',
 '7-key-terms', '7-key-equations', '7-key-concepts', '7-review-exercises',
 'a-table-of-integrals', 'b-table-of-derivatives', 'c-review-of-pre-calculus', 'answer-key',
 'chapter-1', 'chapter-2', 'chapter-3', 'chapter-4', 'chapter-5', 'chapter-6', 'chapter-7',
 'index', 'preface', '1-introduction', '1-1-parametric-equations', '1-2-calculus-of-parametric-curves',
 '1-3-polar-coordinates', '1-4-area-and-arc-length-in-polar-coordinates', '1-5-conic-sections',
 '1-chapter-review', '1-key-terms', '1-key-equations',
]

GENERATED = {
 '7-chapter-review': {
  'title': {'en': 'Chapter Review', 'zh': '章节复习'},
  'blocks': {
   'title-7-chapter-review': '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">章节复习</span></h2>',
   'blk-00001': '<h2 data-type="document-title"><span class="os-text">章节复习</span></h2>',
   'blk-00002': ('<ul class="os-chapter-objectives">'
     '<li class="os-chapter-objective"><a class="os-chapter-objective" href="7-key-terms" data-page-slug="7-key-terms"><span class="os-text">关键术语</span></a></li>'
     '<li class="os-chapter-objective"><a class="os-chapter-objective" href="7-key-equations" data-page-slug="7-key-equations"><span class="os-text">关键方程</span></a></li>'
     '<li class="os-chapter-objective"><a class="os-chapter-objective" href="7-key-concepts" data-page-slug="7-key-concepts"><span class="os-text">关键概念</span></a></li>'
     '<li class="os-chapter-objective"><a class="os-chapter-objective" href="7-review-exercises" data-page-slug="7-review-exercises"><span class="os-text">复习习题</span></a></li>'
     '</ul>'),
  },
 },
 'answer-key': {
  'title': {'en': 'Answer Key', 'zh': '答案'},
  'blocks': {
   'title-answer-key': '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">答案</span></h2>',
   'blk-00001': '<p>各章习题的答案见每章配套的解答手册。</p>',
  },
 },
}

# A handful of exact/section headings benefit from manual standard terminology
HEADING_EXACT = dict(LEX.HEADING_ZH)

def translate_block(b, slug):
    en = b['en']
    bid = b['id']
    title_zh = LEX.TITLES[slug]
    plain = CLEAN(en)
    if bid.startswith('title-') or (b['tag'] == 'h2' and 'data-type="document-title"' in en):
        return eng.apply_title(en, title_zh)
    if b['tag'] in ('h2', 'h3', 'h4'):
        if plain in HEADING_EXACT:
            return eng.apply_title(en, HEADING_EXACT[plain])
        if plain in LEX.DT_TERM:
            return eng.apply_title(en, LEX.DT_TERM[plain])
        m = re.fullmatch(r'(?:Chapter\s+)?(\d+)', plain)
        if m: return eng.apply_title(en, '第 ' + m.group(1) + ' 章')
        m = re.fullmatch(r'Section\s+(\d+\.\d+)\s+Exercises', plain)
        if m: return eng.apply_title(en, f'第 {m.group(1)} 节 习题')
        m = re.fullmatch(r'Checkpoint\s*(\d+\.\d+)?', plain.strip())
        if m: return eng.apply_title(en, '检查点' + (' ' + m.group(1) if m.group(1) else ''))
        m = re.fullmatch(r'Example\s*(\d+\.\d+)?', plain.strip())
        if m: return eng.apply_title(en, '例' + (' ' + m.group(1) if m.group(1) else ''))
        m = re.fullmatch(r'Theorem\s*(\d+\.\d+)?', plain.strip())
        if m: return eng.apply_title(en, '定理' + (' ' + m.group(1) if m.group(1) else ''))
        m = re.fullmatch(r'Definition\s*(\d+\.\d+)?', plain.strip())
        if m: return eng.apply_title(en, '定义' + (' ' + m.group(1) if m.group(1) else ''))
        m = re.fullmatch(r'Figure\s*(\d+\.\d+)?', plain.strip())
        if m: return eng.apply_title(en, '图' + (' ' + m.group(1) if m.group(1) else ''))
    if b['tag'] == 'dt':
        dt = eng.translate_dt(en)
        return dt if dt else eng.translate_html(en)
    if b['tag'] == 'div' and 'os-figure' in en:
        zh = en
        for cap in re.findall(r'<span class="os-caption">([\s\S]*?)</span>', en):
            zcap = polish_mod.polish(eng.translate_html(cap))
            zh = zh.replace('<span class="os-caption">' + cap + '</span>',
                            '<span class="os-caption">' + zcap + '</span>', 1)
        for attr in ('data-alt', 'alt', 'aria-label'):
            def repl_attr(m):
                val = m.group(2)
                if val.startswith('Click to enlarge image of '):
                    return m.group(1) + '点击放大图像：' + polish_mod.polish(eng.translate_html(val[len('Click to enlarge image of '):])) + '"'
                return m.group(1) + polish_mod.polish(eng.translate_html(val)) + '"'
            zh = re.sub(r'(\b' + attr + r'=")([^"]*)"', repl_attr, zh)
        return zh
    return polish_mod.polish(eng.translate_html(en))

def write_generated(slug, g):
    title_zh = g['title']['zh']
    blocks = {}
    out_blocks = []
    for bid, zh in g['blocks'].items():
        tag = 'ul' if bid.endswith('00002') and slug == '7-chapter-review' else ('p' if bid == 'blk-00001' and slug == 'answer-key' else 'h2')
        blocks[bid] = zh
        out_blocks.append({'id': bid, 'tag': tag, 'en': zh, 'zh': zh, 'text_en': CLEAN(zh), 'text_zh': CLEAN(zh)})
    page = {
        'book': BOOK, 'slug': slug,
        'title': {'en': g['title']['en'], 'zh': title_zh},
        'chapter': '', 'chapter_title': '', 'unit': None,
        'source_url': f'https://openstax.org/books/{BOOK}/pages/{slug}',
        'status': 'translated', 'blocks': out_blocks,
    }
    json.dump(page, open(os.path.join(PDIR, slug + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    json.dump({'title_zh': title_zh, 'blocks': blocks}, open(os.path.join(TDIR, slug + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    return (slug, len(blocks), 0, 0)

def main():
    os.makedirs(TDIR, exist_ok=True)
    report = []
    for slug in SLUGS:
        if slug in GENERATED:
            report.append(write_generated(slug, GENERATED[slug]))
            continue
        pp = os.path.join(PDIR, slug + '.json')
        page = json.load(open(pp, encoding='utf-8'))
        title_zh = LEX.TITLES[slug]
        page['title']['zh'] = title_zh
        blocks = {}
        en_words = 0
        for blk in page['blocks']:
            zh = translate_block(blk, slug)
            zh = polish_mod.polish(zh)
            zh = zh.replace('”', '。').replace('""', '。')
            zh = re.sub(r'\.(?=[\u4e00-\u9fff]|$)', '。', zh)
            zh = re.sub(r',(?=[\u4e00-\u9fff]|$)', '，', zh)
            blocks[blk['id']] = zh
            blk['zh'] = zh
            blk['text_zh'] = CLEAN(zh)
            en_words += len(re.findall(r'[A-Za-z]{3,}', CLEAN(blk['en'])))
        page['status'] = 'translated'
        tr = {'title_zh': title_zh, 'blocks': blocks}
        json.dump(page, open(pp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        json.dump(tr, open(os.path.join(TDIR, slug + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        zh_words = sum(len(re.findall(r'[A-Za-z]{3,}', CLEAN(zh))) for zh in blocks.values())
        report.append((slug, len(blocks), en_words, zh_words))
    # update registry / toc counts
    regp = os.path.join(ROOT, 'data/registry/books.json')
    reg = json.load(open(regp, encoding='utf-8'))
    for b in reg['books']:
        if b['slug'] == BOOK:
            b['translated_pages'] = len(SLUGS)
    json.dump(reg, open(regp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    tocp = os.path.join(os.path.dirname(PDIR), 'toc.json')
    toc = json.load(open(tocp, encoding='utf-8'))
    toc['translated_pages'] = len(SLUGS)
    json.dump(toc, open(tocp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    for slug, n, ew, zw in report:
        print(f'{slug}: {n} blocks, residual Latin {ew} -> {zw}')
    print('TOTAL', sum(r[1] for r in report), 'blocks', sum(r[2] for r in report), '->', sum(r[3] for r in report))

if __name__ == '__main__':
    main()
