# -*- coding: utf-8 -*-
"""D36-217 batch translation driver: 36 pages of college-physics-ap-courses."""
import json, os, re, sys, glob
sys.path.insert(0, 'tools/translations')
import d36_217_engine as E
import d36_217_titles as T

BOOK = 'college-physics-ap-courses'
ROOT = '/workspace'
PDIR = f'{ROOT}/data/books/{BOOK}/pages'
TDIR = f'{ROOT}/data/translations/{BOOK}'
SLUGS = open('/tmp/slugs217.txt', encoding='utf8').read().split()
assert len(SLUGS) == 36 and set(SLUGS) == set(T.TITLES)

TERMS = {
 'force': '力', 'forces': '力', 'dynamics': '动力学', 'inertia': '惯性',
 'net force': '合力', 'external force': '外力', 'external forces': '外力',
 'free-body diagram': '受力分析图', 'normal force': '法向力', 'tension': '张力',
 'friction': '摩擦力', 'static friction': '静摩擦力', 'kinetic friction': '动摩擦力',
 'drag force': '阻力', 'drag': '阻力', 'elasticity': '弹性', 'stress': '应力', 'strain': '应变',
 'Young’s modulus': '杨氏模量', "Young's modulus": '杨氏模量', 'shear modulus': '剪切模量',
 'bulk modulus': '体积模量', 'Hooke’s law': '胡克定律', "Hooke's law": '胡克定律',
 'angular velocity': '角速度', 'angular acceleration': '角加速度', 'angular position': '角位置',
 'centripetal acceleration': '向心加速度', 'centripetal force': '向心力',
 'centrifugal force': '离心力', 'Coriolis force': '科里奥利力',
 'fictitious force': '惯性力', 'fictitious forces': '惯性力',
 'non-inertial frame': '非惯性参考系', 'inertial frame': '惯性参考系',
 'gravitational force': '引力', 'gravity': '引力', 'universal gravitation': '万有引力',
 'work': '功', 'kinetic energy': '动能', 'potential energy': '势能',
 'momentum': '动量', 'acceleration': '加速度', 'velocity': '速度', 'speed': '速率',
 'displacement': '位移', 'mass': '质量', 'weight': '重量', 'newton': '牛顿',
 'spring constant': '劲度系数', 'restoring force': '回复力', 'reaction force': '反作用力',
 'strong nuclear force': '强核力', 'weak nuclear force': '弱核力',
 'electromagnetic force': '电磁力', 'gravitational constant': '引力常量',
}
TERM_RE = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in sorted(TERMS, key=len, reverse=True)) + r')(?![A-Za-z])')

def fix_terms(zh):
    # Keep markup/math intact; only replace English terms in plain text segments
    protected = []
    def stash(m):
        protected.append(m.group(0))
        return '\x03%d\x04' % (len(protected) - 1)
    s = E.PROTECT.sub(stash, zh)
    out = []
    for seg in re.split(r'(<[^>]+>)', s):
        if seg.startswith('<') or seg.startswith('\x03'):
            out.append(seg)
        else:
            out.append(TERM_RE.sub(lambda m: TERMS.get(m.group(0).lower(), m.group(0)), seg))
    return re.sub(r'\x03(\d+)\x04', lambda m: protected[int(m.group(1))], ''.join(out))

def main():
    os.makedirs(TDIR, exist_ok=True)
    stats = []
    for slug in SLUGS:
        title_zh = T.TITLES[slug]
        pp = f'{PDIR}/{slug}.json'
        page = json.load(open(pp, encoding='utf8'))
        if page.get('status') == 'translated':
            print(f'{slug:72s} skipped (already translated)', flush=True)
            continue
        page['title']['zh'] = title_zh
        blocks = {}
        for blk in page['blocks']:
            zh = fix_terms(E.translate_block(blk, title_zh))
            blocks[blk['id']] = zh
            blk['zh'] = zh
            blk['text_zh'] = E.clean(zh)
        page['status'] = 'translated'
        json.dump(page, open(pp, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
        json.dump({'title_zh': title_zh, 'blocks': blocks}, open(f'{TDIR}/{slug}.json', 'w', encoding='utf8'), ensure_ascii=False, indent=2)
        all_zh = ' '.join(E.clean(z) for z in blocks.values())
        noch = sum(1 for z in blocks.values() if not re.search(r'[\u4e00-\u9fff]', E.clean(z)))
        stats.append((slug, len(blocks), E.latin4(all_zh), noch))
        print(f'{slug:72s} {len(blocks):4d} blocks, Latin4 {E.latin4(all_zh):4d}, no-Chinese {noch:3d}', flush=True)
    E.save_cache()
    print('TOTAL', sum(x[1] for x in stats), 'blocks,', sum(x[2] for x in stats), 'residual Latin4')

    # Sync registry + toc translated_pages
    regp = f'{ROOT}/data/registry/books.json'
    reg = json.load(open(regp, encoding='utf8'))
    for b in reg['books']:
        if b['slug'] == BOOK: b['translated_pages'] = 72
    json.dump(reg, open(regp, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
    tocp = f'{ROOT}/data/books/{BOOK}/toc.json'
    toc = json.load(open(tocp, encoding='utf8'))
    toc['translated_pages'] = 72
    json.dump(toc, open(tocp, 'w', encoding='utf8'), ensure_ascii=False, indent=2)

if __name__ == '__main__':
    main()
