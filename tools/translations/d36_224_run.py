# -*- coding: utf-8 -*-
"""D36-224 batch translation driver: 36 pages of college-physics-ap-courses (ch23-25)."""
import json, os, re, sys, html
sys.path.insert(0, 'tools/translations')
import d36_224_engine as E
import d36_224_titles as T

BOOK = 'college-physics-ap-courses'
ROOT = '/workspace'
PDIR = f'{ROOT}/data/books/{BOOK}/pages'
TDIR = f'{ROOT}/data/translations/{BOOK}'
SLUGS = open('/tmp/slugs224.txt', encoding='utf8').read().split()
assert len(SLUGS) == 36 and set(SLUGS) == set(T.TITLES)

TERMS = {
 # chapter 23: electromagnetic induction
 'induced emf': '感应电动势', 'induced electromotive force': '感应电动势',
 'magnetic flux': '磁通量', 'flux': '磁通量', 'weber': '韦伯', 'tesla': '特斯拉',
 'faraday’s law': '法拉第定律', "faraday's law": '法拉第定律',
 'faraday’s law of induction': '法拉第感应定律', "faraday's law of induction": '法拉第感应定律',
 'lenz’s law': '楞次定律', "lenz's law": '楞次定律',
 'motional emf': '动生电动势', 'magnetic force': '磁力', 'lorentz force': '洛伦兹力',
 'eddy current': '涡流', 'eddy currents': '涡流', 'magnetic damping': '磁阻尼',
 'electric generator': '发电机', 'generator': '发电机', 'alternator': '交流发电机',
 'turbine': '涡轮机', 'commutator': '换向器', 'brush': '电刷', 'slip ring': '滑环',
 'back emf': '反电动势', 'back electromotive force': '反电动势', 'motor': '电动机',
 'transformer': '变压器', 'primary coil': '原线圈', 'secondary coil': '副线圈',
 'primary winding': '原绕组', 'secondary winding': '副绕组', 'step-up transformer': '升压变压器',
 'step-down transformer': '降压变压器', 'turns ratio': '匝数比', 'iron core': '铁芯',
 'electrical safety': '用电安全', 'ground fault circuit interrupter': '接地故障断路器',
 'gcfi': 'GFCI', 'circuit breaker': '断路器', 'fuse': '保险丝', 'grounding': '接地',
 'ground wire': '接地线', 'short circuit': '短路', 'shock hazard': '触电危害',
 'thermal hazard': '热危害', 'electrocution': '电击致死', 'arc': '电弧',
 'inductance': '电感', 'inductor': '电感器', 'self-inductance': '自感',
 'mutual inductance': '互感', 'henry': '亨利', 'rl circuit': 'RL 电路',
 'time constant': '时间常数', 'reactance': '电抗', 'inductive reactance': '感抗',
 'capacitive reactance': '容抗', 'impedance': '阻抗', 'resonance': '谐振',
 'resonant frequency': '谐振频率', 'rms': '有效值', 'root mean square': '均方根',
 'phase angle': '相位角', 'power factor': '功率因数', 'ac circuit': '交流电路',
 'alternating current': '交流电', 'direct current': '直流电', 'emf': '电动势',
 'voltage': '电压', 'current': '电流', 'resistance': '电阻', 'resistor': '电阻器',
 'capacitor': '电容器', 'capacitance': '电容', 'magnetic field': '磁场',
 'solenoid': '螺线管', 'magnetic field line': '磁感线', 'right hand rule': '右手定则',
 'right-hand rule': '右手定则', 'magnetic dipole': '磁偶极子',
 # chapter 24: electromagnetic waves
 'maxwell’s equations': '麦克斯韦方程组', "maxwell's equations": '麦克斯韦方程组',
 'displacement current': '位移电流', 'gauss’s law': '高斯定律', "gauss's law": '高斯定律',
 'ampere’s law': '安培定律', "ampere's law": '安培定律', 'faraday’s law': '法拉第定律',
 'electromagnetic wave': '电磁波', 'electromagnetic spectrum': '电磁波谱',
 'speed of light': '光速', 'hertz': '赫兹', 'wavelength': '波长', 'frequency': '频率',
 'amplitude': '振幅', 'intensity': '强度', 'poynting vector': '坡印廷矢量',
 'radiation pressure': '辐射压强', 'gamma ray': 'γ 射线', 'gamma rays': 'γ 射线',
 'x-ray': 'X 射线', 'x-rays': 'X 射线', 'ultraviolet': '紫外线', 'visible light': '可见光',
 'infrared': '红外线', 'microwave': '微波', 'microwaves': '微波', 'radio wave': '无线电波',
 'radio waves': '无线电波', 'polarization': '偏振', 'transverse wave': '横波',
 'electric field': '电场', 'charge': '电荷', 'photon': '光子', 'quantum': '量子',
 'oscillating': '振荡的', 'antenna': '天线', 'broadcast': '广播',
 # chapter 25: geometric optics
 'ray': '光线', 'light ray': '光线', 'geometrical optics': '几何光学', 'geometric optics': '几何光学',
 'law of reflection': '反射定律', 'law of refraction': '折射定律', 'snell’s law': '斯涅尔定律',
 "snell's law": '斯涅尔定律', 'index of refraction': '折射率', 'refractive index': '折射率',
 'total internal reflection': '全内反射', 'critical angle': '临界角',
 'dispersion': '色散', 'rainbow': '彩虹', 'prism': '棱镜', 'prisms': '棱镜',
 'lens': '透镜', 'convex lens': '凸透镜', 'concave lens': '凹透镜', 'converging lens': '会聚透镜',
 'diverging lens': '发散透镜', 'focal length': '焦距', 'focal point': '焦点',
 'image distance': '像距', 'object distance': '物距', 'magnification': '放大率',
 'real image': '实像', 'virtual image': '虚像', 'upright': '正立的', 'inverted': '倒立的',
 'mirror': '镜面', 'plane mirror': '平面镜', 'concave mirror': '凹面镜', 'convex mirror': '凸面镜',
 'spherical mirror': '球面镜', 'radius of curvature': '曲率半径', 'optical fiber': '光导纤维',
 'fiber optic': '光纤', 'aberration': '像差', 'chromatic aberration': '色差',
 'angle of incidence': '入射角', 'angle of reflection': '反射角', 'angle of refraction': '折射角',
 'normal line': '法线', 'incident ray': '入射光线', 'reflected ray': '反射光线',
 'refracted ray': '折射光线', 'transparent': '透明的', 'medium': '介质',
 'speed of light in vacuum': '真空中的光速',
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
    with ThreadPoolExecutor(max_workers=24) as ex:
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
            print(f'{slug:72s} skipped (already translated)', flush=True)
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

def polish_final(zh):
    zh = E.polish(zh)
    zh = fix_terms(zh)
    return zh

if __name__ == '__main__':
    main()
