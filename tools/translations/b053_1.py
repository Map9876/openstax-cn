# -*- coding: utf-8 -*-
"""B053: 19.1 过渡金属及其化合物的存在、制备与性质"""
import sys, re
sys.path.insert(0, 'tools/translations')
from b053_helpers import tr, tr_fig, tr_plain_cap, common_title, finish

S = '19-1-occurrence-preparation-and-properties-of-transition-metals-and-their-compounds'
import json
D = json.load(open(f'data/books/chemistry-2e/pages/{S}.json'))
BY = {b['id']: b['en'] for b in D['blocks']}
zh = common_title(S, '19.1', '过渡金属及其化合物的存在、制备与性质')
zh['page_f34d3f79-2f26-4b2f-be4c-ac5866935553_titlecreatedbycookbook'] = '<h2 data-type="document-title" id="page_f34d3f79-2f26-4b2f-be4c-ac5866935553_titlecreatedbycookbook" data-rex-keep="true"><span class="os-number">19.1</span>\n<span class="os-divider"> </span>\n<span data-type="" itemprop="" class="os-text">过渡金属及其化合物的存在、制备与性质</span></h2>'

def put(bid, pairs):
    zh[bid] = tr(BY[bid], pairs) if not isinstance(pairs, str) else pairs

def fig(bid, cap, alt=None):
    if alt is None:
        zh[bid] = tr_plain_cap(BY[bid], cap)
    else:
        zh[bid] = tr_fig(BY[bid], cap, alt)

# 标题与小节标题
HEADS = {
 'blk-00001': ('过渡金属中的价电子', 'h4'),
 'blk-00003': ('解答', 'h4'),
 'blk-00005': ('检验你的学习', 'h4'),
 'blk-00007': ('器件中镧系元素的应用', 'h4'),
 'blk-00009': ('过渡元素的性质', 'h3'),
 'blk-00011': ('过渡金属的活性', 'h4'),
 'blk-00013': ('解答', 'h4'),
 'blk-00015': ('检验你的学习', 'h4'),
 'blk-00017': ('过渡元素的制备', 'h3'),
 'blk-00019': ('铁的分离', 'h3'),
 'blk-00021': ('铜的分离', 'h3'),
 'blk-00023': ('银的分离', 'h3'),
 'blk-00025': ('精炼氧化还原', 'h4'),
 'blk-00027': ('解答', 'h4'),
 'blk-00029': ('检验你的学习', 'h4'),
 'blk-00031': ('过渡金属化合物', 'h3'),
 'blk-00033': ('卤化物', 'h4'),
 'blk-00035': ('氧化物', 'h4'),
 'blk-00037': ('氢氧化物', 'h4'),
 'blk-00039': ('碳酸盐', 'h4'),
 'blk-00041': ('其他盐类', 'h4'),
 'blk-00043': ('高温超导体', 'h4'),
}
for bid, (txt, tag) in HEADS.items():
    zh[bid] = f'<{tag} data-type="title">{txt}</{tag}>'

