# -*- coding: utf-8 -*-
"""D36-219 batch translation driver: 36 pages of college-physics-ap-courses (ch9-12)."""
import json, os, re, sys
sys.path.insert(0, 'tools/translations')
import d36_219_engine as E
import d36_219_titles as T

BOOK = 'college-physics-ap-courses'
ROOT = '/workspace'
PDIR = f'{ROOT}/data/books/{BOOK}/pages'
TDIR = f'{ROOT}/data/translations/{BOOK}'
SLUGS = open('/tmp/slugs219.txt', encoding='utf8').read().split()
assert len(SLUGS) == 36 and set(SLUGS) == set(T.TITLES)

TERMS = {
 'angular acceleration': '角加速度', 'angular velocity': '角速度', 'angular momentum': '角动量',
 'angular position': '角位置', 'rotation angle': '转角', 'rotational inertia': '转动惯量',
 'moment of inertia': '转动惯量', 'rotational kinetic energy': '转动动能',
 'torque': '力矩', 'net torque': '合力矩', 'gyroscope': '陀螺仪', 'gyroscopic': '陀螺的',
 'precession': '进动', 'fluid': '流体', 'fluids': '流体', 'density': '密度',
 'pressure': '压强', 'gauge pressure': '表压', 'absolute pressure': '绝对压强',
 'atmospheric pressure': '大气压强', 'pascal': '帕斯卡', 'pascal’s principle': '帕斯卡原理',
 "pascal's principle": '帕斯卡原理', 'archimedes’ principle': '阿基米德原理',
 "archimedes's principle": '阿基米德原理', 'buoyant force': '浮力', 'buoyancy': '浮力',
 'surface tension': '表面张力', 'cohesion': '内聚力', 'adhesion': '附着力',
 'capillary action': '毛细作用', 'capillary tube': '毛细管', 'viscosity': '黏性',
 'laminar flow': '层流', 'turbulence': '湍流', 'turbulent flow': '湍流',
 'reynolds number': '雷诺数', 'poiseuille’s law': '泊肃叶定律', "poiseuille's law": '泊肃叶定律',
 'bernoulli’s equation': '伯努利方程', "bernoulli's equation": '伯努利方程',
 'flow rate': '流量', 'volume flow rate': '体积流量', 'mass flow rate': '质量流量',
 'kinematics of rotational motion': '转动运动学', 'linear acceleration': '线加速度',
 'tangential acceleration': '切向加速度', 'centripetal acceleration': '向心加速度',
 'centripetal force': '向心力', 'uniform circular motion': '匀速圆周运动',
 'nonuniform circular motion': '非匀速圆周运动', 'static equilibrium': '静力平衡',
 'dynamic equilibrium': '动态平衡', 'lever arm': '力臂', 'work': '功', 'energy': '能量',
 'kinetic energy': '动能', 'potential energy': '势能', 'conservation of energy': '能量守恒',
 'conservation of angular momentum': '角动量守恒', 'inertia': '惯性', 'acceleration': '加速度',
 'velocity': '速度', 'speed': '速率', 'displacement': '位移', 'mass': '质量', 'weight': '重量',
 'force': '力', 'forces': '力', 'newton': '牛顿', 'watt': '瓦特', 'joule': '焦耳',
 'pressure gauge': '压强计', 'manometer': '压强计', 'barometer': '气压计',
 'sphygmomanometer': '血压计', 'venturi': '文丘里', 'venturi tube': '文丘里管',
 'specific gravity': '相对密度', 'hydrometer': '密度计', 'compressible': '可压缩的',
 'incompressible': '不可压缩的', 'ideal fluid': '理想流体',
}
TERM_RE = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in sorted(TERMS, key=len, reverse=True)) + r')(?![A-Za-z])')

def fix_terms(zh):
    s, protected = E.stash_protect(zh)
    out = []
    for seg in re.split(r'(<[^>]+>)', s):
        if seg.startswith('<') or seg.startswith('\x03'):
            out.append(seg)
        else:
            out.append(TERM_RE.sub(lambda m: TERMS.get(m.group(0).lower(), m.group(0)), seg))
    return E.restore_protect(''.join(out), protected)

