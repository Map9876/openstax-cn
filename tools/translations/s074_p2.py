# -*- coding: utf-8 -*-
"""S074 batch part 2: 14-introduction, 14-1, 14-2, 14-3."""
import sys
sys.path.insert(0, 'tools/translations')
from s074_core import *

def cite_aria(b):
    b['zh'] = re.sub(r'aria-label="Go to (\d+)"', r'aria-label="转至参考文献 \1"', b['zh'])
    b['zh'] = re.sub(r'aria-label="Go to Chapter (\d+): ([^"]+)"', r'aria-label="转至第 \1 章：\2"', b['zh'])
    b['zh'] = re.sub(r'aria-label="Go to Section ([\d.]+) ([^"]+)"', r'aria-label="转至 \1 \2"', b['zh'])

def para(b, zh):
    b['zh'] = '<p id="' + b['id'] + '">' + zh + '</p>'
    cite_aria(b)

def fig(b, cap_zh, alt_zh, extra=None):
    m = {'aria-label="Click to enlarge image of ': 'aria-label="点击放大图片：'}
    if alt_zh:
        for old in re.findall(r'(?:data-alt|alt)="([^"]+)"', b['en']):
            m[old] = alt_zh
        m['Click to enlarge image of ' + re.search(r'data-alt="([^"]+)"', b['en']).group(1)] = '点击放大图片：' + alt_zh
    if extra:
        m.update(extra)
    z = fig_localize(b['en'], cap_zh, m)
    z = z.replace('aria-label="Go to Pod', 'aria-label="转至 Pod')
    b['zh'] = z
    cite_aria(b)

# ---------------- 14-introduction ----------------
slug = '14-introduction'
d = load(slug)
B = {b['id']: b for b in d['blocks']}
setup_headings(d, slug, TITLES[slug])
B['blk-00001']['zh'] = '<h2 class="os-title">本章大纲</h2>'
B['blk-00003']['zh'] = sub_all_tags(B['blk-00003']['en'], 'span', {
    en: zh for _, en, zh in OUTLINE
})
z = B['blk-00003']['zh']
for num, en, zh in OUTLINE:
    z = sub_attr(z, 'aria-label', {'Go to Section ' + num + ' ' + en: '转至 ' + num + ' ' + zh})
B['blk-00003']['zh'] = z
fig(B['fig-00001'],
    '为扩大在南海的存在，中国开始建造人工岛，并将其用作中国军事行动的基地。这些人工岛邻近菲律宾等美国盟友，引发了对中国在主张控制东南亚事务中意欲扮演何种角色的关切。（图片来源：“One of the militarized islands by China off the coast of Philippines”，Tony Peters／Flickr，CC BY 2.0）',
    '俯瞰南海一座小型人工岛。该岛呈狭长环状，有一处小入口使海水流入岛内。')
assert save(slug, d)

