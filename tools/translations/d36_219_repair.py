# -*- coding: utf-8 -*-
"""Repair D36-219 blocks whose English text nodes were not translated, using aligned en->zh corpus."""
import json, glob, re, collections, sys
sys.path.insert(0, 'tools/translations')
import d36_219_engine as E
import d36_219_titles as T

BOOK = 'college-physics-ap-courses'
PDIR = f'data/books/{BOOK}/pages'
TDIR = f'data/translations/{BOOK}'
SLUGS = open('/tmp/slugs219.txt', encoding='utf8').read().split()
QSLUGS = set(SLUGS)

def norm(s):
    return re.sub(r'\s+', ' ', s.replace('&nbsp;', ' ')).strip()

def clean(h):
    return E.clean(h)

# Build corpus of aligned en/zh block texts and individual text nodes from other translated pages
block_map = collections.defaultdict(list)
node_map = collections.defaultdict(list)
for f in glob.glob('data/books/*/pages/*.json'):
    parts = f.split('/')
    book = parts[2]; slug = parts[-1][:-5]
    if book == BOOK and slug in QSLUGS: continue
    try: d = json.load(open(f, encoding='utf8'))
    except Exception: continue
    if d.get('status') != 'translated': continue
    for b in d.get('blocks', []):
        en = b.get('text_en', '').strip(); zh = b.get('text_zh', '').strip()
        if en and zh and re.search(r'[\u4e00-\u9fff]', zh):
            block_map[norm(en)].append(zh)
        en_s = E.PROTECT.sub('⟪M⟫', b.get('en', ''))
        zh_s = E.PROTECT.sub('⟪M⟫', b.get('zh', ''))
        ens = [norm(x) for x in re.split(r'(<[^>]+>)', en_s) if not x.startswith('<') and re.search(r'[A-Za-z]{2,}', x)]
        zhs = [norm(x) for x in re.split(r'(<[^>]+>)', zh_s) if not x.startswith('<') and re.search(r'[\u4e00-\u9fff]', x)]
        if len(ens) == len(zhs) and len(ens) < 20:
            for a, c in zip(ens, zhs):
                if len(a) < 500: node_map[a].append(c)

def best(options):
    # prefer most Chinese characters (complete translation)
    return max(options, key=lambda x: len(re.findall(r'[\u4e00-\u9fff]', x)))

def apply_nodes(en_html, zh_html):
    """Replace any untranslated English text node in zh_html using corpus node_map."""
    ens = E.PROTECT.sub('⟪M⟫', en_html)
    zhs = E.PROTECT.sub('⟪M⟫', zh_html)
    eparts = re.split(r'(<[^>]+>)', ens)
    zparts = re.split(r'(<[^>]+>)', zhs)
    # Work on English-text nodes only; preserve tag structure of zh_html
    changed = 0
    for i, p in enumerate(zparts):
        if p.startswith('<') or not re.search(r'[A-Za-z]{2,}', p): continue
        t = norm(p)
        if t in node_map and not re.search(r'[\u4e00-\u9fff]', p):
            zparts[i] = best(node_map[t])
            changed += 1
    return ''.join(zparts), changed

def main():
    repaired = 0
    for slug in SLUGS:
        pp = f'{PDIR}/{slug}.json'
        page = json.load(open(pp, encoding='utf8'))
        trp = f'{TDIR}/{slug}.json'
        tr = json.load(open(trp, encoding='utf8'))
        dirty = False
        for b in page['blocks']:
            c = clean(b['zh'])
            if re.search(r'[\u4e00-\u9fff]', c): continue
            e = norm(clean(b['en']))
            if e in block_map:
                zh = best(block_map[e])
            else:
                zh, _ = apply_nodes(b['en'], b['zh'])
                if not re.search(r'[\u4e00-\u9fff]', clean(zh)):
                    # translate individual text nodes of English block
                    s, prot = E.stash_protect(b['en'])
                    parts = re.split(r'(<[^>]+>)', s)
                    out = []
                    for p in parts:
                        if p.startswith('<') or not re.search(r'[A-Za-z]{2,}', p):
                            out.append(p)
                        else:
                            t = norm(p.replace('⬚', ''))
                            out.append(best(node_map[t]) if t in node_map else E.mt(p))
                    zh = E.polish(E.restore_protect(''.join(out), prot))
            if re.search(r'[\u4e00-\u9fff]', clean(zh)):
                b['zh'] = zh
                b['text_zh'] = clean(zh)
                tr['blocks'][b['id']] = zh
                dirty = True
                repaired += 1
        if dirty:
            json.dump(page, open(pp, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
            json.dump(tr, open(trp, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
    E.save_cache()
    print('repaired', repaired, 'blocks')
    rem = []
    for slug in SLUGS:
        page = json.load(open(f'{PDIR}/{slug}.json', encoding='utf8'))
        for b in page['blocks']:
            if not re.search(r'[\u4e00-\u9fff]', clean(b['zh'])):
                rem.append((slug, b['id'], clean(b['en'])[:150]))
    print('remaining', len(rem))
    for x in rem: print('  ', x[0], x[1], '|', x[2])

if __name__ == '__main__':
    main()