put('fs-idm272953936', [
 ('Transition metals are defined as those elements that have (or readily form) partially filled ', '过渡金属是指具有（或易形成）部分填充'),
 (' orbitals. As shown in ', ' 轨道的元素。如'),
 ('The <em data-effect="italics">d</em> orbitals fill with the copper family (group 11); for this reason, the next family (group 12) are technically not transition elements. However, the group 12 elements do display some of the same chemical properties and are commonly included in discussions of transition metals. Some chemists do treat the group 12 elements as transition metals.', '<em data-effect="italics">d</em> 轨道随铜族（第 11 族）填满；因此，下一族（第 12 族）严格来说并非过渡元素。不过，第 12 族元素确实表现出若干相同的化学性质，通常也被纳入过渡金属的讨论。有些化学家确实将第 12 族元素视为过渡金属。'),
 ('Figure 19.2', '图 19.2'),
 (', the ', '所示，第 3–11 族的'),
 ('-block elements', '区元素'),
 (' in groups 3–11 are transition elements. The ', '是过渡元素。'),
 ('-block elements', '区元素'),
 (', also called ', '，也称'),
 ('inner transition metals', '内过渡金属'),
 (' (the lanthanides and actinides), also meet this criterion because the ', '（镧系元素与锕系元素）也符合这一标准，因为在'),
 (' orbitals are filled before the ', ' 轨道填充之前，'),
 (' orbital is partially occupied before the <em data-effect="italics">f</em> orbitals.', ' 轨道已部分占据。'),

 ('Figure 19.2', '图 19.2'),
 ('View Figure 19.2', '查看图 19.2'),
])
put('fs-idm165890960', [
 ('The ', ''),
 ('-block elements are divided into the ', '区元素分为'),
 ('first transition series', '第一过渡系'),
 (' (the elements Sc through Cu), the ', '（Sc 至 Cu），'),
 ('second transition series', '第二过渡系'),
 (' (the elements Y through Ag), and the ', '（Y 至 Ag）和'),
 ('third transition series', '第三过渡系'),
 (' (the element La and the elements Hf through Au). Actinium, Ac, is the first member of the ', '（La 以及 Hf 至 Au）。锕 Ac 是'),
 ('fourth transition series', '第四过渡系'),
 (', which also includes Rf through Rg.', '的第一个成员，该系还包括 Rf 至 Rg。'),
])
put('fs-idm9696240', '<p id="fs-idm9696240"><em data-effect="italics">f</em> 区元素包括 Ce 至 Lu，构成<span data-type="term" id="term-00007" group-by="l">镧系</span>（或<span data-type="term" id="term-00008" group-by="l">镧系</span>），以及 Th 至 Lr，构成<span data-type="term" id="term-00009" group-by="a">锕系</span>（或<span data-type="term" id="term-00010" group-by="a">锕系</span>）。由于镧的性质与镧系元素非常相似，通常将其视为镧系元素，尽管其电子排布使它成为第三过渡系的首个成员。同样，锕的性质使其属于锕系，尽管其电子排布使它成为第四过渡系的首个成员。</p>')
put('fs-idm166611760', '(b) 铅(II)')
put('fs-idp134314480', '(c) Ti<sup>2+</sup>')
put('fs-idm335899488', '(d) Am<sup>3+</sup>')
put('fs-idm159850848', '(e) Pd<sup>2+</sup>')
put('fs-idm286727872', '对于上述属于过渡金属的实例，判断它们各属于哪一过渡系。')
put('fs-idm150343488', [
 ('(b) Pb', '(b) Pb'),
 ('; the electrons are lost from the ', '；电子从 '),
 (' orbital. This is a main group element.', ' 轨道失去。这是主族元素。'),
 ('(c) titanium(II) ', '(c) 钛(II) '),
 ('; first transition series', '；第一过渡系'),
])
put('fs-idm158628640', '还原电位越大，反应物越易被还原。高锰酸根的还原电位最大，在此条件下是最强的氧化剂；其次是重铬酸根，二氧化钛在该组中最弱（最难被还原）。')
put('fs-idm248047376', '(d) 镅(III) [Rn]5<em data-effect="italics">f</em><sup>6</sup>；锕系元素')
put('fs-idm195995744', '(e) 钯(II) [Kr]4<em data-effect="italics">d</em><sup>8</sup>；第二过渡系')
put('fs-idm24167088', '<p id="fs-idm24167088">镧系元素（57–71 号元素）在地壳中相当丰富，尽管历史上曾被称为<span data-type="term" id="term-00011" group-by="r">稀土元素</span>。天然存在的最稀少镧系元素铥在地壳中的含量仍高于银（按质量计 4.5 <span class="os-math-in-para"><math display="inline"><semantics><mrow><mo>×</mo></mrow><annotation-xml encoding="MathML-Content"><mo>×</mo></annotation-xml></semantics></math></span> 10<sup>−5</sup>% 对 0.79 <span class="os-math-in-para"><math display="inline"><semantics><mrow><mo>×</mo></mrow><annotation-xml encoding="MathML-Content"><mo>×</mo></annotation-xml></semantics></math></span> 10<sup>−5</sup>%）。稀土元素共 17 种，包括 15 种镧系元素加上钪和钇。之所以称为“稀”，是因为过去难以经济地提取，纯样品很罕见；由于化学性质相近，将某一种镧系元素与其他元素分离十分困难。然而，较新的分离方法（如类似家用软水器中的离子交换树脂）使这些元素的分离更容易、更经济。含这些元素的矿石中，各种稀土元素的浓度通常都很低且混杂在一起。</p>')
put('fs-idm256905072', [
 ('The commercial applications of lanthanides are growing rapidly. For example, europium is important in flat screen displays found in computer monitors, cell phones, and televisions. Neodymium is useful in laptop hard drives and in the processes that convert crude oil into gasoline (', '镧系元素的商业应用正在迅速增长。例如，铕对计算机显示器、手机和电视的平板显示至关重要；钕可用于笔记本电脑硬盘以及将原油转化为汽油的工艺（'),
 ('Figure 19.3', '图 19.3'),
 ('). Holmium is found in dental and medical equipment. In addition, many alternative energy technologies rely heavily on lanthanoids. Neodymium and dysprosium are key components of hybrid vehicle engines and the magnets used in wind turbines.', '）；钬用于牙科和医疗设备。此外，许多替代能源技术也严重依赖镧系元素。钕和镝是混合动力汽车发动机及风力涡轮机磁体的关键组分。'),
 ('View Figure 19.3', '查看图 19.3'),
])
put('fs-idm102288080', [
 ('The transition elements have many properties in common with other metals. They are almost all hard, high-melting solids that conduct heat and electricity well. They readily form alloys and lose electrons to form stable cations. In addition, transition metals form a wide variety of stable ', '过渡元素与其他金属有许多共同性质。它们几乎都是坚硬、高熔点的固体，导热导电性能良好，易形成合金并失去电子生成稳定阳离子。此外，过渡金属能形成多种稳定的'),
 ('coordination compounds', '配位化合物'),
 (', in which the central metal atom or ion acts as a Lewis acid and accepts one or more pairs of electrons. Many different molecules and ions can donate lone pairs to the metal center, serving as Lewis bases. In this chapter, we shall focus primarily on the chemical behavior of the elements of the first transition series.', '，其中中心金属原子或离子作为路易斯酸，接受一对或多对电子。许多不同的分子和离子可向金属中心提供孤对电子，充当路易斯碱。本章主要讨论第一过渡系元素的化学行为。'),
])
put('fs-idm265281664', [
 ('Transition metals demonstrate a wide range of chemical behaviors. As can be seen from their reduction potentials (see ', '过渡金属表现出极为多样的化学行为。由其还原电位（见'),
 ('Appendix H', '附录 H'),
 ('), some transition metals are strong reducing agents, whereas others have very low reactivity. For example, the lanthanides all form stable 3+ aqueous cations. The driving force for such oxidations is similar to that of alkaline earth metals such as Be or Mg, forming Be', '）可见，有些过渡金属是强还原剂，而另一些反应活性很低。例如，镧系元素均形成稳定的 3+ 水合阳离子。此类氧化的驱动力与 Be、Mg 等碱土金属形成 Be'),
 (' and Mg', ' 和 Mg'),
 (' similar to that of alkaline earth metals such as Be or Mg', '与 Be 或 Mg 等碱土金属相似'),
 ('On the other hand, materials like platinum and gold have much higher reduction potentials. Their ability to resist oxidation makes them useful materials for constructing circuits and jewelry.', '另一方面，铂和金等物质的还原电位高得多。它们抗氧化能力强，因而适合用于制造电路和首饰。'),
 ('Go to Appendix H', '转到附录 H'),
])
put('fs-idm124317440', [
 ('Ions of the lighter ', '较轻的'),
 ('-block elements, such as Cr', '区元素离子，如 Cr'),
 (' form colorful hydrated ions that are stable in water. However, ions in the period just below these (Mo', ' 形成在水中稳定的彩色水合离子。然而，下一周期对应的离子（Mo'),
 (' are unstable and react readily with oxygen from the air. The majority of simple, water-stable ions formed by the heavier ', ' 不稳定，易与空气中的氧反应。较重的'),
 ('-block elements are oxyanions such as ', '区元素形成的大多数简单、水稳定的离子是含氧阴离子，如'),
 (', form colorful hydrated ions that are stable in water.', '，形成在水中稳定的彩色水合离子。'),
])
put('fs-idm66167072', [
 ('Ruthenium, osmium, rhodium, iridium, palladium, and platinum are the ', '钌、锇、铑、铱、钯和铂合称'),
 ('platinum metals', '铂族金属'),
 ('. With difficulty, they form simple cations that are stable in water, and, unlike the earlier elements in the second and third transition series, they do not form stable oxyanions.', '。它们很难形成在水中稳定的简单阳离子；与第二、第三过渡系中较靠前的元素不同，它们也不形成稳定的含氧阴离子。'),
])
put('fs-idm273645328', [
 ('Both the ', '无论是 '),
 ('- and ', '区还是 '),
 ('-block elements react with nonmetals to form binary compounds; heating is often required. These elements react with halogens to form a variety of halides ranging in oxidation state from 1+ to 6+. On heating, oxygen reacts with all of the transition elements except palladium, platinum, silver, and gold. The oxides of these latter metals can be formed using other reactants, but they decompose upon heating. The ', '区元素都能与非金属反应生成二元化合物，通常需要加热。它们与卤素反应生成氧化态从 1+ 到 6+ 的多种卤化物。加热时，氧能与除钯、铂、银、金之外的所有过渡元素反应。这几种金属的氧化物可用其他反应物制得，但受热会分解。'),
 ('-block elements, the elements of group 3, and the elements of the first transition series except copper react with aqueous solutions of acids, forming hydrogen gas and solutions of the corresponding salts.', '区元素、第 3 族元素以及除铜外的第一过渡系元素能与酸的水溶液反应，放出氢气并生成相应盐的溶液。'),
])
put('fs-idm34798016', [
 ('Transition metals can form compounds with a wide range of oxidation states. Some of the observed oxidation states of the elements of the first transition series are shown in ', '过渡金属能形成氧化态范围很广的化合物。第一过渡系元素已观察到的部分氧化态示于'),
 ('Figure 19.4', '图 19.4'),
 ('. As we move from left to right across the first transition series, we see that the number of common oxidation states increases at first to a maximum towards the middle of the table, then decreases. The values in the table are typical values; there are other known values, and it is possible to synthesize new additions. For example, in 2014, researchers were successful in synthesizing a new oxidation state of iridium (9+).', '。沿第一过渡系从左向右，常见氧化态的数目先增加，在接近中部时达到最大，随后减少。表中的数值是典型值；还存在其他已知氧化态，并可能合成新的氧化态。例如，2014 年研究人员成功合成了铱的一种新氧化态（9+）。'),
 ('View Figure 19.4', '查看图 19.4'),
])
put('fs-idm168637008', [
 ('For the elements scandium through manganese (the first half of the first transition series), the highest oxidation state corresponds to the loss of all of the electrons in both the ', '对于钪至锰（第一过渡系前半段）的元素，最高氧化态对应于价层'),
 (' orbitals of their valence shells. The titanium(IV) ion, for example, is formed when the titanium atom loses its two 3', ' 和 '),
 (' electrons. These highest oxidation states are the most stable forms of scandium, titanium, and vanadium. However, it is not possible to continue to remove all of the valence electrons from metals as we continue through the series. Iron is known to form oxidation states from 2+ to 6+, with iron(II) and iron(III) being the most common. Most of the elements of the first transition series form ions with a charge of 2+ or 3+ that are stable in water, although those of the early members of the series can be readily oxidized by air.', ' 轨道中的全部电子失去。例如，钛原子失去两个 3'),
 (' and two 4', ' 电子和两个 4'),
 (' electrons to form Ti(IV)', ' 电子后形成 Ti(IV)'),
 ('The titanium(IV) ion, for example, is formed when the titanium atom loses its two 3', '例如，钛原子失去两个 3'),
 (' electrons.', ' 电子。'),
])
put('fs-idm217974912', [
 ('The elements of the second and third transition series generally are more stable in higher oxidation states than are the elements of the first series. In general, the atomic radius increases down a group, which leads to the ions of the second and third series being larger than are those in the first series. Removing electrons from orbitals that are located farther from the nucleus is easier than removing electrons close to the nucleus. For example, molybdenum and tungsten, members of group 6, are limited mostly to an oxidation state of 6+ in aqueous solution. Chromium, the lightest member of the group, forms stable Cr', '第二、第三过渡系的元素通常比第一过渡系元素在高氧化态下更稳定。一般而言，沿族向下原子半径增大，因此第二、第三过渡系的离子比第一过渡系更大。从离核较远的轨道移去电子，比移去靠近核的电子更容易。例如，第 6 族的钼和钨在水溶液中主要限于 6+ 氧化态；该族最轻的成员铬在水中形成稳定的 Cr'),
 (' ions in water and, in the absence of air, less stable Cr', ' 离子，在无空气条件下则形成较不稳定的 Cr'),
 (' ions. The sulfide with the highest oxidation state for chromium is Cr', ' 离子。铬的最高氧化态硫化物是 Cr'),
 (', which contains the Cr', '，其中含 Cr'),
 (' ion. Molybdenum and tungsten form sulfides in which the metals exhibit oxidation states of 4+ and 6+.', ' 离子。钼和钨形成的硫化物中，金属呈现 4+ 和 6+ 氧化态。'),
])
put('fs-idm265294720', [
 ('Ancient civilizations knew about iron, copper, silver, and gold. The time periods in human history known as the Bronze Age and Iron Age mark the advancements in which societies learned to isolate certain metals and use them to make tools and goods. Naturally occurring ores of copper, silver, and gold can contain high concentrations of these metals in elemental form (', '古代文明早已认识铁、铜、银和金。人类历史上的青铜时代与铁器时代，标志着社会学会分离某些金属并用它们制造工具和器物。天然存在的铜、银、金矿石中可能含有高浓度的单质态金属（'),
 ('Figure 19.5', '图 19.5'),
 ('). Iron, on the other hand, occurs on earth almost exclusively in oxidized forms, such as rust (Fe', '）。另一方面，铁在地球上几乎只以氧化态存在，如铁锈（Fe'),
 ('). The earliest known iron implements were made from iron meteorites. Surviving iron artifacts dating from approximately 4000 to 2500 BC are rare, but all known examples contain specific alloys of iron and nickel that occur only in extraterrestrial objects, not on earth. It took thousands of years of technological advances before civilizations developed iron ', '）。已知最早的铁制工具由铁陨石制成。约公元前 4000 至 2500 年留存的铁器十分罕见，但所有已知样品都含有特定的铁镍合金，这种合金只见于地外天体而非地球。人类经历了数千年的技术进步，才掌握铁的'),
 (', the ability to extract a pure element from its naturally occurring ores and for iron tools to become common.', '，即从天然矿石中提取纯元素，铁制工具才得以普及。'),
 ('View Figure 19.5', '查看图 19.5'),
])
put('fs-idm229647584', '一般而言，过渡元素从多种矿石中的矿物里提取。然而，其回收难易程度差别很大。')
put('fs-idm221083280', '一般说来，将 d 区元素的离子还原为单质并不困难。碳是足够强的还原剂，可用于此目的；对于更活泼的金属，则采用电解还原。')
put('fs-idm203669440', '我们将讨论铁、铜和银的分离工艺，因为这三种工艺说明了从矿石中提取金属的若干原理。')
put('fs-idm273763504', [
 ('Preliminary treatment. In general, there is an initial treatment of the ores to make them suitable for the extraction of the metals. This usually involves crushing or grinding the ore, concentrating the metal-bearing components, and sometimes treating these substances chemically to convert them into compounds that are easier to reduce to the metal.', '预处理。通常先对矿石进行初步处理，使其适于提取金属。一般包括破碎或研磨矿石、富集含金属组分，有时还对这些物质进行化学处理，转化为更易还原为金属的化合物。'),
 ('Smelting. The next step is the extraction of the metal in the molten state, a process called smelting, which includes reduction of the metallic compound to the metal. Impurities may be removed by the addition of a compound that forms a slag—a substance with a low melting point that can be readily separated from the molten metal.', '熔炼。下一步是提取熔融态金属，这一工艺称为熔炼，包括将金属化合物还原为金属。可加入能形成炉渣的化合物来除去杂质；炉渣熔点低，易于与熔融金属分离。'),
 ('Refining. The final step in the recovery of a metal is refining the metal. Low boiling metals such as zinc and mercury can be refined by distillation. When fused on an inclined table, low melting metals like tin flow away from higher-melting impurities. Electrolysis is another common method for refining metals.', '精炼。金属回收的最后一步是精炼。锌、汞等低沸点金属可用蒸馏法精炼；锡等低熔点金属在斜面上熔炼时可与高熔点杂质分离。电解也是常用的金属精炼方法。'),
])
put('fs-idm124659712', [
 ('The early application of iron to the manufacture of tools and weapons was possible because of the wide distribution of iron ores and the ease with which iron compounds in the ores could be reduced by carbon. For a long time, charcoal was the form of carbon used in the reduction process. The production and use of iron became much more widespread about 1620, when coke was introduced as the reducing agent. Coke is a form of carbon formed by heating coal in the absence of air to remove impurities.', '铁能早期用于制造工具和武器，是因为铁矿分布广泛，且矿石中的铁化合物容易被碳还原。很长一段时间里，还原过程使用的碳是木炭。约在 1620 年引入焦炭作还原剂后，铁的生产和使用才大幅普及。焦炭是在隔绝空气条件下加热煤、除去杂质而得到的一种碳。'),
])
put('fs-idm281682464', [
 ('The first step in the metallurgy of iron is usually roasting the ore (heating the ore in air) to remove water, decomposing carbonates into oxides, and converting sulfides into oxides. The oxides are then reduced in a blast furnace that is 80–100 feet high and about 25 feet in diameter (', '炼铁的第一步通常是焙烧矿石（在空气中加热矿石），以除去水、使碳酸盐分解为氧化物、并将硫化物转化为氧化物。随后氧化物在高炉中被还原；高炉高 80–100 英尺、直径约 25 英尺（'),
 ('Figure 19.6', '图 19.6'),
 (') in which the roasted ore, coke, and limestone (impure CaCO', '），焙烧过的矿石、焦炭和石灰石（不纯的 CaCO'),
 (') are introduced continuously into the top. Molten iron and slag are withdrawn at the bottom. The entire stock in a furnace may weigh several hundred tons.', '）从炉顶连续加入，熔融铁和炉渣从炉底排出。一座高炉内的全部炉料可达数百吨。'),
 ('View Figure 19.6', '查看图 19.6'),
])
put('fs-idm10649664', '高炉近底部设有喷嘴，预热空气经喷嘴鼓入炉内。空气一进入，喷嘴附近的焦炭即被氧化为二氧化碳，并放出大量热。炽热的二氧化碳向上穿过上方白热的焦炭层，被还原为一氧化碳：')
put('fs-idm133582016', [
 ('The carbon monoxide serves as the reducing agent in the upper regions of the furnace. The individual reactions are indicated in ', '一氧化碳在高炉上部充当还原剂。各步反应示于'),
 ('Figure 19.6', '图 19.6'),
 ('.', '。'),
 ('View Figure 19.6', '查看图 19.6'),
])
put('fs-idm63036992', '铁氧化物在高炉上部被还原。在中部区域，石灰石（碳酸钙）分解，生成的氧化钙与矿石中的二氧化硅及硅酸盐结合形成炉渣。炉渣主要是硅酸钙，并含有矿石中大部分无商业价值的组分：')
put('fs-idm228002320', [
 ('Just below the middle of the furnace, the temperature is high enough to melt both the iron and the slag. They collect in layers at the bottom of the furnace; the less dense slag floats on the iron and protects it from oxidation. Several times a day, the slag and molten iron are withdrawn from the furnace. The iron is transferred to casting machines or to a steelmaking plant (', '在高炉中部稍下处，温度已高到足以使铁和炉渣同时熔化。它们分层积聚在炉底；密度较小的炉渣浮在铁液上，保护铁不被氧化。每天数次将炉渣和铁水从炉中排出，铁水送往铸造机或炼钢厂（'),
 ('Figure 19.7', '图 19.7'),
 (').', '）。'),
 ('View Figure 19.7', '查看图 19.7'),
])
put('fs-idm133853008', [
 ('Much of the iron produced is refined and converted into steel. ', '所产铁的大部分经精炼转化为钢。'),
 ('Steel', '钢'),
 (' is made from iron by removing impurities and adding substances such as manganese, chromium, nickel, tungsten, molybdenum, and vanadium to produce alloys with properties that make the material suitable for specific uses. Most steels also contain small but definite percentages of carbon (0.04%–2.5%). However, a large part of the carbon contained in iron must be removed in the manufacture of steel; otherwise, the excess carbon would make the iron brittle.', '由铁制得，方法是除去杂质并加入锰、铬、镍、钨、钼、钒等物质，形成具有特定适用性能的合金。大多数钢还含有少量但确定的碳（0.04%–2.5%）。不过炼钢时必须除去铁中的大部分碳，否则过量碳会使铁变脆。'),
])
put('fs-idm9895472', [
 ('The most important ores of copper contain copper sulfides (such as covellite, CuS), although copper oxides (such as tenorite, CuO) and copper hydroxycarbonates [such as malachite, Cu', '最重要的铜矿含铜硫化物（如铜蓝 CuS），不过也可见铜氧化物（如黑铜矿 CuO）和碱式碳酸铜［如孔雀石 Cu'),
 ('] are sometimes found. In the production of copper metal, the concentrated sulfide ore is roasted to remove part of the sulfur as sulfur dioxide. The remaining mixture, which consists of Cu', '］。炼制金属铜时，先焙烧富集后的硫化矿，使部分硫以二氧化硫形式除去。所得混合物含 Cu'),
 (', is mixed with limestone, which serves as a flux (a material that aids in the removal of impurities), and heated. Molten slag forms as the iron and silica are removed by Lewis acid-base reactions:', '，与起熔剂作用（帮助除杂）的石灰石混合后加热。铁和二氧化硅通过路易斯酸碱反应被除去，形成熔融炉渣：'),
 (', FeS, FeO, and SiO', '、FeS、FeO 和 SiO'),
 ('] are sometimes found.', '］。'),
])
put('fs-idm271030272', '在这些反应中，二氧化硅作为路易斯酸，接受来自路易斯碱（氧化物离子）的一对电子。')
put('fs-idm805984', [
 ('Reduction of the Cu', '熔炼后残余 Cu'),
 (' that remains after smelting is accomplished by blowing air through the molten material. The air converts part of the Cu', ' 的还原，是通过向熔融物中鼓风完成的。空气将部分 Cu'),
 (' into Cu', ' 转化为 Cu'),
 ('. As soon as copper(I) oxide is formed, it is reduced by the remaining copper(I) sulfide to metallic copper:', '。氧化亚铜一旦生成，即被剩余的硫化亚铜还原为金属铜：'),
])
put('fs-idm220043616', [
 ('The copper obtained in this way is called blister copper because of its characteristic appearance, which is due to the air blisters it contains (', '这样得到的铜称为粗铜（泡铜），因其含有气泡而呈现特有外观（'),
 ('Figure 19.8', '图 19.8'),
 ('). This impure copper is cast into large plates, which are used as anodes in the electrolytic refining of the metal (which is described in the chapter on electrochemistry).', '）。这种不纯铜被浇铸成大板，用作金属电解精炼的阳极（详见电化学一章）。'),
 ('View Figure 19.8', '查看图 19.8'),
])
put('fs-idm220441776', [
 ('Silver sometimes occurs in large nuggets (', '银有时以大块自然银出现（'),
 ('Figure 19.9', '图 19.9'),
 (') but more frequently in veins and related deposits. At one time, panning was an effective method of isolating both silver and gold nuggets. Due to their low reactivity, these metals, and a few others, occur in deposits as nuggets. The discovery of platinum was due to Spanish explorers in Central America mistaking platinum nuggets for silver. When the metal is not in the form of nuggets, it often useful to employ a process called ', '），但更常见于矿脉及相关矿床。曾几何时，淘洗是分离银块和金块的有效方法。由于反应活性低，这些金属及少数其他金属以自然块形式存在于矿床中。铂的发现源于中美洲的西班牙探险者将铂块误认为银。当金属不以自然块形式存在时，常采用称为'),
 ('hydrometallurgy', '湿法冶金'),
 (' to separate silver from its ores.', ' 的工艺从矿石中分离银。'),
 ('Hydrology involves the separation of a metal from a mixture by first converting it into soluble ions and then extracting and reducing them to precipitate the pure metal. In the presence of air, alkali metal cyanides readily form the soluble dicyanoargentate(I) ion,', '湿法冶金先将金属转化为可溶性离子，再萃取并还原以析出纯金属。在有空气存在时，碱金属氰化物易与银金属或含银化合物生成可溶的二氰合银(I)离子，'),
 ('View Figure 19.9', '查看图 19.9'),
])
put('fs-idm186150352', '加入锌或铁(II)离子作为还原剂，可使银从氰化物溶液中沉淀析出：')
put('fs-idm132205648', '解释为什么进行该反应必须有氧存在。为什么反应不能按如下方式发生：')
put('fs-idm56411488', '过渡元素简单化合物中的化学键从离子型到共价型不等。低氧化态时形成离子化合物；高氧化态时形成共价化合物或多原子离子。氧化态的变化使这些化合物具有以金属为基础的氧化还原化学。下面介绍几类含过渡系元素的化合物。')
put('fs-idm280878848', '各过渡元素的无水卤化物可由金属与卤素直接反应制得。例如：')
put('fs-idm101653392', '将金属卤化物与更多金属一同加热，可得到该金属较低氧化态的卤化物：')
put('fs-idm231487104', [
 ('The stoichiometry of the metal halide that results from the reaction of the metal with a halogen is determined by the relative amounts of metal and halogen and by the strength of the halogen as an oxidizing agent. Generally, fluorine forms fluoride-containing metals in their highest oxidation states. The other halogens may not form analogous compounds.', '金属与卤素反应所得卤化物的化学计量比，取决于金属与卤素的相对用量以及卤素作为氧化剂的强弱。通常氟能使金属形成最高氧化态的氟化物，其他卤素则未必能形成类似化合物。'),
])
put('fs-idm285008384', '一般地，制备第一过渡系金属卤化物的稳定水溶液，是向碳酸盐、氢氧化物、氧化物或其他含碱性阴离子的化合物中加入氢卤酸。示例反应如下：')
put('fs-idm297623344', '第一过渡系的大多数金属也溶于酸，生成盐溶液并放出氢气。例如：')
put('fs-idm56007728', [
 ('The polarity of bonds with transition metals varies based not only upon the electronegativities of the atoms involved but also upon the oxidation state of the transition metal. Remember that bond polarity is a continuous spectrum with electrons being shared evenly (covalent bonds) at one extreme and electrons being transferred completely (ionic bonds) at the other. No bond is ever 100% ionic, and the degree to which the electrons are evenly distributed determines many properties of the compound. Transition metal halides with low oxidation numbers form more ionic bonds. For example, titanium(II) chloride and titanium(III) chloride (TiCl', '与过渡金属成键的极性不仅取决于所涉原子的电负性，还取决于过渡金属的氧化态。请记住，键的极性是一个连续谱：一端是电子均匀共享（共价键），另一端是电子完全转移（离子键）。没有任何键是 100% 离子性的，电子分布均匀的程度决定了化合物的许多性质。氧化数较低的过渡金属卤化物形成的键更具离子性。例如，氯化钛(II)和氯化钛(III)（TiCl'),
 (' and TiCl', ' 和 '),
 (' have high melting points that are characteristic of ionic compounds, but titanium(IV) chloride (TiCl', ' 熔点很高，具有离子化合物的特征；而氯化钛(IV)（TiCl'),
 (') is a volatile liquid, consistent with having covalent titanium-chlorine bonds. All halides of the heavier ', '）是易挥发液体，与共价的钛—氯键相符。较重'),
 ('-block elements have significant covalent characteristics.', '区元素的所有卤化物都具有显著的共价特征。'),
])
put('fs-idm120512480', '过渡金属在高氧化态下的共价行为，可由金属四卤化物与水的反应体现。与共价的四氯化硅类似，钛和钒的四卤化物与水反应生成含相应氢卤酸和金属氧化物的溶液：')
put('fs-idm37820064', [
 ('As with the halides, the nature of bonding in oxides of the transition elements is determined by the oxidation state of the metal. Oxides with low oxidation states tend to be more ionic, whereas those with higher oxidation states are more covalent. These variations in bonding are because the electronegativities of the elements are not fixed values. The electronegativity of an element increases with increasing oxidation state. Transition metals in low oxidation states have lower electronegativity values than oxygen; therefore, these metal oxides are ionic. Transition metals in very high oxidation states have electronegativity values close to that of oxygen, which leads to these oxides being covalent.', '与卤化物一样，过渡元素氧化物中键的性质也由金属的氧化态决定。低氧化态氧化物偏离子性，高氧化态氧化物偏共价性。成键之所以有这些变化，是因为元素的电负性并非固定值：元素的电负性随氧化态升高而增大。低氧化态过渡金属的电负性低于氧，故其氧化物为离子型；极高氧化态过渡金属的电负性接近氧，因而其氧化物为共价型。'),
])
put('fs-idm266677536', '第一过渡系的氧化物可由金属在空气中加热制得。这些氧化物为 Sc<sub>2</sub>O<sub>3</sub>、TiO<sub>2</sub>、V<sub>2</sub>O<sub>5</sub>、Cr<sub>2</sub>O<sub>3</sub>、Mn<sub>3</sub>O<sub>4</sub>、Fe<sub>3</sub>O<sub>4</sub>、Co<sub>3</sub>O<sub>4</sub>、NiO 和 CuO。')
put('fs-idm63480000', '此外，在惰性气氛中加热相应的氢氧化物、碳酸盐或草酸盐，也可制得这些氧化物及金属处于不同氧化态的其他氧化物。加热草酸亚铁可制得氧化亚铁，加热氢氧化钴(II)可制得氧化钴(II)：')
put('fs-idm10688720', [
 ('With the exception of CrO', '除 CrO'),
 (' and Mn', ' 和 Mn'),
 (' transition metal oxides are not soluble in water. They can react with acids and, in a few cases, with bases. Overall, oxides of transition metals with the lowest oxidation states are basic (and react with acids), the intermediate ones are amphoteric, and the highest oxidation states are primarily acidic. Basic metal oxides at a low oxidation state react with aqueous acids to form solutions of salts and water. Examples include the reaction of cobalt(II) oxide accepting protons from nitric acid, and scandium(III) oxide accepting protons from hydrochloric acid:', ' 外，过渡金属氧化物不溶于水。它们可与酸反应，少数情况下也与碱反应。总体而言，氧化态最低的过渡金属氧化物呈碱性（与酸反应），中间氧化态的呈两性，最高氧化态的主要呈酸性。低氧化态的碱性金属氧化物与酸的水溶液反应生成盐溶液和水，例如氧化钴(II)接受硝酸的质子、氧化钪(III)接受盐酸的质子：'),
])
put('fs-idm245147888', [
 ('The oxides of metals with oxidation states of 4+ are amphoteric, and most are not soluble in either acids or bases. Vanadium(V) oxide, chromium(VI) oxide, and manganese(VII) oxide are acidic. They react with solutions of hydroxides to form salts of the oxyanions ', '氧化态为 4+ 的金属氧化物呈两性，多数既不溶于酸也不溶于碱。五氧化二钒、三氧化铬和七氧化二锰呈酸性，它们与氢氧化物溶液反应生成含氧阴离子'),
 (' For example, the complete ionic equation for the reaction of chromium(VI) oxide with a strong base is given by:', ' 的盐。例如，三氧化铬与强碱反应的完整离子方程式为：'),
])
put('fs-idm157337968', '向第一过渡系金属盐的水溶液中加入可溶性氢氧化物时，会形成凝胶状沉淀。例如，向硫酸钴溶液中加入氢氧化钠溶液，生成粉色或蓝色的氢氧化钴(II)凝胶状沉淀。净离子方程式为：')
put('fs-idm283327776', '在此例及许多其他情形中，这些沉淀是含过渡金属离子、氢氧根离子以及与过渡金属配位的水的氢氧化物。在另一些情形中，沉淀是由金属离子、氧化物离子和水合水组成的水合氧化物：')
put('fs-idm274774064', '第一过渡系的许多元素形成难溶碳酸盐。向过渡金属盐溶液中加入可溶性碳酸盐即可制得这些碳酸盐。例如，由硝酸镍和碳酸钠溶液按如下净离子方程式可制得碳酸镍：')
put('fs-idm114523632', '在许多方面，第一过渡系元素的化学行为与主族金属非常相似。特别是，用于制备主族金属盐的同类反应也可用于制备这些元素的简单离子型盐。')
put('fs-idm149455392', '比氢活泼的金属与相应的酸反应，可制得多种盐：金属钪与氢溴酸反应生成溴化钪溶液：')
put('fs-idm10380608', '刚才讨论的常见化合物也可用于制备盐，涉及的反应包括氧化物、氢氧化物或碳酸盐与酸的反应。例如：')
put('fs-idm227415440', '涉及可溶性盐的取代反应可用于制备难溶盐。例如：')
put('fs-idm177573840', '在本节关于氧化物的讨论中，我们看到过渡元素的共价氧化物与氢氧化物反应，可生成含过渡元素含氧阴离子的盐。')
put('fs-idm158151328', [
 ('A ', ''),
 ('superconductor', '超导体'),
 (' is a substance that conducts electricity with no resistance. This lack of resistance means that there is no energy loss during the transmission of electricity. This would lead to a significant reduction in the cost of electricity.', '是电阻为零、能够导电的物质。没有电阻意味着输电过程中没有能量损耗，从而可大幅降低供电成本。'),
])
put('fs-idm108337904', '目前常用的商业超导材料（如 NbTi 和 Nb<sub>3</sub>Sn）须冷却至 23 K（−250 °C）以下才呈现超导性。这需要使用沸点为 4 K、价格昂贵且操作困难的液氦。液氦成本阻碍了超导体的广泛应用。')
put('fs-idm164474192', '20 世纪 80 年代最令人振奋的科学发现之一，是表征出在 90 K 以上温度即显示超导性的化合物。（与液氦相比，90 K 已算高温。）典型的高温超导材料是含钇（或若干稀土元素之一）、钡、铜且比例为 1:2:3 的氧化物。该离子型钇化合物的化学式为 YBa<sub>2</sub>Cu<sub>3</sub>O<sub>7</sub>。')
put('fs-idm179555344', [
 ('The new materials become superconducting at temperatures close to 90 K (', '这些新材料在接近 90 K 时即变为超导体（'),
 ('Figure 19.10', '图 19.10'),
 ('), temperatures that can be reached by cooling with liquid nitrogen (boiling temperature of 77 K). Not only are liquid nitrogen-cooled materials easier to handle, but the cooling costs are also about 1000 times lower than for liquid helium.', '），这一温度用液氮（沸点 77 K）冷却即可达到。用液氮冷却不仅操作更方便，冷却成本也比液氦低约 1000 倍。'),
 ('View Figure 19.10', '查看图 19.10'),
])
put('eip-125', '同期进一步的进展包括能在更高温度下超导、且材料种类更广的物质。杜邦公司由 Uma Chowdry 和 Arthur Sleight 领导的团队发现了铋-锶-铜-氧体系，其超导温度高达 110 K，且重要的是不含稀土元素。此后数十年研究持续推进，直到 2020 年罗切斯特大学 Ranga Dias 领导的小组宣布研制出室温超导体，为广泛应用打开了大门。要实现这些材料的潜力还需更多研发，但前景十分可观。')
put('fs-idm125315648', [
 ('Although the brittle, fragile nature of these materials presently hampers their commercial applications, they have tremendous potential that researchers are hard at work improving their processes to help realize. Superconducting transmission lines would carry current for hundreds of miles with no loss of power due to resistance in the wires. This could allow generating stations to be located in areas remote from population centers and near the natural resources necessary for power production. The first project demonstrating the viability of high-temperature superconductor power transmission was established in New York in 2008.', '尽管这些材料脆而易碎，目前仍妨碍其商业应用，但它们潜力巨大，研究人员正努力改进工艺以实现之。超导输电线可输送电流数百英里而不因导线电阻损失功率，这使发电站可建在远离人口中心、靠近发电所需自然资源的地方。2008 年，纽约建立了首个展示高温超导输电可行性的项目。'),
])
put('fs-idm295056864', [
 ('Researchers are also working on using this technology to develop other applications, such as smaller and more powerful microchips. In addition, high-temperature superconductors can be used to generate magnetic fields for applications such as medical devices, magnetic levitation trains, and containment fields for nuclear fusion reactors (', '研究人员还在致力于利用该技术开发其他应用，如更小、更强的微芯片。此外，高温超导体可用于产生磁场，应用于医疗设备、磁悬浮列车以及核聚变反应堆的约束磁场（'),
 ('Figure 19.11', '图 19.11'),
 (').', '）。'),
 ('View Figure 19.11', '查看图 19.11'),
])

