# -*- coding: utf-8 -*-
"""S071: 10-introduction"""
import sys, json, re
sys.path.insert(0, 'tools/translations')
from s071_core import *

slug = '10-introduction'
d = load(slug)
B = {b['id']: b for b in d['blocks']}

# generic headings
for b in d['blocks']:
    if b['id'].startswith('title-') or b['id'].startswith('page_'):
        b['zh'] = re.sub(r'(<span[^>]*class="os-text"[^>]*>)([\s\S]*?)(</span>)',
                         lambda x: x.group(1) + ('本章大纲' if 'Chapter Outline' in x.group(2) else '导言') + x.group(3), b['en'])
    elif b['id'] == 'blk-00001':
        b['zh'] = b['en'].replace('Chapter Outline', '本章大纲')

# chapter outline list
outline = {
 'Democracies: Parliamentary, Presidential, and Semi-Presidential Regimes': '民主政体：议会制、总统制与半总统制',
 'The Executive in Presidential Regimes': '总统制下的行政机关',
 'The Executive in Parliamentary Regimes': '议会制下的行政机关',
 'Advantages, Disadvantages, and Challenges of Presidential and Parliamentary Regimes': '总统制与议会制的优势、劣势及挑战',
 'Semi-Presidential Regimes': '半总统制',
 'How Do Cabinets Function in Presidential and Parliamentary Regimes?': '内阁在总统制与议会制中如何运作？',
 'What Are the Purpose and Function of Bureaucracies?': '官僚机构的宗旨与职能是什么？',
}
z = sub_all_tags(B['blk-00003']['en'], 'span', outline)
for en, zh in outline.items():
    z = sub_attr(z, 'aria-label', {'Go to Section ' + en: '转至第 ' + en})
    # above maps full aria with section number; handle individually
z = sub_attr(z, 'aria-label', {k: v for k, v in {}.items()})
# explicit per-section aria labels
for num, en, zh in [
 ('10.1', 'Democracies: Parliamentary, Presidential, and Semi-Presidential Regimes', '民主政体：议会制、总统制与半总统制'),
 ('10.2', 'The Executive in Presidential Regimes', '总统制下的行政机关'),
 ('10.3', 'The Executive in Parliamentary Regimes', '议会制下的行政机关'),
 ('10.4', 'Advantages, Disadvantages, and Challenges of Presidential and Parliamentary Regimes', '总统制与议会制的优势、劣势及挑战'),
 ('10.5', 'Semi-Presidential Regimes', '半总统制'),
 ('10.6', 'How Do Cabinets Function in Presidential and Parliamentary Regimes?', '内阁在总统制与议会制中如何运作？'),
 ('10.7', 'What Are the Purpose and Function of Bureaucracies?', '官僚机构的宗旨与职能是什么？'),
]:
    z = sub_attr(z, 'aria-label', {'Go to Section ' + num + ' ' + en: '转至 ' + num + ' ' + zh})
B['blk-00003']['zh'] = z

# splash figure
alt = 'President Jimmy Carter stands outdoors, speaking, next to a man whose face is cut out of the photograph. A camera crew in the background films the president.'
alt_zh = '吉米·卡特总统站在户外讲话，身旁一名男子的面部被从照片中裁去；背景中有摄制组正在拍摄总统。'
cap = '1977 年，吉米·卡特总统与埃及总统安瓦尔·萨达特会面。（图片来源：“<a href="https://openstax.org/r/jimmycarter" target="_blank" rel="noopener nofollow" aria-label="转至 [吉米·卡特总统与埃及总统安瓦尔·萨达特在华盛顿特区白宫被媒体环绕]">[吉米·卡特总统与埃及总统安瓦尔·萨达特在华盛顿特区白宫被媒体环绕]</a>”，作者：Trikosko, Marion S.／美国国会图书馆）'
B['fig-00001']['zh'] = fig_localize(B['fig-00001']['en'], cap, {
    alt: alt_zh,
    'Click to enlarge image of ' + alt: '点击放大图片：' + alt_zh,
    '[President Jimmy Carter and Egyptian President Anwar Sadat surrounded by the media at the White House, Washington, D.C.]': '吉米·卡特总统与埃及总统安瓦尔·萨达特在华盛顿特区白宫被媒体环绕',
})

B['para-00006']['zh'] = B['para-00006']['en'].replace('&nbsp;', '&nbsp;')
B['para-00001']['zh'] = '<p id="para-00001"><em data-effect="italics">事情变糟时，你会承受过多的责备。而我必须承认，事情顺利时，你又得到过多的赞美。</em></p>'

B['para-00003']['zh'] = (
'<p id="para-00003">吉米·卡特说出本章开头所引的这番话时，由于<span data-type="term" class="no-emphasis" id="term-00003" group-by="C">《戴维营协议》</span>取得成功，他的公众支持率仍相对较高；该协议于 1978 年 9 月达成了中东和平框架。<a href="references" data-type="cite" id="cite-00002" aria-label="Go to 2" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000247"><sup class="os-citation-number">2</sup></a> 然而不到一年，由于经济问题以及民众认为卡特未能提供强有力的领导，他的公众支持率便急剧下滑。<a href="references" data-type="cite" id="cite-00003" aria-label="Go to 3" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000347"><sup class="os-citation-number">3</sup></a></p>'
)

B['para-00004']['zh'] = (
'<p id="para-00004">2020 年初，世界开始面对<span data-type="term" class="no-emphasis" id="term-00004" group-by="C">COVID-19</span> 大流行，各国都在艰难应对。这场大流行以我们至今仍在努力把握和理解的方式改变了世界，也揭示了政治与政府制度的本质。几乎立刻，各国公民都期待并要求政府采取行动。无论实行总统制还是议会制的国家，都是如此。各国都转向行政首脑寻求领导，而领导人则依据其行动成效受到评判。</p>'
)

save(slug, d)