# ---------------- 14-1 ----------------
slug = '14-1-what-is-power-and-how-do-we-measure-it'
d = load(slug)
B = {b['id']: b for b in d['blocks']}
setup_headings(d, slug, TITLES[slug])
B['list-00001']['zh'] = ul_localize(B['list-00001']['en'], {
    'Define <em data-effect="italics">power</em> as it applies to international relations.': '界定<em data-effect="italics">权力</em>在国际关系中的含义。',
    'Describe the different types of power political actors may possess.': '描述政治行为体可能拥有的不同权力类型。',
})
para(B['para-00002'], '简言之，在国际关系中，<span data-type="term" id="term-00001" group-by="p">权力</span>是一国在特定情境下促成其偏好结果的能力。各国力求保护其<span data-type="term" id="term-00002" group-by="s">主权</span>——即自我治理的权威——并防范他国攻击。增强并展示自身实力，正是实现这一目标的手段。')
para(B['para-00003'], '一国依据其决策者所持世界观来看待自身在更大体系中的位置，这构成该国权力的基础。本章讨论的理论将有助于阐明权力在国际互动中的作用。它们描述各国施加权力的不同方式，以及运用国家权力杠杆如何增强一国自主规划路线、促使他国支持其达成偏好结果的能力。与此同时，这些理论也描述他国如何定性该国的行动并决定如何回应。一国的权力包括军事、政治、经济与<span data-type="term" class="no-emphasis" id="term-00003" group-by="s">软实力</span>。各国越是关注并投资于所行使权力的每一项要素，便越有可能在国际舞台上产生影响。')
para(B['para-00004'], '以自我保护为总体意识、并对国际共同体其他成员抱有广泛不信任的国家，将<span data-type="term" class="no-emphasis" id="term-00004" group-by="m">军事</span>视为展示权力的最重要手段。军事权力的运用可以是主动的，如公然进攻或入侵；也可以是被动的，如一国展示自己在军事对抗中取胜的能力而不实际交战。')
para(B['para-00005'], '传统上，各国向选定目标发动军事攻势以确保国家权力。一国施加权力更为被动的方式是通过<strong>威慑</strong>，即把军事力量积蓄到足以使敌对国重新考虑对主要国家使用武力的水平。若甲国自认在军事上优于乙国，便可能受到激励去攻击乙国，尤其是在重要资源或其他关键目标攸关之时。倘若乙国开始扩张军事力量，甲国便可能重新考虑其行动方案。')
para(B['para-00007'], '朝鲜是依靠军事手段进行威慑的现代国家一例。朝鲜领导人<span data-type="term" class="no-emphasis" id="term-00005" group-by="K">金正恩</span>选择将本国相对匮乏的国内生产总值中相当大的一部分<a href="references" data-type="cite" id="cite-00001" aria-label="转至参考文献 1" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000170"><sup class="os-citation-number">1</sup></a>投入军队，以打消任何国家可能抱有的进攻企图。他这样做甚至不惜牺牲粮食与社会服务等国内急需支出。')
fig(B['fig-00001'],
    '正如这张 2011 年摄于平壤的<span data-type="term" class="no-emphasis" id="term-00006" group-by="p">宣传</span>海报所示，在朝鲜，军队居于首要地位。（图片来源：“Propaganda”，Michael Day／Flickr，CC BY 2.0）',
    '街区中央的一幅宣传海报绘有四个人：头戴钢盔、持枪的制服军人领头，其后是戴头盔、穿连体工装的工人，再后是手持一卷图纸与丁字尺的西装人士，最后是手捧谷物的农民。他们上方绘有风格化的军用喷气机与似将发射的导弹。')
