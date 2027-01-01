# -*- coding: utf-8 -*-
"""D36-227 batch translation driver: 36 pages of college-physics-ap-courses (ch30 test prep - ch33 summary)."""
import json, os, re, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, 'tools/translations')
import d36_227_engine as E
import d36_227_titles as T

BOOK = 'college-physics-ap-courses'
ROOT = '/workspace'
PDIR = f'{ROOT}/data/books/{BOOK}/pages'
TDIR = f'{ROOT}/data/translations/{BOOK}'
SLUGS = open('/tmp/slugs227.txt', encoding='utf8').read().split()
assert len(SLUGS) == 36 and set(SLUGS) == set(T.TITLES)

TERMS = {
 # chapter 30 test prep
 'atomic number': '原子序数', 'mass number': '质量数', 'nucleus': '原子核', 'nuclei': '原子核',
 'electron': '电子', 'electrons': '电子', 'proton': '质子', 'protons': '质子',
 'neutron': '中子', 'neutrons': '中子', 'isotope': '同位素', 'isotopes': '同位素',
 'bohr model': '玻尔模型', 'ground state': '基态', 'excited state': '激发态',
 'photon': '光子', 'photons': '光子', 'spectral line': '谱线', 'spectrum': '光谱',
 'quantum number': '量子数', 'quantum numbers': '量子数', 'x ray': 'X 射线', 'x rays': 'X 射线',
 # chapter 31: nuclear physics
 'nuclear radioactivity': '核放射性', 'radioactivity': '放射性', 'radioactive': '放射性的',
 'radioactive decay': '放射性衰变', 'nuclear decay': '核衰变', 'unstable nucleus': '不稳定原子核',
 'alpha particle': 'α 粒子', 'alpha decay': 'α 衰变', 'alpha radiation': 'α 辐射',
 'beta particle': 'β 粒子', 'beta decay': 'β 衰变', 'beta radiation': 'β 辐射',
 'beta-minus decay': 'β⁻ 衰变', 'beta-plus decay': 'β⁺ 衰变', 'positron': '正电子',
 'electron capture': '电子俘获', 'gamma ray': 'γ 射线', 'gamma rays': 'γ 射线',
 'gamma decay': 'γ 衰变', 'ionizing radiation': '电离辐射', 'nonionizing radiation': '非电离辐射',
 'geiger counter': '盖革计数器', 'scintillation detector': '闪烁探测器',
 'scintillator': '闪烁体', 'photomultiplier': '光电倍增管', 'cloud chamber': '云室',
 'bubble chamber': '气泡室', 'solid-state detector': '固态探测器', 'dosimeter': '剂量计',
 'half-life': '半衰期', 'activity': '活度', 'becquerel': '贝可勒尔', 'becquerels': '贝可勒尔',
 'curie': '居里', 'decay constant': '衰变常数', 'decay rate': '衰变率',
 'binding energy': '结合能', 'mass defect': '质量亏损', 'mass-energy equivalence': '质能等价',
 'nuclear force': '核力', 'strong nuclear force': '强核力', 'strong force': '强力',
 'weak nuclear force': '弱核力', 'weak force': '弱力', 'nucleon': '核子', 'nucleons': '核子',
 'atomic mass unit': '原子质量单位', 'electron volt': '电子伏特', 'mega-electron volt': '兆电子伏特',
 'MeV': 'MeV', 'tunneling': '隧穿', 'quantum tunneling': '量子隧穿', 'barrier': '势垒',
 'nuclear reactor': '核反应堆', 'chain reaction': '链式反应', 'critical mass': '临界质量',
 'enriched uranium': '浓缩铀', 'plutonium': '钚', 'uranium': '铀',
 'radiometric dating': '放射性测年', 'carbon-14': '碳-14', 'carbon 14': '碳-14',
 'tracer': '示踪剂', 'radioactive tracer': '放射性示踪剂',
 # chapter 32: applications of nuclear physics
 'medical imaging': '医学成像', 'diagnostic': '诊断', 'radiology': '放射学',
 'computed tomography': '计算机断层扫描', 'CT scanner': 'CT 扫描仪', 'PET scan': 'PET 扫描',
 'positron emission tomography': '正电子发射断层扫描', 'magnetic resonance imaging': '磁共振成像',
 'gamma camera': 'γ 照相机', 'radiopharmaceutical': '放射性药物', 'contrast agent': '造影剂',
 'ionizing radiation': '电离辐射', 'radiation dose': '辐射剂量', 'gray': '戈瑞', 'sievert': '希沃特',
 'relative biological effectiveness': '相对生物效应', 'biological effectiveness': '生物效应',
 'free radical': '自由基', 'DNA damage': 'DNA 损伤', 'somatic effect': '躯体效应',
 'genetic effect': '遗传效应', 'stochastic effect': '随机效应', 'radiation sickness': '辐射病',
 'radiation therapy': '放射治疗', 'radiotherapy': '放射治疗', 'chemotherapy': '化学治疗',
 'brachytherapy': '近距离放射治疗', 'linear accelerator': '直线加速器', 'proton therapy': '质子治疗',
 'food irradiation': '食品辐照', 'pasteurization': '巴氏杀菌', 'sterilization': '灭菌',
 'fusion': '核聚变', 'nuclear fusion': '核聚变', 'thermonuclear': '热核的',
 'tokamak': '托卡马克', 'magnetic confinement': '磁约束', 'inertial confinement': '惯性约束',
 'plasma': '等离子体', 'deuterium': '氘', 'tritium': '氚', 'helium-3': '氦-3',
 'fission': '核裂变', 'nuclear fission': '核裂变', 'fission fragment': '裂变碎片',
 'moderator': '慢化剂', 'control rod': '控制棒', 'coolant': '冷却剂', 'breeder reactor': '增殖反应堆',
 'nuclear weapon': '核武器', 'nuclear weapons': '核武器', 'atomic bomb': '原子弹',
 'hydrogen bomb': '氢弹', 'thermonuclear weapon': '热核武器', 'fission bomb': '裂变弹',
 'fallout': '放射性沉降物', 'nuclear proliferation': '核扩散', 'critical mass': '临界质量',
 # chapter 33: particle physics
 'yukawa particle': '汤川粒子', 'pion': 'π 介子', 'meson': '介子', 'mesons': '介子',
 'heisenberg uncertainty principle': '海森堡不确定性原理', 'uncertainty principle': '不确定性原理',
 'virtual particle': '虚粒子', 'exchange particle': '交换粒子', 'force carrier': '力的载体',
 'gauge boson': '规范玻色子', 'four basic forces': '四种基本相互作用', 'basic force': '基本相互作用',
 'gravitational force': '引力', 'electromagnetic force': '电磁力', 'strong force': '强力',
 'weak force': '弱力', 'grand unified theory': '大统一理论', 'GUT': '大统一理论',
 'electroweak': '电弱', 'electroweak theory': '电弱理论', 'Higgs boson': '希格斯玻色子',
 'accelerator': '加速器', 'particle accelerator': '粒子加速器', 'cyclotron': '回旋加速器',
 'synchrotron': '同步加速器', 'linear accelerator': '直线加速器', 'collider': '对撞机',
 'antimatter': '反物质', 'antiparticle': '反粒子', 'antiparticles': '反粒子', 'positron': '正电子',
 'pair production': '成对产生', 'pair annihilation': '成对湮灭', 'annihilation': '湮灭',
 'quark': '夸克', 'quarks': '夸克', 'lepton': '轻子', 'leptons': '轻子',
 'baryon': '重子', 'baryons': '重子', 'hadron': '强子', 'hadrons': '强子',
 'gluon': '胶子', 'gluons': '胶子', 'neutrino': '中微子', 'neutrinos': '中微子',
 'muon': 'μ 子', 'tau': 'τ 子', 'electron': '电子', 'baryon number': '重子数',
 'lepton number': '轻子数', 'charge conservation': '电荷守恒', 'conservation law': '守恒定律',
 'conservation laws': '守恒定律', 'strangeness': '奇异数', 'color charge': '色荷',
 'quantum chromodynamics': '量子色动力学', 'QCD': '量子色动力学',
 'standard model': '标准模型', 'unification of forces': '力的统一',
 'Planck length': '普朗克长度', 'Planck energy': '普朗克能量', 'string theory': '弦论',
 'supersymmetry': '超对称', 'proton decay': '质子衰变', 'grand unification': '大统一',
 'weak interaction': '弱相互作用', 'strong interaction': '强相互作用',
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
            zh = fix_terms(zh)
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
