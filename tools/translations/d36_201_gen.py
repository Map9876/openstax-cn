# -*- coding: utf-8 -*-
"""D36-201: Chinese page/translation layers for 36 college-physics slugs (ch30.6-33.3)."""
import json, os, re, sys, glob, html, collections

sys.path.insert(0, 'tools/translations')
import d36_183_engine as E
import d36_183_titles as T
import d36_200_lex as L

BOOK = 'college-physics'
ROOT = '/workspace'
PDIR = os.path.join(ROOT, 'data/books', BOOK, 'pages')
TDIR = os.path.join(ROOT, 'data/translations', BOOK)
SLUGS = open('/tmp/d36_201_slugs.txt', encoding='utf8').read().split()
assert len(SLUGS) == 36

TITLES = {
 '30-6-the-wave-nature-of-matter-causes-quantization': '30.6 物质的波动性导致量子化',
 '30-7-patterns-in-spectra-reveal-more-quantization': '30.7 光谱图样揭示更多量子化现象',
 '30-8-quantum-numbers-and-rules': '30.8 量子数与规则',
 '30-9-the-pauli-exclusion-principle': '30.9 泡利不相容原理',
 '30-glossary': '第 30 章 术语表',
 '30-section-summary': '第 30 章 本节小结',
 '30-conceptual-questions': '第 30 章 概念题',
 '30-problems-exercises': '第 30 章 习题与练习',
 '31-introduction-to-radioactivity-and-nuclear-physics': '第 31 章 放射性与核物理导论',
 '31-1-nuclear-radioactivity': '31.1 核放射性',
 '31-2-radiation-detection-and-detectors': '31.2 辐射探测与探测器',
 '31-3-substructure-of-the-nucleus': '31.3 原子核的亚结构',
 '31-4-nuclear-decay-and-conservation-laws': '31.4 核衰变与守恒定律',
 '31-5-half-life-and-activity': '31.5 半衰期与活度',
 '31-6-binding-energy': '31.6 结合能',
 '31-7-tunneling': '31.7 隧穿',
 '31-glossary': '第 31 章 术语表',
 '31-section-summary': '第 31 章 本节小结',
 '31-conceptual-questions': '第 31 章 概念题',
 '31-problems-exercises': '第 31 章 习题与练习',
 '32-introduction-to-applications-of-nuclear-physics': '第 32 章 核物理应用导论',
 '32-1-medical-imaging-and-diagnostics': '32.1 医学成像与诊断',
 '32-2-biological-effects-of-ionizing-radiation': '32.2 电离辐射的生物效应',
 '32-3-therapeutic-uses-of-ionizing-radiation': '32.3 电离辐射的治疗用途',
 '32-4-food-irradiation': '32.4 食品辐照',
 '32-5-fusion': '32.5 核聚变',
 '32-6-fission': '32.6 核裂变',
 '32-7-nuclear-weapons': '32.7 核武器',
 '32-glossary': '第 32 章 术语表',
 '32-section-summary': '第 32 章 本节小结',
 '32-conceptual-questions': '第 32 章 概念题',
 '32-problems-exercises': '第 32 章 习题与练习',
 '33-introduction-to-particle-physics': '第 33 章 粒子物理导论',
 '33-1-the-yukawa-particle-and-the-heisenberg-uncertainty-principle-revisited': '33.1 汤川粒子与海森堡不确定性原理再探',
 '33-2-the-four-basic-forces': '33.2 四种基本相互作用',
 '33-3-accelerators-create-matter-from-energy': '33.3 加速器由能量产生物质',
}
assert set(TITLES) == set(SLUGS)

L.SENT.update({'what are the allowed directions?': '允许的方向有哪些？', 'intrinsic spin': '内禀自旋', 'stern-gerlach experiment': '斯特恩-盖拉赫实验', 'multiple-electron atoms': '多电子原子', 'pauli exclusion principle': '泡利不相容原理', 'collisions': '碰撞', 'beta decay': 'β 衰变', 'alpha decay': 'α 衰变', 'gamma decay': 'γ 衰变', 'radioactive dating game': '放射性测年游戏', 'nuclear fission': '核裂变', 'misconception alert: activity vs. dose': '常见误解提示：活度与剂量', 'radiation protection': '辐射防护', 'risk versus benefit': '风险与收益'})

def latin4(z):
    return len(re.findall(r'[A-Za-z]{4,}', clean(z).replace('nbsp', '')))
clean = E.clean_text
norm = E.norm
VER = E.VER_SENT

# Build translation memory from all previously translated books
BLK_ZH = collections.defaultdict(collections.Counter)
PLAIN_ZH = collections.defaultdict(collections.Counter)
for p in sorted(glob.glob(f'data/translations/{BOOK}/*.json')):
    slug = os.path.basename(p)[:-5]
    if slug in SLUGS: continue
    fp = os.path.join(PDIR, slug + '.json')
    if not os.path.exists(fp): continue
    try:
        d = json.load(open(p, encoding='utf8'))
        pg = json.load(open(fp, encoding='utf8'))
    except Exception: continue
    by = {b['id']: b['en'] for b in pg['blocks']}
    for k, v in d.get('blocks', {}).items():
        if k not in by or not isinstance(v, str): continue
        if not re.search(r'[\u4e00-\u9fff]', v) or latin4(v) > 8: continue
        en = by[k]
        BLK_ZH[(k, en)][v] += 1
        PLAIN_ZH[norm(en)][v] += 1
