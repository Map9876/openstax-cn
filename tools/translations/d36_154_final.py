# -*- coding: utf-8 -*-
"""D36-154: final generator for the 36 quota slugs of calculus-volume-3."""
import json, os, re, shutil, sys
sys.path.insert(0, 'tools/translations')
import d36_154_engine as eng
import d36_154_lex as LEX
import d36_154_polish as polish_mod
import d36_154_patch as patch_mod
from d36_154_run import SLUGS, GENERATED, translate_block, CLEAN, PDIR, TDIR, BOOK, ROOT

def main():
    # restore non-quota pages to HEAD state so only quota slugs are touched
    os.makedirs(TDIR, exist_ok=True)
    report = []
    for slug in SLUGS:
        if slug in GENERATED:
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
            zh = patch_mod.patch(zh)
            zh = zh.replace('”', '。').replace('""', '。')
            zh = re.sub(r'(?<=\d)\.(?=\d)', '.', zh)
            zh = re.sub(r'(?<!\d)\.(?![\d])', '。', zh)
            zh = re.sub(r'(?<=[\u4e00-\u9fff])\.(?=\s|$)', '。', zh)
            zh = re.sub(r'(?<=\d),(?=\d)', ',', zh)
            zh = re.sub(r',(?=\s|$)', '，', zh)
            zh = re.sub(r'(?<=[\u4e00-\u9fff]),(?=\s|$)', '，', zh)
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
    for slug, g in GENERATED.items():
        from d36_154_run import write_generated
        report.append(write_generated(slug, g))
    # sync registry / toc counts (total translated pages in this book)
    all_pages = sorted(f[:-5] for f in os.listdir(PDIR) if f.endswith('.json'))
    total = len(all_pages)
    regp = os.path.join(ROOT, 'data/registry/books.json')
    reg = json.load(open(regp, encoding='utf-8'))
    for b in reg['books']:
        if b['slug'] == BOOK:
            b['translated_pages'] = total
    json.dump(reg, open(regp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    tocp = os.path.join(os.path.dirname(PDIR), 'toc.json')
    toc = json.load(open(tocp, encoding='utf-8'))
    toc['translated_pages'] = total
    json.dump(toc, open(tocp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    for slug, n, ew, zw in sorted(report):
        print(f'{slug}: {n} blocks, residual Latin {ew} -> {zw}')
    print('TOTAL', sum(r[1] for r in report), 'blocks', sum(r[2] for r in report), '->', sum(r[3] for r in report), 'across', len(report), 'slugs')

if __name__ == '__main__':
    main()
