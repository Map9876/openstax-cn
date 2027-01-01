# -*- coding: utf-8 -*-
"""D36-225 batch translation driver: 36 pages of college-physics-ap-courses (ch25 end - ch28.3)."""
import json, os, re, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, 'tools/translations')
import d36_225_engine as E
import d36_225_titles as T

BOOK = 'college-physics-ap-courses'
ROOT = '/workspace'
PDIR = f'{ROOT}/data/books/{BOOK}/pages'
TDIR = f'{ROOT}/data/translations/{BOOK}'
SLUGS = open('/tmp/slugs225.txt', encoding='utf8').read().split()
assert len(SLUGS) == 36 and set(SLUGS) == set(T.TITLES)

TERMS = {
 # chapter 25: geometric optics
 'converging lens': '会聚透镜', 'converging mirror': '会聚镜', 'diverging lens': '发散透镜',
 'convex lens': '凸透镜', 'concave lens': '凹透镜', 'focal length': '焦距', 'focal point': '焦点',
 'focal plane': '焦平面', 'image distance': '像距', 'object distance': '物距',
 'magnification': '放大率', 'real image': '实像', 'virtual image': '虚像',
 'index of refraction': '折射率', 'refractive index': '折射率', 'law of refraction': '折射定律',
 'snell’s law': '斯涅尔定律', "snell's law": '斯涅尔定律', 'law of reflection': '反射定律',
 'total internal reflection': '全内反射', 'critical angle': '临界角',
 'angle of incidence': '入射角', 'angle of reflection': '反射角', 'angle of refraction': '折射角',
 'dispersion': '色散', 'prism': '棱镜', 'prisms': '棱镜', 'rainbow': '彩虹',
 'thin lens equation': '薄透镜方程', 'mirror equation': '镜面方程',
 'spherical aberration': '球面像差', 'chromatic aberration': '色差',
 # chapter 26: vision and optical instruments
 'accommodation': '调节', 'presbyopia': '老视', 'myopia': '近视', 'hyperopia': '远视',
 'farsightedness': '远视', 'nearsightedness': '近视', 'astigmatism': '散光',
 'diopter': '屈光度', 'refractive power': '屈光力', 'corrective lens': '矫正透镜',
 'contact lens': '隐形眼镜', 'cataract': '白内障', 'retina': '视网膜', 'cornea': '角膜',
 'pupil': '瞳孔', 'iris': '虹膜', 'lens of the eye': '眼球晶状体', 'rod': '视杆细胞',
 'cone': '视锥细胞', 'rods': '视杆细胞', 'cones': '视锥细胞',
 'color vision': '色觉', 'trichromatic': '三色', 'color blindness': '色盲',
 'microscope': '显微镜', 'compound microscope': '复式显微镜', 'objective': '物镜',
 'eyepiece': '目镜', 'ocular': '目镜', 'angular magnification': '角放大率',
 'telescope': '望远镜', 'astronomical telescope': '天文望远镜', 'reflecting telescope': '反射望远镜',
 'refracting telescope': '折射望远镜', 'keplerian telescope': '开普勒望远镜',
 'galilean telescope': '伽利略望远镜', 'resolution': '分辨率', 'aberration': '像差',
 'spherical aberration': '球面像差', 'chromatic aberration': '色差', 'coma': '彗差',
 'distortion': '畸变', 'field curvature': '场曲', 'paraxial': '近轴的',
 # chapter 27: wave optics
 'interference': '干涉', 'constructive interference': '相长干涉', 'destructive interference': '相消干涉',
 'diffraction': '衍射', 'huygens’s principle': '惠更斯原理', "huygens's principle": '惠更斯原理',
 'double slit': '双缝', 'single slit': '单缝', 'multiple slit': '多缝',
 'diffraction grating': '衍射光栅', 'grating': '光栅', 'slit separation': '缝间距',
 'slit width': '缝宽', 'path length difference': '光程差', 'order': '级次',
 'rayleigh criterion': '瑞利判据', 'angular resolution': '角分辨率', 'resolution limit': '分辨极限',
 'thin film': '薄膜', 'thin film interference': '薄膜干涉', 'phase shift': '相移',
 'polarization': '偏振', 'polarizer': '起偏器', 'analyzer': '检偏器',
 'brewster’s angle': '布儒斯特角', "brewster's angle": '布儒斯特角',
 'malus’s law': '马吕斯定律', "malus's law": '马吕斯定律',
 'unpolarized light': '非偏振光', 'polarized light': '偏振光',
 'electromagnetic wave': '电磁波', 'wavelength': '波长', 'frequency': '频率', 'amplitude': '振幅',
 'intensity': '强度', 'phase': '相位', 'coherent': '相干的', 'incoherent': '非相干的',
 'wavefront': '波前', 'wave front': '波前', 'wavenumber': '波数',
 'microscopy': '显微术', 'confocal': '共聚焦', 'fluorescence': '荧光',
 # chapter 28: special relativity
 'special relativity': '狭义相对论', 'general relativity': '广义相对论',
 'postulate': '假设', 'principle of relativity': '相对性原理',
 'inertial frame': '惯性参考系', 'inertial reference frame': '惯性参考系',
 'reference frame': '参考系', 'event': '事件', 'simultaneity': '同时性',
 'simultaneous': '同时的', 'time dilation': '时间膨胀', 'proper time': '固有时',
 'proper length': '固有长度', 'length contraction': '长度收缩', 'Lorentz factor': '洛伦兹因子',
 'Lorentz transformation': '洛伦兹变换', 'Galilean transformation': '伽利略变换',
 'gamma': 'γ', 'speed of light': '光速', 'relativistic': '相对论的',
 'rest mass': '静止质量', 'rest energy': '静止能量', 'muon': 'μ 子', 'muons': 'μ 子',
 'light clock': '光钟', 'moving clock': '运动时钟', 'contracted': '收缩的',
}
TERM_RE = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in sorted(TERMS, key=len, reverse=True)) + r')(?![A-Za-z])')

def fix_terms(zh):
    s, protected = E.stash_protect(zh)
    out = []
    for seg in re.split(r'(<[^>]+>)', s):
        if seg.startswith('<') or seg.startswith('\x03'):
            out.append(seg)
        else:
            out.append(TERM_RE.sub(lambda m: TERMS[m.group(0).lower()] if m.group(0).lower() in TERMS else TERMS.get(m.group(0), m.group(0)), seg))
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
