# -*- coding: utf-8 -*-
"""Repair D36-223 blocks whose English text nodes were not translated, using aligned en->zh corpus."""
import json, glob, re, collections, sys, time
sys.path.insert(0, 'tools/translations')
import d36_224_engine as E
import d36_224_titles as T

BOOK = 'college-physics-ap-courses'
PDIR = f'data/books/{BOOK}/pages'
TDIR = f'data/translations/{BOOK}'
SLUGS = open('/tmp/slugs224.txt', encoding='utf8').read().split()
QSLUGS = set(SLUGS)

def norm(s):
    return re.sub(r'\s+', ' ', s.replace('&nbsp;', ' ')).strip()

def clean(h):
    return E.clean(h)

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
    return max(options, key=lambda x: len(re.findall(r'[\u4e00-\u9fff]', x)))

LABEL_MAP = {
    'Shock Hazards': '触电危害', 'Thermal Hazards': '热危害', 'Chapter Outline': '章节大纲',
    'Connections: Conservation Laws': '联系：守恒定律',
    'Big Idea 4': '核心概念 4', 'Big Idea 5': '核心概念 5',
    'Enduring Understanding 4.E': '持久理解 4.E', 'Enduring Understanding 5.B': '持久理解 5.B',
    'Strategy and Solution': '策略与解答', 'Discussion': '讨论', 'Solution': '解', 'Analysis': '分析',
    'Example': '例', 'Checking Your Understanding': '检验你的理解',
    'Applying the Science Practices': '科学实践应用', 'Take-Home Experiment': '课外实验',
    'Integrated Concepts': '概念整合', 'Unreasonable Results': '不合理的结果',
    'Chapter Review': '章节复习', 'Key Terms': '关键术语', 'Key Equations': '关键方程',
    'Connection for AP® Courses': 'AP® 课程联系', 'Test Prep for AP® Courses': 'AP® 课程备考',
}

def translate_node(text):
    t = norm(text)
    if not re.search(r'[A-Za-z]{2,}', t): return text
    if t in node_map: return best(node_map[t])
    if t in LABEL_MAP: return LABEL_MAP[t]
    for k, v in LABEL_MAP.items():
        if t.startswith(k + ' '): return v + t[len(k):]
        if t == k + ':': return v + '：'
    # retry MT on the plain text node (no math)
    out = E.mt(t[:480])
    if re.search(r'[\u4e00-\u9fff]', out): return E.polish(out)
    return text

def repair_html(en_html, zh_html):
    """Translate each untranslated English text node in zh_html, preserving tags & math."""
    s_en, prot_en = E.stash_protect(en_html)
    s_zh, prot_zh = E.stash_protect(zh_html)
    ep = re.split(r'(<[^>]+>)', s_en)
    zp = re.split(r'(<[^>]+>)', s_zh)
    # Extract English text nodes (excluding placeholders/math) aligned by order
    en_texts = [p for p in ep if not p.startswith('<') and re.search(r'[A-Za-z]{2,}', p)]
    if len(en_texts) != len(zp):
        en_texts = []
    changed = 0
    j = 0
    for i, p in enumerate(zp):
        if p.startswith('<') or not re.search(r'[A-Za-z]{2,}', p):
            continue
        if j < len(en_texts):
            src = en_texts[j]; j += 1
        else:
            src = p
        if re.search(r'[\u4e00-\u9fff]', p):
            continue
        z = translate_node(src)
        if re.search(r'[\u4e00-\u9fff]', z):
            zp[i] = z
            changed += 1
    return E.restore_protect(''.join(zp), prot_zh), changed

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
                zh, _ = repair_html(b['en'], b['zh'])
                if not re.search(r'[\u4e00-\u9fff]', clean(zh)):
                    # direct node-level translation of en html
                    s, prot = E.stash_protect(b['en'])
                    parts = re.split(r'(<[^>]+>)', s)
                    out = []
                    for p in parts:
                        if p.startswith('<') or not re.search(r'[A-Za-z]{2,}', p):
                            out.append(p)
                        else:
                            out.append(translate_node(p))
                    zh = E.polish(E.restore_protect(''.join(out), prot))
            zh = E.polish(zh)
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
    # second pass: retry blocks still lacking Chinese
    for slug in SLUGS:
        pp = f'{PDIR}/{slug}.json'
        page = json.load(open(pp, encoding='utf8'))
        trp = f'{TDIR}/{slug}.json'
        tr = json.load(open(trp, encoding='utf8'))
        dirty = False
        for b in page['blocks']:
            if re.search(r'[一-鿿]', clean(b['zh'])): continue
            s, prot = E.stash_protect(b['en'])
            parts = re.split(r'(<[^>]+>)', s)
            out = []
            for p in parts:
                if p.startswith('<') or not re.search(r'[A-Za-z]{2,}', p): out.append(p)
                else:
                    z = E.mt(p[:480])
                    out.append(E.polish(z) if re.search(r'[一-鿿]', z) else p)
            zh = E.polish(E.restore_protect(''.join(out), prot))
            if re.search(r'[一-鿿]', clean(zh)):
                b['zh'] = zh; b['text_zh'] = clean(zh); tr['blocks'][b['id']] = zh; dirty = True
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