def main():
    os.makedirs(TDIR, exist_ok=True)
    # Phase 1: collect all prose/attribute strings across all pages, translate in parallel
    print('collecting segments...', flush=True)
    all_segs = []
    page_segs = {}
    for slug in SLUGS:
        pp = f'{PDIR}/{slug}.json'
        page = json.load(open(pp, encoding='utf8'))
        if page.get('status') == 'translated':
            page_segs[slug] = None
            continue
        segs = []
        for blk in page['blocks']:
            segs.extend(E.collect_segments(blk))
            en = blk['en']
            m = re.search(r'(<figcaption\b[^>]*>[\s\S]*?<span class="os-caption">)([\s\S]*?)(</span>)', en, re.S)
            if m: segs.append(re.sub(r'\s+', ' ', m.group(2)).strip())
            for attr in ('data-alt', 'alt', 'aria-label'):
                for v in re.findall(r'\b' + attr + r'="([^"]*)"', en):
                    v = html.unescape(v) if False else v
                    if re.search(r'[A-Za-z]{3,}', v) and not v.startswith('http'):
                        segs.append('ATTR:' + v)
        page_segs[slug] = segs
        all_segs.extend(segs)
    texts = []
    for s in all_segs:
        t = s[5:] if s.startswith('ATTR:') else s
        if t in E.CACHE: continue
        for part in E.split_sentences(t):
            if part not in E.CACHE and part not in texts: texts.append(part)
    print(f'translating {len(texts)} novel sentences (cache {len(E.CACHE)})...', flush=True)
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=20) as ex:
        done = 0
        for _ in ex.map(E.mt, texts):
            done += 1
            if done % 250 == 0:
                print(f'  {done}/{len(texts)}', flush=True)
                E.save_cache()
    E.save_cache()
    print('translation phase done', flush=True)

    # Phase 2: assemble Chinese HTML per block
    stats = []
    for slug in SLUGS:
        title_zh = T.TITLES[slug]
        pp = f'{PDIR}/{slug}.json'
        page = json.load(open(pp, encoding='utf8'))
        if page.get('status') == 'translated':
            print(f'{slug:72s} skipped (already translated)', flush=True)
            continue
        title_en = html.unescape(page['title']['en']) if False else page['title']['en']
        page['title']['zh'] = title_zh
        attr_map = {}
        for blk in page['blocks']:
            for attr in ('data-alt', 'alt', 'aria-label'):
                for v in re.findall(r'\b' + attr + r'="([^"]*)"', blk['en']):
                    if v not in attr_map and re.search(r'[A-Za-z]{3,}', v) and not v.startswith('http'):
                        def rebuild(t):
                            return t if t in E.CACHE else ''.join(E.CACHE.get(s, s) for s in E.split_sentences(t))
                        z = rebuild(v)
                        if v.startswith('Click to enlarge image of '): z = '点击放大：' + z[len('Click to enlarge image of '):]
                        elif v.startswith('Go to '): z = '转至' + z[len('Go to '):]
                        elif v.startswith('View '): z = '查看' + z[len('View '):]
                        attr_map[v] = z
        blocks = {}
        for blk in page['blocks']:
            zh = E.translate_block(blk, title_zh)
            zh = E.localize_attrs(zh, attr_map)
            zh = E.translate_caption(zh, blk['en'])
            zh = polish_final(zh)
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
    print('TOTAL', sum(x[1] for x in stats), 'blocks,', sum(x[2] for x in stats), 'residual Latin4', flush=True)

    # Sync registry + toc translated_pages
    n = len([f for f in os.listdir(PDIR) if f.endswith('.json')])
    regp = f'{ROOT}/data/registry/books.json'
    reg = json.load(open(regp, encoding='utf8'))
    for b in reg['books']:
        if b['slug'] == BOOK: b['translated_pages'] = n
    json.dump(reg, open(regp, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
    tocp = f'{ROOT}/data/books/{BOOK}/toc.json'
    toc = json.load(open(tocp, encoding='utf8'))
    toc['translated_pages'] = n
    json.dump(toc, open(tocp, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
    print('translated_pages synced to', n, flush=True)

def polish_final(zh):
    zh = E.polish(zh)
    zh = fix_terms(zh)
    return zh

if __name__ == '__main__':
    main()
