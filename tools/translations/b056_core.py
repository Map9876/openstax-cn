# -*- coding: utf-8 -*-
"""B056 翻译核心：精确文本节点替换，完整保留 HTML/MathML 与图片资源。"""
import re, sys, html as H
sys.path.insert(0, 'tools/translations')
from helpers import save, load_page
from fig_helpers import localize_fig

def _nodes(en):
    return [p for p in re.split(r'(<[^>]+>)', en) if p and not p.startswith('<')]

def _nodes(en):
    # 仅文本节点（不含标签内部属性），保留标签与结构
    return [p for p in re.split(r'(<[^>]+>)', en) if p and not p.startswith('<')]

def tr(en, pairs):
    """跨文本节点按最长精确匹配替换，保留全部 HTML/MathML 标签；译文直接替换匹配区间。"""
    ps = re.split(r'(<[^>]+>)', en)
    idx = [i for i, p in enumerate(ps) if p and not p.startswith('<')]
    if not idx: return en
    S = ''.join(ps[i] for i in idx)
    sp = [0]
    for i in idx: sp.append(sp[-1] + len(ps[i]))
    changes = []
    for a, b in sorted(pairs, key=lambda x: -len(x[0])):
        start = 0
        while True:
            k = S.find(a, start)
            if k < 0: break
            if any(not (k + len(a) <= c0 or k >= c1) for c0, c1, _ in changes):
                start = k + 1
                continue
            changes.append((k, k + len(a), b))
            start = k + len(a)
    if not changes: return en
    changes.sort()
    out = []
    pos = 0
    for c0, c1, b in changes:
        out.append(S[pos:c0]); out.append(b); pos = c1
    out.append(S[pos:])
    newS = ''.join(out)
    # 按顺序为每个文本节点分配新文本：从每个节点起点开始，到下一个节点起点为止
    # 节点长度缩短时，把多余字符并入该节点以维持标签间文本结构
    prev = 0
    for n, i in enumerate(idx):
        cs = sp[n]
        ce = sp[n+1]
        nxt = sp[n+2] if n + 2 < len(sp) else len(newS)
        # 该节点对应新串区间 [cs, nxt)，但末尾须预留后续节点的最小长度
        rem = len(idx) - 1 - n
        end = min(nxt, len(newS) - rem) if rem > 0 else len(newS)
        ps[i] = newS[prev:end] if end >= prev else ''
        prev = end
    return ''.join(ps)

def tr_all(en, pairs):
    parts = re.split(r'(<[^>]+>)', en)
    for i, p in enumerate(parts):
        if p.startswith('<') or not p.strip(): continue
        for a, b in sorted(pairs, key=lambda x: -len(x[0])):
            p = p.replace(a, b)
        parts[i] = p
    return ''.join(parts)

def tr_all_unused(en, pairs):
    text = ''.join(re.findall(r'[^<]+', en))
    pairs = sorted([(a, b) for a, b in pairs if a in text], key=lambda x: -len(x[0]))
    parts = re.split(r'(<[^>]+>)', en)
    for i, p in enumerate(parts):
        if p.startswith('<') or not p.strip():
            continue
        for a, b in pairs:
            p = p.replace(a, b)
        parts[i] = p
    return ''.join(parts)

def fig(en, caption_zh, alt_zh=None):
    return localize_fig(en, caption_zh=caption_zh, alt_zh=alt_zh)

def title_block(slug, num, title_zh):
    return f'<h2 data-type="document-title"><span class="os-number">{num}</span> <span class="os-text">{title_zh}</span></h2>'

def kicker(title_zh):
    return f'<h2 data-type="document-title" data-rex-keep="true">\n    <span class="os-text">{title_zh}</span></h2>'

def finish(slug, title_zh, zh):
    d = load_page(slug)
    ids = [b['id'] for b in d['blocks']]
    missing = set(ids) - set(zh)
    extra = set(zh) - set(ids)
    assert not missing and not extra, (slug, 'missing', missing, 'extra', extra)
    save(slug, title_zh, zh)