BLK_ZH = {k: c.most_common(1)[0][0] for k, c in BLK_ZH.items()}
PLAIN_ZH = {k: c.most_common(1)[0][0] for k, c in PLAIN_ZH.items()}

# Additional terminology-aware word substitutions (longest first) for residual English clauses
EXTRA = {
 'orbital':'原子轨道','orbitals':'原子轨道','angular momentum':'角动量',
 'spin':'自旋','quantum number':'量子数','quantum numbers':'量子数',
 'radioactivity':'放射性','radioactive decay':'放射性衰变','radioactive':'放射性的',
 'half-life':'半衰期','activity':'活度','binding energy':'结合能',
 'alpha particle':'α 粒子','alpha particles':'α 粒子','beta particle':'β 粒子',
 'beta particles':'β 粒子','gamma ray':'γ 射线','gamma rays':'γ 射线',
 'positron':'正电子','positrons':'正电子','neutrino':'中微子','neutrinos':'中微子',
 'fission':'裂变','fusion':'聚变','tunneling':'隧穿','barrier':'势垒',
 'ionizing radiation':'电离辐射','nucleus':'原子核','nuclei':'原子核',
 'isotope':'同位素','isotopes':'同位素','nuclide':'核素','nucleons':'核子','nucleon':'核子',
 'decay':'衰变','decays':'衰变','decayed':'衰变的','decaying':'衰变',
 'proton':'质子','protons':'质子','neutron':'中子','neutrons':'中子',
 'electron':'电子','electrons':'电子','photon':'光子','photons':'光子',
 'meson':'介子','mesons':'介子','pion':'π 介子','quark':'夸克','quarks':'夸克',
 'lepton':'轻子','leptons':'轻子','boson':'玻色子','fermion':'费米子',
 'accelerator':'加速器','accelerators':'加速器','detector':'探测器','detectors':'探测器',
 'radiation':'辐射','dose':'剂量','shielding':'屏蔽','reactor':'反应堆',
 'uranium':'铀','plutonium':'钚','deuterium':'氘','tritium':'氚',
 'critical mass':'临界质量','chain reaction':'链式反应','moderator':'慢化剂',
 'medical imaging':'医学成像','radiotracer':'放射性示踪剂','tracer':'示踪剂',
 'tomography':'断层扫描','radiotherapy':'放射治疗','sterilization':'灭菌',
 'mutation':'突变','mutations':'突变','cancer':'癌症','dna':'DNA',
 'energy level':'能级','energy levels':'能级','excited state':'激发态','ground state':'基态',
 'spectra':'光谱','spectrum':'光谱','wavelength':'波长','frequency':'频率',
 'momentum':'动量','charge':'电荷','mass':'质量','energy':'能量',
 'uncertainty principle':'不确定性原理','heisenberg':'海森堡','bohr':'玻尔',
 'pauli':'泡利','yukawa':'汤川','einstein':'爱因斯坦',
 'strong nuclear force':'强核力','weak nuclear force':'弱核力',
 'electromagnetic force':'电磁力','gravitational force':'引力',
 'elementary particle':'基本粒子','elementary particles':'基本粒子',
 'virtual particle':'虚粒子','virtual particles':'虚粒子',
}
EXTRA_RE = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in sorted(EXTRA, key=len, reverse=True)) + r')(?![A-Za-z])')

def translate_seg(seg, title_zh=''):
    e = seg.strip()
    if not re.search(r'[A-Za-z]', e): return e
    low = e.lower()
    if title_zh and low == title_zh.lower(): return title_zh
    for tab in (PLAIN_ZH, L.SENT, VER):
        key = norm(e).lower() if tab is not PLAIN_ZH else norm(e)
        hit = tab.get(key) or tab.get(e)
        if hit and latin4(hit) <= 8: return hit
    parts = E.SENT_RE.split(norm(e))
    if len(parts) > 1:
        out = []
        for part in parts:
            key = part.strip().lower()
            hit = L.SENT.get(key) or VER.get(key) or PLAIN_ZH.get(part.strip())
            out.append(hit if hit and latin4(hit) <= 8 else E.translate_clause(part))
        return ' '.join(out)
    return E.translate_clause(e)

