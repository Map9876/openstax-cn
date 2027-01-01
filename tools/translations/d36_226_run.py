# -*- coding: utf-8 -*-
"""D36-226 batch translation driver: 36 pages of college-physics-ap-courses (ch28.4 - ch30 end)."""
import json, os, re, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, 'tools/translations')
import d36_226_engine as E
import d36_226_titles as T

BOOK = 'college-physics-ap-courses'
ROOT = '/workspace'
PDIR = f'{ROOT}/data/books/{BOOK}/pages'
TDIR = f'{ROOT}/data/translations/{BOOK}'
SLUGS = open('/tmp/slugs226.txt', encoding='utf8').read().split()
assert len(SLUGS) == 36 and set(SLUGS) == set(T.TITLES)

TERMS = {
 # chapter 28: special relativity (continued)
 'relativistic addition of velocities': '相对论速度叠加', 'velocity addition': '速度叠加',
 'relativistic momentum': '相对论动量', 'relativistic energy': '相对论能量',
 'rest mass': '静止质量', 'rest energy': '静止能量', 'total energy': '总能量',
 'mass-energy equivalence': '质能等价', 'relativistic kinetic energy': '相对论动能',
 'classical momentum': '经典动量', 'proper length': '固有长度', 'proper time': '固有时',
 'length contraction': '长度收缩', 'time dilation': '时间膨胀', 'Lorentz factor': '洛伦兹因子',
 'speed of light': '光速', 'inertial frame': '惯性参考系', 'reference frame': '参考系',
 # chapter 29: quantum physics
 'quantization': '量子化', 'quantization of energy': '能量量子化', 'quantum': '量子',
 'quanta': '量子', 'photoelectric effect': '光电效应', 'photoelectron': '光电子',
 'work function': '逸出功', 'threshold frequency': '截止频率', 'stopping potential': '遏止电势',
 'photon': '光子', 'photons': '光子', 'planck’s constant': '普朗克常量',
 "planck's constant": '普朗克常量', 'planck’s equation': '普朗克方程',
 "planck's equation": '普朗克方程', 'electromagnetic spectrum': '电磁波谱',
 'photon momentum': '光子动量', 'particle-wave duality': '粒子-波二象性',
 'wave-particle duality': '波粒二象性', 'matter wave': '物质波', 'de broglie wavelength': '德布罗意波长',
 'de broglie': '德布罗意', 'heisenberg uncertainty principle': '海森堡不确定性原理',
 'uncertainty principle': '不确定性原理', 'probability distribution': '概率分布',
 'wave function': '波函数', 'standing wave': '驻波', 'blackbody radiation': '黑体辐射',
 'ultraviolet catastrophe': '紫外灾难', 'binding energy': '结合能',
 # chapter 30: atomic physics
 'atom': '原子', 'atomic': '原子的', 'atomic number': '原子序数', 'isotope': '同位素',
 'electron': '电子', 'electrons': '电子', 'proton': '质子', 'protons': '质子',
 'neutron': '中子', 'neutrons': '中子', 'nucleus': '原子核', 'nuclei': '原子核',
 'cathode ray': '阴极射线', 'cathode-ray tube': '阴极射线管',
 'gold foil experiment': '金箔实验', 'bohr’s theory': '玻尔理论', "bohr's theory": '玻尔理论',
 'bohr model': '玻尔模型', 'hydrogen atom': '氢原子', 'ground state': '基态',
 'excited state': '激发态', 'excitation': '激发', 'de-excitation': '退激发',
 'spectral line': '谱线', 'spectrum': '光谱', 'spectra': '光谱', 'emission spectrum': '发射光谱',
 'absorption spectrum': '吸收光谱', 'x ray': 'X 射线', 'x rays': 'X 射线',
 'x-ray': 'X 射线', 'x-rays': 'X 射线', 'bremsstrahlung': '轫致辐射',
 'characteristic x-ray': '特征 X 射线', 'fluorescence': '荧光', 'phosphorescence': '磷光',
 'laser': '激光', 'light-emitting diode': '发光二极管', 'quantum number': '量子数',
 'quantum numbers': '量子数', 'principal quantum number': '主量子数',
 'orbital quantum number': '角量子数', 'magnetic quantum number': '磁量子数',
 'spin quantum number': '自旋量子数', 'pauli exclusion principle': '泡利不相容原理',
 'orbital': '轨道', 'electron configuration': '电子排布', 'shell': '电子壳层',
 'valence electron': '价电子', 'periodic table': '元素周期表', 'magnetic moment': '磁矩',
 'spin': '自旋', 'spin-orbit coupling': '自旋-轨道耦合', 'fine structure': '精细结构',
}
TERM_RE = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in sorted(TERMS, key=len, reverse=True)) + r')(?![A-Za-z])')

def fix_terms(zh):
    s, protected = E.stash_protect(zh)
    out = []
    for seg in re.split(r'(<[^>]+>)', s):
        if seg.startswith('<') or seg.startswith('\x03'):
            out.append(seg)
        else:
            def sub(m):
                k = m.group(0)
                return TERMS.get(k) or TERMS.get(k.lower()) or k
            out.append(TERM_RE.sub(sub, seg))
    return E.restore_protect(''.join(out), protected)

def polish_final(zh):
    return E.polish(zh)

def main():
    os.makedirs(TDIR, exist_ok=True)
    print('collecting segments...', flush=True)
    all_segs = []
    for slug in SLUGS:
        page = json.load(open(f'{PDIR}/{slug}.json', encoding='utf8'))
        segs = []
        for blk in page['blocks']:
            segs.extend(E.collect_segments(blk))
            en = blk['en']
            m = re.search(r'(<figcaption\b[^>]*>[\s\S]*?<span class="os-caption">)([\s\S]*?)(</span>)', en, re.S)
            if m: segs.append(re.sub(r'\s+', ' ', m.group(2)).strip())
            for attr in ('data-alt', 'alt', 'aria-label'):
                for v in re.findall(r'\b' + attr + r'="([^"]*)"', en):
                    if re.search(r'[A-Za-z]{3,}', v) and not v.startswith('http'):
                        segs.append('ATTR:' + v)
        all_segs.extend(segs)
    texts = []
    for s in all_segs:
        t = s[5:] if s.startswith('ATTR:') else s
        if t in E.CACHE: continue
        for part in E.split_sentences(t):
            if part not in E.CACHE and part not in texts: texts.append(part)
    print(f'translating {len(texts)} novel sentences (cache {len(E.CACHE)})...', flush=True)
    with ThreadPoolExecutor(max_workers=12) as ex:
        done = 0
        for _ in ex.map(E.mt, texts):
            done += 1
            if done % 500 == 0:
                print(f'  {done}/{len(texts)}', flush=True)
                E.save_cache()
    E.save_cache()
    print('translation phase done', flush=True)

    stats = []
    for slug in SLUGS:
        title_zh = T.TITLES[slug]
        pp = f'{PDIR}/{slug}.json'
        page = json.load(open(pp, encoding='utf8'))
        if page.get('status') == 'translated':
            print(f'{slug:72s} skip (already translated)', flush=True)
            continue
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

if __name__ == '__main__':
    main()