# 通用术语与短语（先在文本节点内精确替换）
COMMON = [
    ('Answers will vary.', '答案因人而异。'),
    ('Sample answer:', '示例答案：'),
    ('the reactant and product sides', '反应物侧与生成物侧'),
    ('the limiting reactant', '限量反应物'),
    ('Percent yield', '产率'),
    ('percent yield', '产率'),
    ('molar mass', '摩尔质量'),
    ('molecular mass', '分子质量'),
    ('molecular formula', '分子式'),
    ('empirical formula', '实验式'),
    ('oxidation-reduction', '氧化还原'),
    ('acid-base', '酸碱'),
    ('electron geometry', '电子空间构型'),
    ('molecular structure', '分子结构'),
    ('electron-pair geometry', '电子对空间构型'),
    ('dipole moments', '偶极矩'),
    ('dipole moment', '偶极矩'),
    ('valence electrons', '价电子'),
    ('valence shell', '价电子层'),
    ('lone pairs', '孤对电子'),
    ('lone pair', '孤对电子'),
    ('hybrid orbitals', '杂化轨道'),
    ('hybridized', '杂化'),
    ('Hybridization', '杂化'),
    ('hybridization', '杂化'),
    ('bond energy', '键能'),
    ('bond order', '键级'),
    ('bonding orbitals', '成键轨道'),
    ('bonding orbital', '成键轨道'),
    ('antibonding', '反键'),
    ('formal charges', '形式电荷'),
    ('formal charge', '形式电荷'),
    ('electronegativity', '电负性'),
    ('ionization energy', '电离能'),
    ('electron affinity', '电子亲和能'),
    ('atomic radius', '原子半径'),
    ('ionic radius', '离子半径'),
    ('crystal lattice', '晶格'),
    ('Lewis structure', '路易斯结构'),
    ('VSEPR', 'VSEPR'),
    ('ideal gas law', '理想气体定律'),
    ('Boyle’s law', '波义耳定律'),
    ('Graham’s law', '格雷姆定律'),
    ('Dalton’s fourth postulate', '道尔顿第四条假设'),
    ('Archimedes’ principle', '阿基米德原理'),
    ('specific heat', '比热容'),
    ('heat capacity', '热容'),
    ('calorimeter', '量热计'),
    ('enthalpy change', '焓变'),
    ('exothermic', '放热'),
    ('endothermic', '吸热'),
    ('significant figures', '有效数字'),
    ('electron capture', '电子俘获'),
    ('Spontaneous fission', '自发裂变'),
    ('isotope', '同位素'),
    ('atomic mass', '原子质量'),
    ('half-life', '半衰期'),
    ('electron configuration', '电子排布'),
    ('ground state', '基态'),
    ('orbital', '轨道'),
    ('photoelectric effect', '光电效应'),
    ('quantum', '量子'),
    ('wavelength', '波长'),
    ('frequency', '频率'),
    ('speed of light', '光速'),
    ('stoichiometry', '化学计量'),
    ('moles', '摩尔数'),
    ('mole', '摩尔'),
    ('density', '密度'),
    ('temperature', '温度'),
    ('volume', '体积'),
    ('pressure', '压强'),
    ('mass', '质量'),
    ('energy', '能量'),
    ('heat', '热'),
    ('acid', '酸'),
    ('base', '碱'),
    ('salt', '盐'),
    ('solution', '溶液'),
    ('solvent', '溶剂'),
    ('solute', '溶质'),
    ('precipitate', '沉淀'),
    ('reaction', '反应'),
    ('atom', '原子'),
    ('molecule', '分子'),
    ('ion', '离子'),
    ('cation', '阳离子'),
    ('anion', '阴离子'),
    ('element', '元素'),
    ('compound', '化合物'),
    ('mixture', '混合物'),
    ('metal', '金属'),
    ('nonmetal', '非金属'),
    ('proton', '质子'),
    ('neutron', '中子'),
    ('electron', '电子'),
    ('nucleus', '原子核'),
    ('bond', '键'),
    ('covalent', '共价'),
    ('ionic', '离子'),
    ('oxidation', '氧化'),
    ('reduction', '还原'),
    ('gas', '气体'),
    ('liquid', '液体'),
    ('solid', '固体'),
    ('state', '状态'),
    ('property', '性质'),
    ('physical', '物理'),
    ('chemical', '化学'),
    ('intensive', '强度'),
    ('extensive', '广度'),
    ('exact', '准确'),
    ('uncertain', '不确定'),
    ('greater', '更大'),
    ('lesser', '更小'),
    ('yes', '是'),
    ('No', '否'),
    ('no', '否'),
    ('Yes', '是'),
    ('step', '步骤'),
    ('and', '和'),
    ('or', '或'),
    ('to', '至'),
    ('of', '的'),
    ('the', ''),
]

# 对表格/纯公式块：仅本地化文本表头与脚注，保留数学与数值
def table_localize(en, pairs, summary_zh=None, aria_zh=None):
    z = en
    if summary_zh:
        z = re.sub(r'(data-summary=")[^"]*(")', lambda m: m.group(1) + H.escape(summary_zh, quote=True) + m.group(2), z, count=1)
    if aria_zh:
        z = re.sub(r'(aria-label=")[^"]*(")', lambda m: m.group(1) + H.escape(aria_zh, quote=True) + m.group(2), z, count=1)
    return tr(z, pairs)