para(B['para-00009'], '一国既可拥有内部经济权力——以国内经济强劲、<span data-type="term" class="no-emphasis" id="term-00010" group-by="g">国内生产总值（GDP）</span>持续增长和／或货币使国家能以相对较低成本购买商品与服务为标志——也可拥有外部经济权力，即在国际经济关系中的影响力。对外，一国可通过国际贸易关系及参与<span data-type="term" class="no-emphasis" id="term-00011" group-by="W">世界贸易组织</span>、<span data-type="term" class="no-emphasis" id="term-00012" group-by="I">国际货币基金组织</span>和<span data-type="term" class="no-emphasis" id="term-00013" group-by="W">世界银行</span>等国际经济组织，向世界展示其经济权力。')
para(B['para-00010'], '各国还可通过控制更多基本<span data-type="term" id="term-00014" group-by="f">生产要素</span>来提升相对于他国的经济权力。基本生产要素有四层，对应四个经济发展阶段：第一产业、第二产业、第三产业与第四产业。第一产业侧重农业，第二产业侧重制造业，第三产业侧重服务业，第四产业侧重研究与开发。当一国控制更多基本生产要素，且能以比另一国更具成本效益的方式生产某种商品或服务时，便称该国在该商品或服务的生产上具有<span data-type="term" id="term-00015" group-by="c">比较优势</span>。比较优势使国家能够有策略地投资于境内的生产要素——土地、劳动、资本与企业家才能——以开发使其相较他国更受消费者青睐的商品或服务。')
para(B['para-00011'], '来看一个比较优势的经典例子。若英格兰生产五码布匹与生产一桶葡萄酒所需资源相同，而葡萄牙以同样资源能生产五桶葡萄酒却只能生产一码布匹，那么可以说葡萄牙在酿酒上相对英格兰具有比较优势，英格兰在织布上相对葡萄牙具有比较优势。因此，英格兰应专注布匹生产、葡萄牙应专注葡萄酒生产，两国各自交换本国需要而对方能更高效生产的商品。')
para(B['para-00013'], '中国是当代利用自身在国际经济体系中的位置扩展权力的例证。中国政府着力确保自身作为全球首要制造业资源的地位。<a href="references" data-type="cite" id="cite-00002" aria-label="转至参考文献 2" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000270"><sup class="os-citation-number">2</sup></a>凭借庞大且受过教育的劳动力，以及政府对企业和运营的严密管控，中国能以对消费者相对较低的成本大批量产出商品。<a href="references" data-type="cite" id="cite-00003" aria-label="转至参考文献 3" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000370"><sup class="os-citation-number">3</sup></a>在制造业上，它相对他国具有比较优势。')
para(B['para-00014'], '在国内，一国可运用货币政策杠杆调整币值，以刺激国内消费并使其出口相对更具吸引力。通过贸易在国家之间建立经济联系，各国得以扩大商品与货币的覆盖范围，从而提升相对于他国的经济实力。')
para(B['para-00016'], '各国可试图操纵他国的政治制度，以扩大自身势力范围、施压他国采纳其偏好的政策结果。一国可运用公开或隐蔽手段影响另一国或非国家行为体，为自身攫取更多权力。例如，一国可影响选举结果，支持与本国偏好友善的候选人。1911 与 1912 年，美国并未掩饰其影响尼加拉瓜选举的努力。<a href="references" data-type="cite" id="cite-00004" aria-label="转至参考文献 4" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000470"><sup class="os-citation-number">4</sup></a>1953 年，美国参与了伊朗政变，推翻总理穆罕默德·摩萨台；后者将伊朗石油业国有化，威胁到英国对该地区石油的长期控制。摩萨台被推翻后，美国认为与其关系有益的末代沙阿穆罕默德·礼萨<span data-type="term" class="no-emphasis" id="term-00016" group-by="P">巴列维</span>重返权力。<a href="references" data-type="cite" id="cite-00005" aria-label="转至参考文献 5" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000570"><sup class="os-citation-number">5</sup></a>有些国家否认干预他国选举的重大指控，如俄罗斯回应其干预 2016 年美国大选的指控时便如此。<a href="references" data-type="cite" id="cite-00006" aria-label="转至参考文献 6" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000670"><sup class="os-citation-number">6</sup></a>当各国在体系内或区域内拥有权力感时，便会尽力营造保障甚至扩张该权力的环境。')
para(B['para-00018'], '下一节将更深入讨论为何他国承认本国<span data-type="term" class="no-emphasis" id="term-00019" group-by="s">主权</span>对一国十分重要及其方式。凭借承认权，一国可以接纳其认为会支持自身目标的国家进入国际体系及其机构，从而提高国际体系规范与自身偏好相契合的可能。同样，一国也可拒绝承认另一国，以维系与国际共同体其他成员更良好的关系。就台湾而言，美国在承认与国家间关系上行走于一条微妙的界线。<a href="references" data-type="cite" id="cite-00007" aria-label="转至参考文献 7" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000770"><sup class="os-citation-number">7</sup></a>中国视台湾为中国的一部分，并要求所有其他国家同样对待。<a href="references" data-type="cite" id="cite-00008" aria-label="转至参考文献 8" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000870"><sup class="os-citation-number">8</sup></a>这使美国处于棘手境地：出于经济、军事与外交考量，美国力求与中国保持良好关系，但其更 broad 的目标是支持各国推进民主化。近年来台湾采取诸多步骤主张相对中国的自主并实行更民主的制度。中国视这些举动为对其权力地位的直接威胁，并竭尽全力维持对台湾政府体系的牢固控制。中国对美国任何可能支持台湾独立、甚至支持其提高相对中国自主性的行动均持负面看法。美国必须谨慎行事，在支持一个迈向民主的实体的同时不激怒关键的经济与外交伙伴。')
B['para-00018']['zh'] = B['para-00018']['zh'].replace('更 broad 的目标', '更宏大的目标')
para(B['para-00020'], '硬实力涉及强制，而<span data-type="term" id="term-00020" group-by="s">软实力</span>则涉及更为友好的互动，力求争取一国或多国认同，而非迫使其顺从一国或多国的意愿。双边（两国之间）或多边（两国以上之间）外交使各国得以订立互利协定，以保护自身及整个国际体系。所有获承认国家在关系上地位平等、在任何交往中均应据此相待的观念，即<span data-type="term" id="term-00021" group-by="r">互惠</span>，是任何外交关系的基础要素。')
para(B['para-00021'], '互派大使便是互惠安排的一例。存在外交关系时，各国领导人进行正式互访，并受到体现其在国际体系中地位与威望的礼遇。允许国事访问，也是一国借待客之名劝说另一国采取符合其偏好之举措的一种方式。互惠原则使各国得以在平等竞技场上展开任何谈判，它倡导国家间相互尊重。')
para(B['para-00022'], '一国的文化认同是扩展其势力范围的又一途径。全球化使带有鲜明某国文化标识的商品得以传播。随着文化标识借全球商业扩散至世界各地，体现原产国政治与社会制度的价值观也随之扩散。例如，李维斯、麦当劳与可口可乐等标识鲜明的美国品牌在全球蔓延，传播了美国关于选择与产品竞争的价值观。<a href="references" data-type="cite" id="cite-00009" aria-label="转至参考文献 9" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000970"><sup class="os-citation-number">9</sup></a>除了增加美国企业销售产品所得收入外，美国品牌的扩散也传播了美国的理念。<a href="references" data-type="cite" id="cite-00010" aria-label="转至参考文献 10" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0001070"><sup class="os-citation-number">10</sup></a>')
fig(B['fig-00002'],
    '这家位于印度新德里的麦当劳是美国软实力影响力的一例。（图片来源：“New Delhi McDonald’s”，Ryan／Flickr，CC BY 2.0）',
    '印度新德里一条街上的一排店铺中有一家麦当劳。')