# 图注与 alt（长 alt 保留其描述性内容，译出图注与可简短处理的 alt）
fig('CNX_Chem_19_01_PeriodicEConfig',
    '过渡金属位于元素周期表第 3–11 族。内过渡金属位于表体下方的两行中。')
fig('CNX_Chem_19_01_Lanthanoid',
    '(a) 铕用于电视、计算机显示器和手机的显示屏。(b) 钕磁体常见于计算机硬盘。（b 图来源：“KUERT Datenrettung”/Flickr 作品改编）')
fig('CNX_Chem_19_01_Oxistatra', '第一过渡系的过渡金属可形成具有不同氧化态的化合物。')
fig('CNX_Chem_19_01_CuFeAu',
    '过渡金属在自然界中以多种形式存在，例如 (a) 天然铜块、(b) 金矿沉积和 (c) 含氧化铁的矿石。（a 图来源：http://images-of-elements.com/copper-2.jpg 作品改编；c 图来源：http://images-of-elements.com/iron-ore.jpg 作品改编）')
fig('CNX_Chem_19_01_BlastFurn',
    '高炉内不同温度区发生不同反应。一氧化碳在较热的底部区域生成，向上流动，在上部区域经一系列反应将铁氧化物还原为纯铁。')
fig('CNX_Chem_19_01_Steel', '熔融铁正被浇铸成钢。（来源：Clint Budd）')
fig('CNX_Chem_19_01_BlisterCu', '粗铜（泡铜）在含铜矿石转化为纯铜的过程中获得。（来源：“Tortie tude”/Wikimedia Commons）')
fig('CNX_Chem_19_01_Ag', '天然单质银可呈自然银块 (a) 或矿脉 (b) 形式存在。（a 图来源：“Teravolt”/Wikimedia Commons 作品改编；b 图来源：James St. John）')
fig('CNX_Chem_19_01_ResTemp', '高温超导体 YBa<sub>2</sub>Cu<sub>3</sub>O<sub>7</sub> 的电阻随温度变化。注意 92 K 以下电阻降为零，此时物质进入超导态。')
fig('CNX_Chem_19_01_Maglevtrai',
    '(a) 磁悬浮列车利用超导技术沿轨道运行。(b) 可用这样的碟状超导体使磁体悬浮。（a 图来源：Alex Needham 作品改编；b 图来源：Kevin Jarrett 作品改编）')