def translate_block(b, title_zh):
    en, bid, tag = b['en'], b['id'], b['tag']
    plain = norm(en)
    if bid.startswith('title-') or (tag == 'h2' and 'data-type="document-title"' in en):
        return E.apply_title(en, title_zh)
    if (bid, en) in BLK_ZH:
        z = BLK_ZH[(bid, en)]
        if latin4(z) < 4: return z
    if plain in PLAIN_ZH:
        z = PLAIN_ZH[plain]
        if latin4(z) < 4: return z
    low = plain.lower()
    if low in VER and latin4(VER[low]) <= 8: return VER[low]
    if low in L.SENT and latin4(L.SENT[low]) <= 8:
        return E.apply_title(en, L.SENT[low]) if tag in ('h2', 'h3', 'h4') else L.SENT[low]
    if tag in ('h2', 'h3', 'h4'):
        if plain in T.LABELS or low in T.LABELS:
            return E.apply_title(en, T.LABELS.get(plain) or T.LABELS.get(low))
        m = re.fullmatch(r'(?:Chapter\s+)?(\d+)', plain.strip())
        if m: return E.apply_title(en, '第 ' + m.group(1) + ' 章')
        m = re.fullmatch(r'Objective\s+(\d+):?\s*(.*)', plain.strip(), re.I)
        if m: return E.apply_title(en, f'目标 {m.group(1)}：{translate_seg(m.group(2), title_zh)}')
        m = re.fullmatch(r'Example\s*(\d+\.\d+)?', plain.strip(), re.I)
        if m: return E.apply_title(en, '例' + (' ' + m.group(1) if m.group(1) else ''))
        m = re.fullmatch(r'Try It\s*#?(\d+)?', plain.strip(), re.I)
        if m: return E.apply_title(en, '试一试' + (' #' + m.group(1) if m.group(1) else ''))
        m = re.fullmatch(r'Figure\s*(\d+\.\d+)?', plain.strip(), re.I)
        if m: return E.apply_title(en, '图' + (' ' + m.group(1) if m.group(1) else ''))
        return E.apply_title(en, translate_seg(plain, title_zh))
    zh = E.replace_text(en, lambda s: translate_seg(s, title_zh))
    if latin4(zh) >= 4:
        zh2 = E.localize_attrs(E.translate_plain(plain))
        if latin4(zh2) < latin4(zh): zh = zh2
    zh = E.localize_attrs(zh)
    if 'os-figure' in en or 'os-caption' in en or 'figcaption' in en:
        def tr_inner(mm):
            return mm.group(1) + translate_seg(html.unescape(mm.group(2)), title_zh) + mm.group(3)
        for t in ('figcaption', 'span class="os-caption"', 'span class="os-caption-title"', 'span class="os-caption-container"'):
            if t.startswith('span'):
                pat = r'(<' + t + r'[^>]*>)([\s\S]*?)(</span>)'
            else:
                pat = r'(<' + t + r'[^>]*>)([\s\S]*?)(</' + t + r'>)'
            zh = re.sub(pat, tr_inner, zh)
    if latin4(zh) >= 4 and re.search(r'[\u4e00-\u9fff]', clean(zh)):
        z = E.strip_english(zh)
        if z.count('<math') == zh.count('<math') and z.count('<img') == zh.count('<img') and latin4(z) < latin4(zh):
            zh = z
    return E.polish(zh)

def main():
    os.makedirs(TDIR, exist_ok=True)
    report = []
    for slug in SLUGS:
        title_zh = TITLES[slug]
        pp = os.path.join(PDIR, slug + '.json')
        page = json.load(open(pp, encoding='utf8'))
        trp = os.path.join(TDIR, slug + '.json')
        existing = json.load(open(trp, encoding='utf8')) if os.path.exists(trp) else None
        if existing and page['status'] == 'translated' and set(existing.get('blocks', {})) == {b['id'] for b in page['blocks']}:
            report.append((slug, len(page['blocks']), 0, 0, 'kept'))
            continue
        page['title']['zh'] = title_zh
        blocks = {}
        for blk in page['blocks']:
            zh = translate_block(blk, title_zh)
            blocks[blk['id']] = zh
            blk['zh'] = zh
            blk['text_zh'] = clean(zh)
        page['status'] = 'translated'
        json.dump(page, open(pp, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
        json.dump({'title_zh': title_zh, 'blocks': blocks}, open(trp, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
        all_zh = ' '.join(clean(z) for z in blocks.values())
        report.append((slug, len(blocks), latin4(all_zh), sum(1 for z in blocks.values() if not re.search(r'[\u4e00-\u9fff]', clean(z))), 'new'))

    regp = os.path.join(ROOT, 'data/registry/books.json')
    reg = json.load(open(regp, encoding='utf8'))
    for b in reg['books']:
        if b['slug'] == BOOK: b['translated_pages'] = 396
    json.dump(reg, open(regp, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
    tocp = os.path.join(os.path.dirname(PDIR), 'toc.json')
    toc = json.load(open(tocp, encoding='utf8'))
    toc['translated_pages'] = 396
    json.dump(toc, open(tocp, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
    for slug, n, lat, noch, mode in report:
        print(f'{slug:78s} {n:4d} blocks, Latin4 {lat:4d}, no-Chinese {noch:3d} [{mode}]')
    print('TOTAL', sum(r[1] for r in report), 'blocks,', sum(r[2] for r in report), 'residual Latin4')

if __name__ == '__main__':
    main()
