# -*- coding: utf-8 -*-
"""D36-230 batch translation driver: 36 pages of college-physics-ap-courses-2e (preface - ch4 connection)."""
import json, os, re, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, 'tools/translations')
import d36_230_engine as E
import d36_230_titles as T

BOOK = 'college-physics-ap-courses-2e'
ROOT = '/workspace'
PDIR = f'{ROOT}/data/books/{BOOK}/pages'
TDIR = f'{ROOT}/data/translations/{BOOK}'
SLUGS = open('/tmp/slugs230.txt', encoding='utf8').read().split()
assert len(SLUGS) == 36 and set(SLUGS) == set(T.TITLES)

TERMS = {
 # chapter 1
 'physics': '物理学', 'science': '科学', 'scientific method': '科学方法',
 'theory': '理论', 'scientific theory': '科学理论', 'law': '定律', 'scientific law': '科学定律',
 'hypothesis': '假说', 'experiment': '实验', 'observation': '观察', 'measurement': '测量',
 'physical quantity': '物理量', 'physical quantities': '物理量', 'unit': '单位', 'units': '单位',
 'SI unit': '国际单位制单位', 'SI units': '国际单位制单位', 'metric system': '公制',
 'meter': '米', 'meters': '米', 'kilogram': '千克', 'kilograms': '千克',
 'second': '秒', 'seconds': '秒', 'ampere': '安培', 'kelvin': '开尔文',
 'mole': '摩尔', 'candela': '坎德拉', 'derived unit': '导出单位', 'base unit': '基本单位',
 'prefix': '前缀', 'accuracy': '准确度', 'precision': '精密度', 'significant figure': '有效数字',
 'significant figures': '有效数字', 'uncertainty': '不确定度', 'experimental uncertainty': '实验不确定度',
 'percent uncertainty': '百分不确定度', 'approximate': '近似', 'approximation': '近似',
 'order of magnitude': '数量级', 'dimensional analysis': '量纲分析', 'dimension': '量纲',
 'conversion factor': '换算因子', 'scientific notation': '科学记数法',
 # chapter 2
 'kinematics': '运动学', 'dynamics': '动力学', 'motion': '运动', 'position': '位置',
 'displacement': '位移', 'distance': '路程', 'vector': '矢量', 'vectors': '矢量',
 'scalar': '标量', 'scalars': '标量', 'magnitude': '大小', 'direction': '方向',
 'coordinate system': '坐标系', 'rectangular coordinate system': '直角坐标系',
 'Cartesian coordinate system': '笛卡尔坐标系', 'origin': '原点', 'axis': '轴',
 'horizontal': '水平', 'vertical': '竖直', 'x-axis': 'x 轴', 'y-axis': 'y 轴',
 'time': '时间', 'velocity': '速度', 'velocities': '速度', 'speed': '速率',
 'average velocity': '平均速度', 'average speed': '平均速率', 'instantaneous velocity': '瞬时速度',
 'instantaneous speed': '瞬时速率', 'acceleration': '加速度', 'average acceleration': '平均加速度',
 'instantaneous acceleration': '瞬时加速度', 'constant acceleration': '恒定加速度',
 'uniform acceleration': '匀加速度', 'deceleration': '减速度', 'free fall': '自由落体',
 'free-fall': '自由落体', 'gravity': '重力', 'acceleration due to gravity': '重力加速度',
 'air resistance': '空气阻力', 'drag': '阻力', 'terminal velocity': '收尾速度',
 'equation of motion': '运动方程', 'kinematic equation': '运动学方程',
 'initial velocity': '初速度', 'final velocity': '末速度', 'initial position': '初位置',
 'final position': '末位置', 'elapsed time': '经过时间', 'problem-solving': '解题',
 'strategy': '策略', 'solution': '解', 'check': '检验', 'graph': '图像', 'graphical analysis': '图像分析',
 'slope': '斜率', 'intercept': '截距', 'area under the curve': '曲线下面积',
 # chapter 3
 'two-dimensional motion': '二维运动', 'projectile': '抛体', 'projectile motion': '抛体运动',
 'trajectory': '轨迹', 'range': '射程', 'maximum height': '最大高度',
 'launch angle': '发射角', 'initial speed': '初速率', 'horizontal component': '水平分量',
 'vertical component': '竖直分量', 'resultant': '合矢量', 'resultant vector': '合矢量',
 'vector addition': '矢量加法', 'vector subtraction': '矢量减法',
 'head-to-tail method': '首尾相接法', 'parallelogram method': '平行四边形法',
 'component': '分量', 'components': '分量', 'resolution of a vector': '矢量分解',
 'unit vector': '单位矢量', 'addition of velocities': '速度的合成',
 'relative velocity': '相对速度', 'Galilean transformation': '伽利略变换',
 'wind velocity': '风速', 'current': '水流', 'crossing a river': '渡河',
 # chapter 4 connection
 'force': '力', 'net force': '合力', 'Newton': '牛顿', 'mass': '质量', 'weight': '重量',
 'inertia': '惯性', 'friction': '摩擦', 'normal force': '支持力', 'tension': '张力',
 'equilibrium': '平衡', 'free-body diagram': '受力分析图',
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
