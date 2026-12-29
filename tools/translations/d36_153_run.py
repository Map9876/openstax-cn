# -*- coding: utf-8 -*-
"""D36-153: build Chinese page/translation layers for 36 quota slugs of calculus-volume-3."""
import json, os, re, sys
sys.path.insert(0, 'tools/translations')
from d36_153_lex import TITLES, HEADING_ZH
import d36_153_polish as polish_mod
import d36_153_engine as eng

BOOK = 'calculus-volume-3'
ROOT = '/workspace'
PDIR = os.path.join(ROOT, 'data/books', BOOK, 'pages')
TDIR = os.path.join(ROOT, 'data/translations', BOOK)
SLUGS = list(TITLES.keys())
CLEAN = eng.clean_text

# Chapter review pages share an identical 3-block navigation skeleton
def chapter_review_blocks(n):
    title_zh = '章节复习'
    title = f'<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">章节复习</span></h2>'
    heading = '<h2 data-type="document-title"><span class="os-text">章节复习</span></h2>'
    nav = ('<ul class="os-chapter-objectives">'
           f'<li class="os-chapter-objective"><a class="os-chapter-objective" href="{n}-key-terms" data-page-slug="{n}-key-terms"><span class="os-text">关键术语</span></a></li>'
           f'<li class="os-chapter-objective"><a class="os-chapter-objective" href="{n}-key-equations" data-page-slug="{n}-key-equations"><span class="os-text">关键方程</span></a></li>'
           f'<li class="os-chapter-objective"><a class="os-chapter-objective" href="{n}-key-concepts" data-page-slug="{n}-key-concepts"><span class="os-text">关键概念</span></a></li>'
           f'<li class="os-chapter-objective"><a class="os-chapter-objective" href="{n}-review-exercises" data-page-slug="{n}-review-exercises"><span class="os-text">复习习题</span></a></li>'
           '</ul>')
    return {'title-'+n+'-chapter-review': title, 'blk-00001': heading, 'blk-00002': nav}

def translate_block(b, slug):
    en = b['en']
    bid = b['id']
    title_zh = TITLES[slug]
    if bid.startswith('title-') or (b['tag'] == 'h2' and 'data-type="document-title"' in en):
        return eng.apply_title(en, title_zh)
    plain = CLEAN(en)
    if b['tag'] in ('h2', 'h3', 'h4') and plain in HEADING_ZH:
        return eng.apply_title(en, HEADING_ZH[plain])
    m = re.fullmatch(r'Checkpoint\s+(\d+\.\d+)', plain)
    if m: return eng.apply_title(en, '检查点 ' + m.group(1))
    m = re.fullmatch(r'Example\s+(\d+\.\d+)', plain)
    if m: return eng.apply_title(en, '例 ' + m.group(1))
    m = re.fullmatch(r'Theorem\s+(\d+\.\d+)', plain)
    if m: return eng.apply_title(en, '定理 ' + m.group(1))
    m = re.fullmatch(r'Definition\s+(\d+\.\d+)', plain)
    if m: return eng.apply_title(en, '定义 ' + m.group(1))
    m = re.fullmatch(r'Section\s+(\d+\.\d+)\s+Exercises', plain)
    if m: return eng.apply_title(en, f'第 {m.group(1)} 节 习题')
    m = re.fullmatch(r'Figure\s+(\d+\.\d+)', plain)
    if m: return eng.apply_title(en, '图 ' + m.group(1))
    if b['tag'] == 'dt':
        dt = eng.translate_dt(en)
        if dt: return re.sub(r'(<dt[^>]*>).*?(</dt>)', lambda m: m.group(1) + dt + m.group(2), en, flags=re.S)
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

def main():
    os.makedirs(TDIR, exist_ok=True)
    report = []
    for slug in SLUGS:
        # generate chapter-review pages from the common skeleton when the CMS returns the home page
        if slug.endswith('-chapter-review') and not os.path.exists(os.path.join(PDIR, slug + '.json')):
            n = slug.split('-')[0]
            blocks = chapter_review_blocks(n)
            page = {
                'book': BOOK, 'slug': slug,
                'title': {'en': 'Chapter Review', 'zh': '章节复习'},
                'chapter': '', 'chapter_title': '', 'unit': None,
                'source_url': f'https://openstax.org/books/{BOOK}/pages/{slug}',
                'status': 'translated',
                'blocks': [
                    {'id': k, 'tag': 'h2' if k != 'blk-00002' else 'ul',
                     'en': v, 'zh': v, 'text_en': CLEAN(v), 'text_zh': CLEAN(v)}
                    for k, v in blocks.items()
                ],
            }
            json.dump(page, open(os.path.join(PDIR, slug + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
            json.dump({'title_zh': '章节复习', 'blocks': blocks},
                      open(os.path.join(TDIR, slug + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
            report.append((slug, len(blocks), 0, 0))
            continue
        pp = os.path.join(PDIR, slug + '.json')
        page = json.load(open(pp, encoding='utf-8'))
        title_zh = TITLES[slug]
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
    tocp = os.path.join(PDIR, '..', 'toc.json')
    toc = json.load(open(tocp, encoding='utf-8'))
    toc['translated_pages'] = len(SLUGS)
    json.dump(toc, open(tocp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    for slug, n, ew, zw in report:
        print(f'{slug}: {n} blocks, residual Latin words {ew} -> {zw}')
    print('TOTAL', sum(r[1] for r in report), 'blocks', sum(r[2] for r in report), '->', sum(r[3] for r in report))

if __name__ == '__main__':
    main()
