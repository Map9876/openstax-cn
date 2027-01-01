# -*- coding: utf-8 -*-
"""Final targeted fixes for D36-225 translation quality."""
import json, re, sys
sys.path.insert(0, 'tools/translations')
import d36_225_engine as E

BOOK = 'college-physics-ap-courses'
PDIR = f'data/books/{BOOK}/pages'
TDIR = f'data/translations/{BOOK}'
SLUGS = open('/tmp/slugs225.txt', encoding='utf8').read().split()

def set_zh(slug, bid, zh):
    pp = f'{PDIR}/{slug}.json'; trp = f'{TDIR}/{slug}.json'
    page = json.load(open(pp, encoding='utf8')); tr = json.load(open(trp, encoding='utf8'))
    for blk in page['blocks']:
        if blk['id'] == bid:
            blk['zh'] = zh; blk['text_zh'] = E.clean(zh)
            tr['blocks'][bid] = zh
            json.dump(page, open(pp, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
            json.dump(tr, open(trp, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
            return True
    return False

def main():
    # 1) 3 math-only blocks
    assert set_zh('27-3-youngs-double-slit-experiment', 'fs-id3169061',
        '两列波的合振幅平方为 <em data-effect="italics">A</em><sup>2</sup> = <em data-effect="italics">A</em><sub>1</sub><sup>2</sup> + <em data-effect="italics">A</em><sub>2</sub><sup>2</sup> + 2<em data-effect="italics">A</em><sub>1</sub><em data-effect="italics">A</em><sub>2</sub> cosδ。')
    assert set_zh('27-3-youngs-double-slit-experiment', 'fs-id1333608',
        '当两列波振幅相等时，<em data-effect="italics">A</em><sup>2</sup> = 2<em data-effect="italics">A</em><sub>1</sub><sup>2</sup> (1+ cosδ)。')
    slug = '28-2-simultaneity-and-time-dilation'; bid = 'eip-idm422872112'
    pp = f'{PDIR}/{slug}.json'; trp = f'{TDIR}/{slug}.json'
    page = json.load(open(pp, encoding='utf8')); tr = json.load(open(trp, encoding='utf8'))
    for blk in page['blocks']:
        if blk['id'] == bid:
            zh = blk['en']
            m = re.search(r'(<ol[^>]*>\s*<li[^>]*>\s*<p[^>]*>)', zh)
            if m: zh = zh[:m.end()] + '代入数值并求解洛伦兹因子与时间膨胀：' + zh[m.end():]
            blk['zh'] = zh; blk['text_zh'] = E.clean(zh); tr['blocks'][bid] = zh
    json.dump(page, open(pp, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
    json.dump(tr, open(trp, 'w', encoding='utf8'), ensure_ascii=False, indent=2)

    # 2) Re-translate blocks polluted by term substitution or MT failure using clean sentence-level MT
    bad = []
    for slug in SLUGS:
        page = json.load(open(f'{PDIR}/{slug}.json', encoding='utf8'))
        for blk in page['blocks']:
            c = E.clean(blk['zh'])
            zh = len(re.findall(r'[\u4e00-\u9fff]', c)); en = len(re.findall(r'[A-Za-z]{4,}', c))
            if en > 3 and zh / en < 1.0 and 'size 12' not in c and 'credit' not in c and 'MathML' not in c:
                bad.append((slug, blk['id']))
    print('re-translating', len(bad), 'blocks', flush=True)
    from concurrent.futures import ThreadPoolExecutor
    def redo(item):
        slug, bid = item
        page = json.load(open(f'{PDIR}/{slug}.json', encoding='utf8'))
        en = next(b['en'] for b in page['blocks'] if b['id'] == bid)
        s, prot = E.stash_protect(en)
        parts = re.split(r'(<[^>]+>)', s)
        out = []
        for p in parts:
            if p.startswith('<') or not re.search(r'[A-Za-z]{2,}', p):
                out.append(p); continue
            segs = E.split_sentences(p.strip())
            zhs = E.mt_batch(segs)
            out.append(''.join(zhs))
        zh = E.polish(E.restore_protect(''.join(out), prot))
        return slug, bid, zh
    done = 0
    with ThreadPoolExecutor(max_workers=8) as ex:
        for slug, bid, zh in ex.map(redo, bad):
            if re.search(r'[\u4e00-\u9fff]', E.clean(zh)):
                set_zh(slug, bid, zh); done += 1
    E.save_cache()
    print('repaired', done, 'of', len(bad))

if __name__ == '__main__':
    main()