assert save(slug, d)

# ---------------- 14-2 ----------------
slug = '14-2-understanding-the-different-types-of-actors-in-the-international-system'
d = load(slug)
B = {b['id']: b for b in d['blocks']}
setup_headings(d, slug, TITLES[slug])
B['list-00002']['zh'] = ul_localize(B['list-00002']['en'], {
    'Land with boundaries': '有边界的领土',
    'A government or a system of rule': '一个政府或统治体系',
    'A population that willingly gives its allegiance to that government': '自愿效忠于该政府的人口',
    'Recognition as an equal partner among states': '被承认为国家间平等伙伴',
})
para(B['para-00002'], '形形色色的行为体共存于国际体系之中，各有其特点、偏好与运作方式。它们在所求目标、动机、所能行使权力的数量与类型，以及彼此互动方式上各不相同。实现国际体系的目标需要所有这些成员协同努力。')
para(B['para-00003'], '<span data-type="term" id="term-00001" group-by="s">国家</span>一词与<em data-effect="italics">国度（country）</em>可互换使用。所有国家都具备四项特征：<a href="references" data-type="cite" id="cite-00001" aria-label="转至参考文献 11" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000171"><sup class="os-citation-number">11</sup></a>')
para(B['para-00005'], '最后一项或许最为重要，也最难实现。在国际国家体系中被承认为一个国家，是一项根本性<span data-type="term" id="term-00002" group-by="n">规范</span>——即普遍接受的规则、制度或行为——它构成国际关系的基础。承认确保一国在谈判桌上占有一席之地；它在国际共同体眼中同时赋予合法性与平等地位。')
para(B['para-00006'], '一国政治权力的变动，如选出新政府首脑或立法机关多数党更替，通常不影响国家承认；但若政府领导层或制度发生彻底更迭，人们便会担忧承认能否延续。例如，随着阿富汗政府领导层近期变动，重新掌权的塔利班政权需采取措施，确保自身被视为该领土上合法的权力来源。这种承认对<span data-type="term" class="no-emphasis" id="term-00003" group-by="T">塔利班</span>与国际共同体其他成员谈判以获取国家所需之物至关重要。国际共同体则可将承认作为筹码，迫使塔利班作出让步。被承认为国际共同体一员，也意味着须遵守与其他国家相同的行为标准。')
para(B['para-00007'], '国家是国际体系的关键组成部分，在规划整个体系的路径上发挥引领作用。在国际体系的诸多构成中，承认或许看似不足以赋予国家身份带来的全部权利与特权，但它是加入国际体系的必要条件。')
para(B['para-00008'], '<em data-effect="italics">国家（state）</em>一词与民族（nation）的概念之间存在细微差别。<span data-type="term" id="term-00004" group-by="n">民族</span>是源自共同文化或族群的身份认同；国家则是使社会得以运转的制度架构。就族群认同而言，一个民族可跨越多个国家，或一个国家本身就是民族国家，如日本，其国家政府格外用心地保护构成该国的民众所共有的民族身份。<a href="references" data-type="cite" id="cite-00002" aria-label="转至参考文献 12" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000271"><sup class="os-citation-number">12</sup></a>围绕民族、国家与民族国家究竟为何，以及如何在现代世界中理解这些区分，存在更广泛的讨论。<a href="references" data-type="cite" id="cite-00003" aria-label="转至参考文献 13" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000371"><sup class="os-citation-number">13</sup></a>有学者认为，由于殖民列强划定的国家边界，民族国家概念已不再可行。当欧洲国家将其影响与控制扩展至远离本土的地区时，便进入了这样的人群聚居地：对他们而言，欧洲意义上的国家观念与其历史身份并不相容，伊拉克、苏丹与尼日利亚便为例证。为欧洲殖民列强的经济利益、明显无视当地人民传统地理分布而任意划定的边界，构成当今关于民族国家理念在现代国际体系中是否仍有一席之地这一讨论的基础。<a href="references" data-type="cite" id="cite-00004" aria-label="转至参考文献 14" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000471"><sup class="os-citation-number">14</sup></a>')
fig(B['fig-00001'],
    '喀布尔陷落后，塔利班武装人员乘坐缴获的悍马车。（图片来源：“Taliban Humvee in Kabul, August 2021 (cropped)”，美国之音新闻／维基共享资源，公有领域）',
    '塔利班武装人员坐在悍马车顶，与喀布尔其他车辆一同行驶。')
