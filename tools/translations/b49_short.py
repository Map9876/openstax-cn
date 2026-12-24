# -*- coding: utf-8 -*-
import sys, re
sys.path.insert(0,'tools/translations')
from helpers import save, load_page
from fig_helpers import localize_fig

def title_blocks(slug, zh_name, num=None):
    z = f'<h2 data-type="document-title"><span class="os-number">{num}</span> <span class="os-text">{zh_name}</span></h2>' if num else ''
    return z

# --- 14-summary ---
slug='14-summary'
d=load_page(slug); by={b['id']:b for b in d['blocks']}
M=lambda bid,i=0: re.findall(r'<math[\s\S]*?</math>',by[bid]['en'])[i]
zh={
 'title-14-summary':'<h2 data-type="document-title"><span class="os-number">14</span> <span class="os-text">小结</span></h2>',
 'blk-00001':'<h2 data-type="document-title" data-rex-keep="true">\n    <span class="os-text">小结</span></h2>',
 'fs-idm102966944':'<p id="fs-idm102966944">能够向另一化合物给出质子（氢离子）的化合物称为<span data-type="term" class="no-emphasis" id="term-00001" group-by="B">布伦斯特-劳里酸</span>。接受该质子的化合物称为<span data-type="term" class="no-emphasis" id="term-00002" group-by="B">布伦斯特-劳里碱</span>。布伦斯特-劳里酸失去质子后剩余的物质是该酸的<span data-type="term" id="term-00003" group-by="g">共轭碱</span>；布伦斯特-劳里碱得到质子后形成的物质是该碱的<span data-type="term" id="term-00004" group-by="g">共轭酸</span>。因此，当质子从酸转移到碱时即发生酸碱反应，同时生成反应物酸的共轭碱和反应物碱的共轭酸。<span data-type="term" id="term-00005" group-by="L">两性质子物质</span>既能给出质子也能接受质子。水是最重要的两性质子物质，发生自偶电离时既可生成水合氢离子 H<sub>3</sub>O<sup>+</sup>，也可生成氢氧根离子 OH<sup>−</sup>：</p>',
 'fs-idm41496496':'<p id="fs-idm41496496">水的离子积 <em data-effect="italics">K</em><sub>w</sub> 是上述自偶电离反应的平衡常数：</p>',
}
save(slug,'小结',zh)

# --- 15-summary ---
slug='15-summary'
d=load_page(slug); by={b['id']:b for b in d['blocks']}
M=lambda bid,i=0: re.findall(r'<math[\s\S]*?</math>',by[bid]['en'])[i]
zh={
 'title-15-summary':'<h2 data-type="document-title"><span class="os-number">15</span> <span class="os-text">小结</span></h2>',
 'blk-00001':'<h2 data-type="document-title" data-rex-keep="true">\n    <span class="os-text">小结</span></h2>',
 'fs-idp13498448':'<p id="fs-idp13498448">涉及难溶离子型固体沉淀或溶解的平衡，其平衡常数称为该固体的<span data-type="term" id="term-00001" group-by="s">溶度积</span> <em data-effect="italics">K</em><sub>sp</sub>。对于涉及难溶固体 M<sub><em data-effect="italics">p</em></sub>X<sub><em data-effect="italics">q</em></sub> 及其离子 M<sup>m+</sup> 与 X<sup>n–</sup> 的多相平衡：</p>',
 'fs-idp13510416':'<p id="fs-idp13510416">溶度积表达式为：</p>',
 'fs-idp13516480':'<p id="fs-idp13516480">难溶电解质的溶度积可由其溶解度求得；反之，只要固体溶解时唯一显著反应是解离为其离子，也可由其 <em data-effect="italics">K</em><sub>sp</sub> 计算溶解度。</p>',
}
save(slug,'小结',zh)

# --- 15-key-terms ---
slug='15-key-terms'
d=load_page(slug)
TERMS={
 'fs-idp3050576':('同离子效应','当加入与溶液中已溶解物种含相同离子的物质时对平衡产生的影响；会导致离子型物种的溶解度降低，或弱酸、弱碱的电离度降低'),
 'fs-idm90510160':('配离子','由中心原子通过配位共价键与称为配体的分子或离子结合而成的离子'),
 'fs-idp1460096':('配位共价键','又称配价键，两个成键电子均来源于同一原子的共价键'),
 'fs-idp13121024':('耦合平衡','两个或更多共享一种或多种反应物或产物的平衡反应同时建立的体系'),
 'fs-idm25500528':('解离常数（<strong><em data-effect="italics">K</em><sub>d</sub></strong>）','配离子解离为其组分时的平衡常数'),
 'fs-idp120133664':('形成常数（<strong><em data-effect="italics">K</em><sub>f</sub></strong>）','又称稳定常数，由各组分形成配离子时的平衡常数'),
 'fs-idp11302544':('路易斯酸','任何能够接受一对电子并形成配位共价键的物种'),
 'fs-idm26641568':('路易斯酸碱加合物','路易斯酸与路易斯碱之间含有配位共价键的化合物或离子'),
 'fs-idm465112896':('路易斯酸碱化学','涉及形成配位共价键的反应'),
 'fs-idp29842512':('路易斯碱','任何能够给出一对电子并形成配位共价键的物种'),
 'fs-idm101700576':('配体','在配离子形成过程中充当路易斯碱、并与配离子中心原子成键的分子或离子'),
 'fs-idp3051616':('摩尔溶解度','以摩尔每升（mol/L）为单位表示的化合物溶解度'),
 'fs-idp3052416':('分步沉淀','利用离子在给定沉淀剂中溶解度的差异来分离离子的过程'),
 'fs-idp3053344':('溶度积常数（<em data-effect="italics">K</em><sub>sp</sub>）','离子型化合物溶解的平衡常数'),
}
zh={
 'title-15-key-terms':'<h2 data-type="document-title"><span class="os-number">15</span> <span class="os-text">关键术语</span></h2>',
 'blk-00001':'<h2 data-type="document-title" data-rex-keep="true">\n    <span class="os-text">关键术语</span></h2>',
}
for b in d['blocks']:
    if b['id'] in TERMS:
        m=re.search(r'(<dl\b[^>]*>\s*<dt>)([\s\S]*?)(</dt>\s*<dd\b[^>]*>)([\s\S]*?)(</dd></dl>)',b['en'])
        assert m, b['id']
        dt,dd=TERMS[b['id']]
        zh[b['id']]=m.group(1)+dt+m.group(3)+dd+m.group(5)
save(slug,'关键术语',zh)

# --- 15-key-equations ---
slug='15-key-equations'
d=load_page(slug); by={b['id']:b for b in d['blocks']}
M=lambda bid,i=0: re.findall(r'<math[\s\S]*?</math>',by[bid]['en'])[i]
en=by['blk-00003']['en']
zh={
 'title-15-key-equations':'<h2 data-type="document-title"><span class="os-number">15</span> <span class="os-text">关键方程</span></h2>',
 'blk-00001':'<h2 data-type="document-title" data-rex-keep="true">\n    <span class="os-text">关键方程</span></h2>',
 'blk-00003':en.replace('data-summary="key equations table"','data-summary="关键方程表"'),
}
save(slug,'关键方程',zh)