# 精确整块覆盖（跨标签英文）
# 构建精确整块覆盖（跨标签英文）
by = BY
FULL = {}
z = by['fs-idm272953936']
for a,b in [
 ('Transition metals are defined as those elements that have (or readily form) partially filled ', '过渡金属是指具有（或易形成）部分填充 '),
 (' orbitals. As shown in ', ' 轨道的元素。如'),
 ('aria-label="View Figure 19.2">Figure 19.2', 'aria-label="查看图 19.2">图 19.2'),
 ('<em data-effect="italics">d</em>-block elements', '<em data-effect="italics">d</em> 区元素'),
 ('<em data-effect="italics">f</em>-block elements', '<em data-effect="italics">f</em> 区元素'),
 (' in groups 3–11 are transition elements. The ', ' 在第 3–11 族的是过渡元素。'),
 (', also called ', '，也称'),
 ('<em data-effect="italics">inner transition metals</em>', '<em data-effect="italics">内过渡金属</em>'),
 (' (the lanthanides and actinides), also meet this criterion because the ', '（镧系元素与锕系元素）也符合这一标准，因为在 '),
 (' orbital is partially occupied before the ', ' 轨道已部分占据，而 '),
 ('<em data-effect="italics">f</em> orbitals.', '<em data-effect="italics">f</em> 轨道尚未填满。'),
 ('The <em data-effect="italics">d</em> orbitals fill with the copper family (group 11); for this reason, the next family (group 12) are technically not transition elements. However, the group 12 elements do display some of the same chemical properties and are commonly included in discussions of transition metals. Some chemists do treat the group 12 elements as transition metals.', '<em data-effect="italics">d</em> 轨道随铜族（第 11 族）填满；因此，下一族（第 12 族）严格来说并非过渡元素。不过，第 12 族元素确实表现出若干相同的化学性质，通常也被纳入过渡金属的讨论。有些化学家确实将第 12 族元素视为过渡金属。'),
]:
    assert a in z, a[:60]
    z = z.replace(a,b)
