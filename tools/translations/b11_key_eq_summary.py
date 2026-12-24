import sys
sys.path.insert(0, 'tools/translations')
from helpers import save, load_page

# 11-key-equations: math-only table, prefix Chinese captions while preserving MathML
slug='11-key-equations'
d=load_page(slug)
zh = {
 'title-11-key-equations': '<h2 data-type="document-title"><span class="os-number">11</span> <span class="os-text">关键方程</span></h2>',
 'blk-00001': '<h2 data-type="document-title" data-rex-keep="true"><span class="os-text">关键方程</span></h2>',
}
eq = {
 'blk-00003': '亨利定律：',
 'blk-00005': '拉乌尔定律、依数性：',
}
for b in d['blocks']:
    if b['id'] in eq:
        zh[b['id']] = b['en'].replace('<tr><td>', '<tr><td>'+eq[b['id']], 1)
save(slug, '关键方程', zh)

# 11-summary: 5 paragraphs from OpenStax summary sections
slug='11-summary'
zh = {
 'title-11-summary': '<h2 data-type="document-title"><span class="os-number">11</span> <span class="os-text">本章小结</span></h2>',
 'blk-00001': '<h2 data-type="document-title" data-rex-keep="true"><span class="os-text">本章小结</span></h2>',
 'fs-idm78884832': '当两种或两种以上物质通过物理方式结合，生成在分子水平上均一的混合物时，便形成溶液。溶剂是含量最高的组分，决定溶液的物理状态；溶质是其他组分，其浓度通常低于溶剂。根据溶质与溶剂分子间吸引力相对大小的不同，溶液的形成可能吸热也可能放热；理想溶液形成时无明显能量变化。',
 'fs-idp18654544': '溶于水后能产生离子的物质称为电解质。电解质可能是与水发生化学反应生成离子的共价化合物（如酸和碱），也可能是溶解时解离出构成它的阳离子和阴离子的离子化合物。离子化合物的溶解得益于其离子与极性水分子之间的离子-偶极吸引。可溶性离子化合物和强酸完全电离，属于强电解质；弱酸和弱碱仅少量电离，属于弱电解质。非电解质是溶于水时不产生离子的物质。',
 'fs-idp47489632': '一种物质在另一种物质中的溶解程度取决于多种因素，包括这些物质的原子、离子或分子之间可能存在的分子间吸引力的类型与相对强弱。这种溶解倾向以溶解度定量表示，即特定条件下平衡时溶液中所能达到的最大浓度。饱和溶液中所含溶质的浓度等于其溶解度。过饱和溶液中溶质浓度超过其溶解度，属于非平衡（不稳定）状态，一旦受到扰动便会析出溶质。反之，不饱和溶液的溶质浓度低于溶解度。互溶、部分互溶与不互溶等术语常用于描述两种液体的相互溶解性。',
 'fs-idp136112992': '只取决于溶液中溶质粒子浓度的溶液性质称为依数性，包括溶液中溶剂蒸气压、沸点与凝固点的变化。这些性质的大小只取决于溶液中溶质粒子的总浓度，而与粒子种类无关。溶液中溶质粒子的总浓度取决于单位量溶剂或溶液中存在的粒子数目；对于电解质溶液，还需考虑解离产生的粒子数，可用范特霍夫因子加以修正。',
 'fs-idm109704048': '胶体是这样一类混合物：一种或多种物质以相对较大的固体颗粒或液滴形式分散在固体、液体或气体介质中。胶体粒子保持分散状态，不会因重力而沉降，且常常带有电荷。胶体在自然界中广泛存在，并应用于许多技术手段之中。',
}
save(slug, '本章小结', zh)