para(B['para-00010'], '由多个国家行为体组成、在一套特定规则内共同解决多国共性问题的机构，称为<span data-type="term" id="term-00005" group-by="i">政府间组织</span>。政府间组织<a href="references" data-type="cite" id="cite-00005" aria-label="转至参考文献 15" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000571"><sup class="os-citation-number">15</sup></a>是理解一国权力塑造其运作环境之范围与影响的最佳途径。拥有更多<span data-type="term" class="no-emphasis" id="term-00006" group-by="h">硬实力</span>——即更大规模经济或军队——的国家，能够利用其在其他国家中的地位，确立更贴合自身偏好的制度规范；简言之，政府间机构是强国变得更强的绝佳渠道。在最好的情形下，如<span data-type="term" class="no-emphasis" id="term-00007" group-by="U">联合国</span>，政府间组织能够形成统一的压力，促使某国作出积极改变，或联合各国支援遭受攻击的国家。在最坏的情形下，国际组织可能胁迫弱国同意某一国家的偏好，从而损害他国或整个体系的利益。')
fig(B['fig-00002'],
    '国际货币基金组织理事会。（图片来源：“The Executive Board of the International Monetary Fund, Washington, D.C. (April 19, 1999)”，国际货币基金组织，公有领域）',
    '一群身着西装的专业人士在会议室里呈半圆形列座。')