FULL['fs-idm272953936'] = z

z = by['fs-idm265294720']
for a,b in [
 ('Ancient civilizations knew about iron, copper, silver, and gold.', '古代文明早已认识铁、铜、银和金。'),
 ('The time periods in human history known as the Bronze Age and Iron Age mark the advancements in which societies learned to isolate certain metals and use them to make tools and goods.', '人类历史上的青铜时代与铁器时代，标志着社会学会分离某些金属并用它们制造工具和器物。'),
 ('Naturally occurring ores of copper, silver, and gold can contain high concentrations of these metals in elemental form (', '天然存在的铜、银、金矿石中可能含有高浓度的单质态金属（'),
 ('aria-label="View Figure 19.5">Figure 19.5', 'aria-label="查看图 19.5">图 19.5'),
 ('). Iron, on the other hand, occurs on earth almost exclusively in oxidized forms, such as rust (Fe', '）。另一方面，铁在地球上几乎只以氧化态存在，如铁锈（Fe'),
 ('). The earliest known iron implements were made from iron meteorites. Surviving iron artifacts dating from approximately 4000 to 2500 BC are rare, but all known examples contain specific alloys of iron and nickel that occur only in extraterrestrial objects, not on earth. It took thousands of years of technological advances before civilizations developed iron ', '）。已知最早的铁制工具由铁陨石制成。约公元前 4000 至 2500 年留存的铁器十分罕见，但所有已知样品都含有特定的铁镍合金，这种合金只见于地外天体而非地球。人类经历了数千年的技术进步，才掌握铁的'),
 ('<span data-type="term" id="term-00014" group-by="s">smelting</span>', '<span data-type="term" id="term-00014" group-by="s">熔炼</span>'),
 (', the ability to extract a pure element from its naturally occurring ores and for iron tools to become common.', '，即从天然矿石中提取纯元素，铁制工具才得以普及。'),
]:
    assert a in z, a[:60]
    z = z.replace(a,b)
