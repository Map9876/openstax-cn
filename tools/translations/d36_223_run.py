# -*- coding: utf-8 -*-
"""D36-223 batch translation driver: 36 pages of college-physics-ap-courses (ch20-22)."""
import json, os, re, sys, html
sys.path.insert(0, 'tools/translations')
import d36_223_engine as E
import d36_223_titles as T

BOOK = 'college-physics-ap-courses'
ROOT = '/workspace'
PDIR = f'{ROOT}/data/books/{BOOK}/pages'
TDIR = f'{ROOT}/data/translations/{BOOK}'
SLUGS = open('/tmp/slugs223.txt', encoding='utf8').read().split()
assert len(SLUGS) == 36 and set(SLUGS) == set(T.TITLES)

TERMS = {
 # chapter 20: electric current, resistance, circuits
 'electric current': '电流', 'current': '电流', 'direct current': '直流电', 'alternating current': '交流电',
 'voltage': '电压', 'electric potential': '电势', 'potential difference': '电势差', 'electromotive force': '电动势',
 'resistance': '电阻', 'resistivity': '电阻率', 'resistor': '电阻器', 'conductor': '导体', 'insulator': '绝缘体',
 'ohm’s law': '欧姆定律', "ohm's law": '欧姆定律', 'ohm': '欧姆', 'ampere': '安培', 'volt': '伏特',
 'watt': '瓦特', 'joule': '焦耳', 'coulomb': '库仑', 'electric power': '电功率', 'capacitor': '电容器',
 'capacitance': '电容', 'dielectric': '电介质', 'series': '串联', 'parallel': '并联',
 'thermal hazard': '热危害', 'shock hazard': '触电危害', 'short circuit': '短路', 'fuse': '保险丝',
 'circuit breaker': '断路器', 'ground fault': '接地故障', 'electrocution': '电击致死', 'heart fibrillation': '心室颤动',
 'electrocardiogram': '心电图', 'electrocardiograph': '心电图仪', 'nerve conduction': '神经传导',
 'action potential': '动作电位', 'myelin': '髓鞘', 'electrolyte': '电解质', 'ion': '离子',
 'electric field': '电场', 'electric charge': '电荷', 'charge': '电荷', 'electron': '电子', 'proton': '质子',
 'drift velocity': '漂移速度', 'free electron': '自由电子', 'temperature coefficient': '温度系数',
 'superconductor': '超导体', 'semiconductor': '半导体', 'thermistor': '热敏电阻',
 # chapter 21: DC circuits
 'kirchhoff’s rules': '基尔霍夫定律', "kirchhoff's rules": '基尔霍夫定律',
 'junction rule': '结点定律', 'loop rule': '回路定律', 'junction': '结点', 'branch': '支路', 'loop': '回路',
 'terminal voltage': '端电压', 'internal resistance': '内阻', 'emf': '电动势', 'battery': '电池',
 'voltmeter': '电压表', 'ammeter': '电流表', 'galvanometer': '检流计', 'null measurement': '零示法测量',
 'wheatstone bridge': '惠斯通电桥', 'potentiometer': '电位差计', 'standard cell': '标准电池',
 'rc circuit': 'RC 电路', 'time constant': '时间常数', 'charging': '充电', 'discharging': '放电',
 'resistors in series': '串联电阻', 'resistors in parallel': '并联电阻', 'equivalent resistance': '等效电阻',
 'voltage drop': '电压降', 'current density': '电流密度', 'power dissipation': '功率耗散',
 'load': '负载', 'source': '电源', 'circuit': '电路', 'switch': '开关', 'ground': '接地',
 'electrical safety': '用电安全', 'resistance box': '电阻箱', 'calibration': '校准',
 'sensitivity': '灵敏度', 'shunt resistance': '分流电阻', 'series resistance': '串联电阻',
 'displacement current': '位移电流', 'transient': '暂态',
 # chapter 22: magnetism
 'magnet': '磁体', 'magnetic pole': '磁极', 'north pole': '北极', 'south pole': '南极',
 'magnetic field': '磁场', 'magnetic field line': '磁感线', 'magnetic field strength': '磁场强度',
 'magnetic flux': '磁通量', 'ferromagnet': '铁磁体', 'ferromagnetic': '铁磁性的',
 'electromagnet': '电磁体', 'solenoid': '螺线管', 'magnetic domain': '磁畴', 'hysteresis': '磁滞',
 'curie temperature': '居里温度', 'paramagnet': '顺磁体', 'diamagnet': '抗磁体',
 'magnetic force': '磁力', 'lorentz force': '洛伦兹力', 'right hand rule': '右手定则',
 'right-hand rule': '右手定则', 'hall effect': '霍尔效应', 'hall voltage': '霍尔电压',
 'magnetic flux density': '磁通密度', 'tesla': '特斯拉', 'gauss': '高斯', 'weber': '韦伯',
 'ampere’s law': '安培定律', "ampere's law": '安培定律', 'permeability': '磁导率',
 'torque': '力矩', 'magnetic dipole moment': '磁偶极矩', 'magnetic moment': '磁矩',
 'electric motor': '电动机', 'motor': '电动机', 'meter': '电表', 'galvanometer': '检流计',
 'cathode ray tube': '阴极射线管', 'mass spectrometer': '质谱仪', 'cyclotron': '回旋加速器',
 'velocity selector': '速度选择器', 'magnetic confinement': '磁约束', 'tokamak': '托卡马克',
 'parallel conductors': '平行导体', '-current-': '-电流-', 'magnetohydrodynamic': '磁流体动力学的',
 'magnetic resonance imaging': '磁共振成像', 'mri': 'MRI', 'magnetic tape': '磁带',
 'hard drive': '硬盘', 'compass': '指南针', 'lodestone': '天然磁石', 'magnetite': '磁铁矿',
 'breaking force': '断裂力', 'electron beam': '电子束', 'charge-to-mass ratio': '荷质比',
 'cross product': '叉积', 'vector product': '矢量积', 'solenoidal': '螺线管的',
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
