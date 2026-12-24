# -*- coding: utf-8 -*-
"""B056 通用解决方案块翻译：按块 id 或英文原文映射，保留全部标记。"""
import re, sys
sys.path.insert(0, 'tools/translations')
from b056_core import tr, tr_all, title_block, kicker, finish, load_page

# 跨章通用化学短语（精确文本节点替换，长句优先）
GLOBAL = [
 ('Answers will vary.', '答案因人而异。'),
 ('Sample answer:', '示例答案：'),
 ('Go to ', '前往第 '),
 ('the limiting reactant is', '限量反应物是'),
 ('The limiting reactant is', '限量反应物是'),
 ('is the limiting reactant.', '是限量反应物。'),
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
 ('lattice energy', '晶格能'),
 ('Lewis structure', '路易斯结构'),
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
 ('half-life', '半衰期'),
 ('electron configuration', '电子排布'),
 ('ground state', '基态'),

 ('photoelectric effect', '光电效应'),
 ('wavelength', '波长'),
 ('frequency', '频率'),
 ('stoichiometry', '化学计量'),













 ('solvent', '溶剂'),
 ('solute', '溶质'),
 ('precipitate', '沉淀'),




 ('cation', '阳离子'),
 ('anion', '阴离子'),



































]

def build(chapter, overrides=None, skips=None):
    """逐块翻译 chapter-<n>；overrides 为 {id: ([(en,zh),...], all?)}，skips 为直接保留原文的 id 集合。"""
    slug = f'chapter-{chapter}'
    d = load_page(slug); by = {b['id']: b['en'] for b in d['blocks']}
    overrides = overrides or {}; skips = skips or set()
    zh = {'title-' + slug: title_block(slug, '21', f'第 {chapter} 章'), 'blk-00001': kicker(f'第 {chapter} 章')}
    for bid, en in by.items():
        if bid.startswith('title-') or bid == 'blk-00001': continue
        if bid in skips:
            z = en
        elif bid in overrides:
            pairs, allflag = overrides[bid]
            z = (tr_all if allflag else tr)(en, GLOBAL + pairs)
        else:
            z = tr_all(en, GLOBAL)
        # 本地化 aria-label 中的题号
        m = re.search(r'aria-label="Go to (\d+)"', z)
        if m: z = z.replace(m.group(0), f'aria-label="前往第 {m.group(1)} 题"')
        zh[bid] = z
    finish(slug, f'第 {chapter} 章', zh)