FULL['fs-idm265294720'] = z

z = by['fs-idm220441776']
for a,b in [
 ('Silver sometimes occurs in large nuggets (', '银有时以大块自然银出现（'),
 ('aria-label="View Figure 19.9">Figure 19.9', 'aria-label="查看图 19.9">图 19.9'),
 (') but more frequently in veins and related deposits. At one time, panning was an effective method of isolating both silver and gold nuggets. Due to their low reactivity, these metals, and a few others, occur in deposits as nuggets. The discovery of platinum was due to Spanish explorers in Central America mistaking platinum nuggets for silver. When the metal is not in the form of nuggets, it often useful to employ a process called ', '），但更常见于矿脉及相关矿床。曾几何时，淘洗是分离银块和金块的有效方法。由于反应活性低，这些金属及少数其他金属以自然块形式存在于矿床中。铂的发现源于中美洲的西班牙探险者将铂块误认为银。当金属不以自然块形式存在时，常采用称为'),
 ('<span data-type="term" id="term-00016" group-by="h">hydrometallurgy</span>', '<span data-type="term" id="term-00016" group-by="h">湿法冶金</span>'),
 (' to separate silver from its ores.', ' 的工艺从矿石中分离银。'),
 ('Hydrology involves the separation of a metal from a mixture by first converting it into soluble ions and then extracting and reducing them to precipitate the pure metal. In the presence of air, alkali metal cyanides readily form the soluble dicyanoargentate(I) ion,', '湿法冶金先将金属转化为可溶性离子，再萃取并还原以析出纯金属。在有空气存在时，碱金属氰化物易与银金属或含银化合物生成可溶的二氰合银(I)离子，'),
 (' and AgCl. Representative equations are:', ' 和 AgCl 生成。代表性反应式为：'),
 ('from silver metal or silver-containing compounds such as Ag', '由银金属或含银化合物如 Ag'),
]:
    assert a in z, a[:60]
    z = z.replace(a,b)
FULL['fs-idm220441776'] = z

zh.update(FULL)
finish(S, '过渡金属及其化合物的存在、制备与性质', zh)