assert save(slug, d)

# ---------------- 14-3 ----------------
slug = '14-3-sovereignty-and-anarchy'
d = load(slug)
B = {b['id']: b for b in d['blocks']}
setup_headings(d, slug, TITLES[slug])
B['list-00001']['zh'] = ul_localize(B['list-00001']['en'], {
    'Explain why sovereignty is an essential element of states in the international system.': '解释主权为何是国际体系中各国的关键要素。',
    'Define anarchy in the context of the international system.': '在国际体系的语境下界定无政府状态。',
    'Explain the relationship between sovereignty and anarchy.': '解释主权与无政府状态之间的关系。',
})
para(B['para-00002'], '国家身份对一个民族至关重要，因为它赋予<span data-type="term" class="no-emphasis" id="term-00001" group-by="s">主权</span>。主权是一国无须担忧他国或实体干涉而运行自身制度的能力。主权使各国得以执行自己的法律——无论好坏——使国家能够在国界之内、以及在需要维护自身利益的局势中行使权力。')
para(B['para-00003'], '各国主张主权，固然使其得以保护自身文化认同、信念、规范与制度，但也可能阻止他国在一国行为违背联合国<span data-type="term" class="no-emphasis" id="term-00002" group-by="U">《世界人权宣言》</span>所载基本人权与人类尊严规范时出手保护无辜者。<a href="references" data-type="cite" id="cite-00001" aria-label="转至参考文献 18" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000172"><sup class="os-citation-number">18</sup></a>一国为替遭受本国政府暴力侵害的人民进行干预，可能被视为侵略行为。在此情形下，实施暴力的国家反而有权对干预国采取反制。在危害人类罪的案例中，如 20 世纪 90 年代巴尔干种族灭绝<a href="references" data-type="cite" id="cite-00002" aria-label="转至参考文献 19" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000272"><sup class="os-citation-number">19</sup></a>与卢旺达内战<a href="references" data-type="cite" id="cite-00003" aria-label="转至参考文献 20" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000372"><sup class="os-citation-number">20</sup></a>，主权使国家得以按己意行事，即便这意味着部分本国公民将因此丧生。国家还曾以主权为掩护，阻止非政府组织提供援助。例如，叙利亚<span data-type="term" class="no-emphasis" id="term-00003" group-by="A">阿萨德</span>政权曾转移本应发放给内战暴力中平民的人道援助，用以资助自身暴行。<a href="references" data-type="cite" id="cite-00004" aria-label="转至参考文献 21" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000472"><sup class="os-citation-number">21</sup></a>有时，国家还借主权之名阻止非政府组织收集国内暴行信息，或在他国试图斡旋和平时拒绝参与谈判。')
para(B['para-00005'], '由专注于保护自身利益的行为体组成的体系，必然产生<span data-type="term" id="term-00004" group-by="a">无政府状态</span><a href="references" data-type="cite" id="cite-00005" aria-label="转至参考文献 22" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000572"><sup class="os-citation-number">22</sup></a>，即不存在 overarching 的统治权威。就国际体系而言，<em data-effect="italics">无政府状态</em>指国际体系中缺乏总体秩序感。国际体系中的无政府状态与缺乏执法机制、缺乏广泛的全球政府直接相关。主权是国家身份中最重要的部分。各国力求尽可能长久地保护自身主权的意愿，确保该体系将始终保持无政府状态。')
B['para-00005']['zh'] = B['para-00005']['zh'].replace('overarching 的统治权威', '统摄一切的统治权威')
para(B['para-00006'], '尽管每个国家都有权自治，但仍需要某种途径让不同国家汇聚——体系中需要某种有序结构，使各国得以处理共同议题。联合国等政府间组织提供了论坛，使各国得以相互施压、促使一国或多国改变行为，提供暴力之外的冲突解决选项，或遵守既有规范，从而在本属无政府状态的体系中营造某种秩序表象。然而，并不存在真正的执法机构，拥有权威与能力对违反国际协定或公然违背普遍接受规范的国家施加全面后果。政府间与非政府组织为国家解决系统性层面的问题提供了有用渠道，但仍无法百分之百确信能迫使一国以特定方式行事。')
para(B['para-00007'], '对外援助与制裁是国际共同体成员可运用的选项，用以推动一国符合普遍接受的行为预期。与所有类型的国际行动一样，这些选项要发挥效力，需要尽可能多的国际共同体成员参与，且这些国家与组织愿意堵住任何漏洞，使目标国切实感受到后果。并不存在强迫一国以某种方式行事的机制。对外援助与制裁，连同条约与国际组织的行动，为国际行为体提供了若干选项，有助于塑造一国就自身与他国关系作出选择时所处的环境。')
para(B['para-00008'], '各国可通过机构合作制定旨在迫使某国改变行为的策略；然而，并没有万无一失的办法保证该国一定改变，或保证其持续维持该改变。例如，美国自 2015 年起牵头一系列谈判，力图遏制伊朗发展核武器。《联合全面行动计划》，通常称为<span data-type="term" class="no-emphasis" id="term-00005" group-by="I">伊朗核协议</span>，是在美国主导下由伊朗与英国、法国、德国、俄罗斯、中国签署的协定。该协定由<span data-type="term" class="no-emphasis" id="term-00006" group-by="O">奥巴马</span>政府谈判达成，允许伊朗重新参与贸易、尤其是石油贸易，以缓解本国经济压力；作为回报，伊朗将拆除引发全球安全关切核设施。由于美国国内政治局势，美国从未将伊朗核协议视为经批准的条约，而是选择以“行政协定”形式加入。<a href="references" data-type="cite" id="cite-00006" aria-label="转至参考文献 23" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000672"><sup class="os-citation-number">23</sup></a>若为正式条约，其条款本具约束力；但缺少正式条约，协定所含执行机制便从未成为现实。2016 年奥巴马卸任后，新当选总统唐纳德·<span data-type="term" class="no-emphasis" id="term-00007" group-by="T">特朗普</span>开始退出该协议。特朗普选择撇开协定其他当事方另行行事，恢复对伊朗的制裁，包括对继续与伊朗贸易的实体实施处罚。当协定某一关键方退出时，谈判机制的其他成员实际上无法履行各自义务，协定由此被削弱。<a href="references" data-type="cite" id="cite-00007" aria-label="转至参考文献 24" data-page-slug="references" data-page-uuid="71639b04-c328-5acd-afb5-2a9fa010a3bd" data-page-fragment="rf-0000772"><sup class="os-citation-number">24</sup></a>')
B['para-00008']['zh'] = B['para-00008']['zh'].replace('拆除引发全球安全关切核设施', '拆除引发全球安全关切的核设施')
fig(B['fig-00001'],
    '2015 年 7 月，中国、法国、德国、欧盟、伊朗、英国与美国的代表在维也纳会谈期间合影；此次会谈促成了被称为伊朗核协议的《联合全面行动计划》。（图片来源：“Iran Talks”，奥地利联邦欧洲与国际事务部／Flickr，CC BY 2.0）',
    '来自中国、法国、德国、欧盟、伊朗、英国与美国的代表在各自国旗前合影。')
assert save(slug, d)
