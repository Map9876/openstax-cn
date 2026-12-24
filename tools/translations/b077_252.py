# -*- coding: utf-8 -*-
"""B077: 25.2 Green Algae: Precursors of Land Plants"""
import sys
sys.path.insert(0, 'tools/translations')
from b077_helper import by, p, ul, h_block, section_head, ol_block, fig_tr, full_replace, save, title_block

slug = '25-2-green-algae-precursors-of-land-plants'
b = by(slug)
z = {
 'title-' + slug: title_block('25', '25', '25.2 绿藻：陆生植物的先驱'),
 'abstract-1': p('abstract-1', '学完本节后，你将能够：'),
 'abstract-2': ul(b['abstract-2'], [
   '描述绿藻与陆生植物共有的性状',
   '解释为何轮藻类被认为是陆生植物最近的藻类亲缘类群',
   '解释 DNA 序列比较分析如何重塑当前的系统发育关系',
 ]),
 'page_ee21a512-94cb-4665-89d6-ae9e0484ccfb_titlecreatedbycookbook':
   section_head(b['page_ee21a512-94cb-4665-89d6-ae9e0484ccfb_titlecreatedbycookbook'],
                '绿藻：陆生植物的先驱'),
 'para-00001': p('para-00001', '学完本节后，你将能够：'),
 'list-00001': ul(b['list-00001'], [
   '描述绿藻与陆生植物共有的性状',
   '解释为何轮藻类被认为是陆生植物最近的藻类亲缘类群',
   '解释 DNA 序列比较分析如何重塑当前的系统发育关系',
 ]),
 'blk-00001': h_block(b['blk-00001'], '链型植物'),
 'fs-idp24666176': full_replace(b['fs-idp24666176'], [
   ('Until recently, all photosynthetic eukaryotes were classified as members of the kingdom Plantae.', '直到最近，所有光合真核生物都被归入植物界。'),
   ('The brown and golden algae, however, are now reassigned to the protist supergroup Chromalveolata.', '然而，褐藻和金藻现被重新归入原生生物超类群染色界（Chromalveolata）。'),
   ('This is because apart from their ability to capture light energy and fix CO', '这是因为除了捕获光能和固定 CO'),
   ('CO<sub>2</sub>', 'CO<sub>2</sub>'),
   (', they lack many structural and biochemical traits that are characteristic of plants.', '之外，它们缺少许多植物特有的结构和生化性状。'),
   ('The plants are now classified, along with the red and green algae, in the protist supergroup Archaeplastida.', '现在植物与红藻、绿藻一同归入原生生物超类群原始质体生物（Archaeplastida）。'),
   ('Green algae contain the same carotenoids and chlorophyll a and b as land plants, whereas other algae have different accessory pigments and types of chlorophyll molecules in addition to chlorophyll a.', '绿藻含有与陆生植物相同的类胡萝卜素以及叶绿素 a 和 b，而其他藻类除叶绿素 a 外还具有不同的辅助色素和叶绿素分子类型。'),
   ('Both green algae and land plants also store carbohydrates as starch.', '绿藻和陆生植物都以淀粉形式贮存碳水化合物。'),
   ('Their cells contain chloroplasts that display a dizzying variety of shapes, and their cell walls contain cellulose, as do land plants.', '它们的细胞含有形态极其多样的叶绿体，细胞壁也和陆生植物一样含纤维素。'),
   ('Which of the green algae to include among the plants has not been phylogenetically resolved.', '绿藻中哪些应归入植物，在系统发育上尚无定论。'),
 ]),
 'fs-idp153029616': full_replace(b['fs-idp153029616'], [
   ('Green algae fall into two major groups, the chlorophytes and the charophytes.', '绿藻分为两大类：绿藻门（chlorophytes）与轮藻门（charophytes）。'),
   ('The chlorophytes include the genera ', '绿藻门包括'),
   ('>Chlorella<', '>小球藻属<'),
   ('>Chlamydomonas<', '>衣藻属<'),
   ('the “sea lettuce” ', '“海莴苣”'),
   ('>Ulva<', '>石蒚属<'),
   ('and the colonial alga ', '以及群体藻类'),
   ('>Volvox<', '>团藻属<'),
   ('The charophytes include desmids, as well as the genera ', '轮藻门包括鼓藻以及'),
   ('aria-label="View Figure 25.7"', 'aria-label="查看图 25.7"'),
   ('>Figure 25.7<', '>图 25.7<'),
   ('>Spirogyra<', '>水绵属<'),
   ('>Coleochaete<', '>鞘毛藻属<'),
   (', and ', '和'),
   ('>Chara<', '>轮藻属<'),
   ('There are familiar green algae in both groups.', '这两类中都有人们熟悉的绿藻。'),
   ('Some green algae are single cells, such as <em data-effect="italics">Chlamydomonas</em> and desmids, which adds to the ambiguity of green algae classification, because plants are multicellular.', '有些绿藻是单细胞的，如衣藻和鼓藻，这增加了绿藻分类的模糊性，因为植物是多细胞的。'),
   ('Other green algae, like <em data-effect="italics">Volvox</em>, form colonies, and some, like <em data-effect="italics">Ulva</em> are multicellular', '另一些绿藻如团藻形成群体，还有一些如石蒚是多细胞的'),
   ('<em data-effect="italics">Spirogyra</em> is a long filament of colonial cells.', '水绵是由群体细胞组成的长丝状体。'),
   ('Most members of this genus live in fresh water, brackish water, seawater, or even in snow patches.', '该属大多数成员生活于淡水、半咸水、海水，甚至雪斑中。'),
   ('A few green algae can survive on soil, provided it is covered by a thin film of moisture within which they can live.', '少数绿藻能在土壤上存活，前提是土壤覆有一薄层水膜供其生活。'),
   ('Periodic dry spells provide a selective advantage to algae that can survive water stress.', '周期性干旱为能耐受水分胁迫的藻类提供了选择优势。'),
 ]),
 'blk-00003': h_block(b['blk-00003'], '绿藻的生殖'),
 'blk-00005': h_block(b['blk-00005'], '轮藻类'),
 'fs-idp23539872': full_replace(b['fs-idp23539872'], [
   ('The charophytes include several different algal orders that have each been suggested to be the closest relatives of the land plants: the Charales, the Zygnematales, and the Coleochaetales.', '轮藻门包括数个不同的藻目，各自都曾被提议为陆生植物最近的亲缘类群：轮藻目、双星藻目和鞘毛藻目。'),
   ('The Charales can be traced back 420 million years.', '轮藻目可追溯至 4.2 亿年前。'),
   ('They live in a range of freshwater habitats and vary in size from a few millimeters to a meter in length.', '它们生活于多种淡水生境，体长从几毫米到一米不等。'),
   ('The representative genus is <em data-effect="italics">Chara</em>', '代表属为轮藻属'),
   ('aria-label="View Figure 25.8"', 'aria-label="查看图 25.8"'),
   ('>Figure 25.8<', '>图 25.8<'),
   ('often called muskgrass or skunkweed because of its unpleasant smell.', '常被称为麝香草或臭草，因其气味难闻。'),
   ('Large cells form the <em data-effect="italics">thallus</em>: the main stem of the alga.', '大型细胞构成藻体（thallus）：即藻的主茎。'),
   ('Branches arising from the nodes are made of smaller cells.', '自节上长出的分枝由较小细胞构成。'),
   ('Male and female reproductive structures are found on the nodes, and the sperm have flagella.', '雌雄生殖结构位于节上，精子具鞭毛。'),
   ('Although <em data-effect="italics">Chara</em> looks superficially like some land plants, a major difference is that the stem has no supportive tissue.', '尽管轮藻外观上类似某些陆生植物，但一个重要区别在于其茎没有支持组织。'),
   ('However, the Charales exhibit a number of traits that are significant for adaptation to land life.', '然而，轮藻目展现出若干对适应陆地生活具有重要意义的性状。'),
   ('They produce the compounds <em data-effect="italics">lignin</em> and <em data-effect="italics">sporopollenin</em>, and form plasmodesmata that connect the cytoplasm of adjacent cells.', '它们产生木质素和孢粉素，并形成连接相邻细胞细胞质的胞间连丝。'),
   ('Although the life cycle of the Charales is haplontic (the main form is haploid, and diploid zygotes are formed but have a brief existence), the egg, and later, the zygote, form in a protected chamber on the haploid parent plant.', '尽管轮藻目的生活史为单倍体优势型（主体为单倍体，二倍体合子虽形成但存在时间短暂），卵以及随后的合子均在单倍体亲本植株上的受保护室内形成。'),
 ]),
 'fig-ch25_02_01': fig_tr(b['fig-ch25_02_01'], '绿藻。轮藻门包括（a）水绵和（b）鼓藻；绿藻门包括（c）衣藻和（d）石蒚。鼓藻和衣藻为单细胞生物，水绵形成细胞链，石蒚形成类似叶的多细胞结构，但其细胞并未像高等植物那样分化（图片来源 b：Derek Keats 修改；c：达特茅斯学院电子显微镜中心；d：Holger Krisp；比例尺数据来自 Matt Russell）'),
 'fig-ch25_02_02': fig_tr(b['fig-ch25_02_02'], '轮藻。代表性藻类轮藻（<em data-effect="italics">Chara</em>）在佛罗里达州是一种堵塞水道的有害杂草。（图片来源：南佛罗里达信息获取系统，美国地质调查局）'),
}
save(slug, '25.2 绿藻：陆生植物的先驱', z)
