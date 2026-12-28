# -*- coding: utf-8 -*-
"""D36-118 人工精译：Biology for AP® Courses 2e 第 10–14 章新增/修订块。"""
import html as H
from d36_115_manual import STANDARDS_LABELS

TITLES = {
 '10-key-terms': '关键术语',
 '10-chapter-summary': '本章小结',
 '10-review-questions': '复习题',
 '10-critical-thinking-questions': '批判性思考题',
 '10-test-prep-for-ap-r-courses': 'AP® 课程备考',
 '10-science-practice-challenge-questions': '科学实践挑战题',
 '11-introduction': '引言',
 '11-1-the-process-of-meiosis': '11.1 减数分裂的过程',
 '11-2-sexual-reproduction': '11.2 有性生殖',
 '11-key-terms': '关键术语',
 '11-chapter-summary': '本章小结',
 '11-review-questions': '复习题',
 '11-critical-thinking-questions': '批判性思考题',
 '11-test-prep-for-ap-r-courses': 'AP® 课程备考',
 '11-science-practice-challenge-questions': '科学实践挑战题',
 '12-introduction': '引言',
 '12-1-mendels-experiments-and-the-laws-of-probability': '12.1 孟德尔的实验与概率定律',
 '12-2-characteristics-and-traits': '12.2 特征与性状',
 '12-3-laws-of-inheritance': '12.3 遗传定律',
 '12-key-terms': '关键术语',
 '12-chapter-summary': '本章小结',
 '12-review-questions': '复习题',
 '12-critical-thinking-questions': '批判性思考题',
 '12-test-prep-for-ap-r-courses': 'AP® 课程备考',
 '12-science-practice-challenge-questions': '科学实践挑战题',
 '13-introduction': '引言',
 '13-1-chromosomal-theory-and-genetic-linkages': '13.1 染色体理论与遗传连锁',
 '13-2-chromosomal-basis-of-inherited-disorders': '13.2 遗传病的染色体基础',
 '13-key-terms': '关键术语',
 '13-chapter-summary': '本章小结',
 '13-review-questions': '复习题',
 '13-critical-thinking-questions': '批判性思考题',
 '13-test-prep-for-ap-r-courses': 'AP® 课程备考',
 '13-science-practice-challenge-questions': '科学实践挑战题',
 '14-introduction': '引言',
 '14-1-historical-basis-of-modern-understanding': '14.1 现代认识的历史基础',
}

FIG_NUMS = {
 ('10-science-practice-challenge-questions', 'fs-id1164968943999'): {'10.7': '10.8'},
 ('11-science-practice-challenge-questions', 'fs-id1164968501175'): {'11.11': '11.12'},
}

SECTION_ZH = {}
CH_CHANGES = {}
BLOCKS = {}

STANDARDS_INTRO = (
 '本节呈现的信息与突出实例支持《AP® 生物学课程框架》中{topics}所概述的概念与学习目标。'
 '《课程框架》® 中列出的学习目标与必备知识陈述为 AP® 生物学课程、探究式实验、'
 '教学活动以及 AP® 考试题目提供了透明的基础。每个主题均包含一项或多项建议的科学实践。'
)

SP_CHALLENGE = '「科学实践挑战题」包含本节的补充试题，帮助你备考 AP® 考试。'

# (slug, block id) -> 中文 HTML（人工精译）
BLOCKS.update({
 ('11-1-the-process-of-meiosis', 'fs-id1167067040844'):
  '<p id="fs-id1167067040844" class="ost-reading-discard">' + STANDARDS_INTRO.format(topics='主题 5.1 与 5.2') + '</p>',
 ('11-1-the-process-of-meiosis', 'fs-id1166849868652'):
  '<p id="fs-id1166849868652">' + SP_CHALLENGE + '</p>',
 ('11-2-sexual-reproduction', 'fs-id1167067011030'):
  '<p id="fs-id1167067011030" class="ost-reading-discard">' + STANDARDS_INTRO.format(topics='主题 5.2 与 8.2') + '</p>',
 ('11-2-sexual-reproduction', 'fs-id1166848695204'):
  '<p id="fs-id1166848695204">' + SP_CHALLENGE + '</p>',
 ('12-1-mendels-experiments-and-the-laws-of-probability', 'fs-id1167066862661'):
  '<p id="fs-id1167066862661" class="ost-reading-discard">' + STANDARDS_INTRO.format(topics='主题 5.3 与 5.5') + '</p>',
 ('12-2-characteristics-and-traits', 'fs-id1167066033269'):
  '<p id="fs-id1167066033269" class="ost-reading-discard">' + STANDARDS_INTRO.format(topics='主题 5.3 与 5.4') + '</p>',
 ('12-2-characteristics-and-traits', 'fs-id1166850064945'):
  '<p id="fs-id1166850064945">' + SP_CHALLENGE + '</p>',
 ('12-3-laws-of-inheritance', 'fs-id1167066123333'):
  '<p id="fs-id1167066123333" class="ost-reading-discard">' + STANDARDS_INTRO.format(topics='主题 5.3 与 5.4') + '</p>',
 ('12-3-laws-of-inheritance', 'fs-id1166848813346'):
  '<p id="fs-id1166848813346">' + SP_CHALLENGE + '</p>',
 ('13-1-chromosomal-theory-and-genetic-linkages', 'fs-id1167067232323'):
  '<p id="fs-id1167067232323" class="ost-reading-discard">' + STANDARDS_INTRO.format(topics='主题 5.4') + '</p>',
 ('13-1-chromosomal-theory-and-genetic-linkages', 'fs-id1166848773369'):
  '<p id="fs-id1166848773369">' + SP_CHALLENGE + '</p>',
 ('13-2-chromosomal-basis-of-inherited-disorders', 'fs-id1167066091891'):
  '<p id="fs-id1167066091891" class="ost-reading-discard">' + STANDARDS_INTRO.format(topics='主题 5.2 与 6.7') + '</p>',
 ('13-2-chromosomal-basis-of-inherited-disorders', 'fs-id1166851229765'):
  '<p id="fs-id1166851229765">' + SP_CHALLENGE + '</p>',
 ('14-1-historical-basis-of-modern-understanding', 'fs-id1167066832902'):
  '<p id="fs-id1167066832902" class="ost-reading-discard">' + STANDARDS_INTRO.format(topics='主题 6.1') + '</p>',
 ('14-1-historical-basis-of-modern-understanding', 'fs-id1166851229765'):
  '<p id="fs-id1166851229765">' + SP_CHALLENGE + '</p>',
 ('12-3-laws-of-inheritance', 'para-00001'):
  '<p id="para-00001">核外 DNA 是另一类不遵循孟德尔遗传规律的遗传实例。线粒体与叶绿体随机分配至子细胞。在植物与动物中，雌性生殖细胞（胚珠或卵细胞）通常会传递这些含 DNA 的细胞器（动物为线粒体，植物为线粒体与叶绿体）。这种母系遗传的例子导致了非核遗传。</p>',
 # 仅图号变化的科学实践挑战题：沿用 1e 已审校译文并修正图号
 ('10-science-practice-challenge-questions', 'fs-id1164968943999'):
  __import__('json').load(open('data/translations/biology-ap-courses/10-science-practice-challenge-questions.json'))['blocks']['fs-id1164968943999']
   .replace('<span class="os-number">10.17</span>', '<span class="os-number">10.18</span>')
   .replace('图 10.17', '图 10.18'),
 ('11-science-practice-challenge-questions', 'fs-id1164968501175'):
  __import__('json').load(open('data/translations/biology-ap-courses/11-science-practice-challenge-questions.json'))['blocks']['fs-id1164968501175']
   .replace('<span class="os-number">11.11</span>', '<span class="os-number">11.12</span>')
   .replace('图 11.11', '图 11.12'),
 ('14-1-historical-basis-of-modern-understanding', 'fs-id1167065812368'):
  '<p id="fs-id1167065812368">关于 DNA 的扩展实验探究（涉及限制性内切酶分析）见美国大学理事会<sup>®</sup>《AP 生物学探究实验：基于探究的方法》中的<em data-effect="italics">实验 9</em>。</p>',
})

# 1e 直译质量不佳或较机械的段落精译
PARAS = {
 ' Johann Gregor Mendel (1822–1884) was a lifelong learner, teacher, scientist, and man of faith. As a young adult, he joined the Augustinian Abbey of St. Thomas in Brno in what is now the Czech Republic. Supported by the monastery, he taught physics, botany, and natural science at a secondary school and later lectured at the University of Brno.':
  '约翰·格雷戈尔·孟德尔（1822–1884）是终身学习者、教师、科学家，也是一位虔诚的信徒。青年时期，他加入位于布尔诺（今捷克共和国境内）的圣托马斯奥古斯丁修道院。在修道院的支持下，他先在中学讲授物理学、植物学与自然科学，后来又在布尔诺大学授课。',
 'Mendel’s work went virtually unnoticed by the scientific community, which believed, incorrectly, that the process of inheritance involved a blending of parental traits that produced an intermediate physical appearance in offspring; this hypothetical process appeared to be correct because of what we know now as continuous variation. Continuous variation results from the action of many genes to determine a characteristic like human height. Offspring appear to be a “blend” of their parents’ traits when we look at groups of individuals rather than individuals.':
  '孟德尔的工作几乎未引起科学界重视；当时科学界错误地认为，遗传过程是亲本性状的融合，会在后代中产生介于双亲之间的中间表型。这一假想过程看似正确，原因是我们现在所知的「连续变异」。连续变异由多个基因共同作用决定某一特征（如人类身高）而产生。当我们观察群体而非单个个体时，后代看起来就像是亲本性状的「融合」。',
 'Scientists have used genetic linkage to discover the location of many genes in the human genome that cause disease. They locate disease genes by tracking the inheritance of traits through families and creating linkage maps that measure recombination among groups of inherited “markers.” Two BRCA genes, mutations in which can cause breast and ovarian cancer, were among the first genes found by genetic mapping. Women who have family histories of breast and ovarian cancer and who have been screened for mutations in these genes often opt for preventive surgery—including the actress Angelina Jolie, who publicized her own BRCA mutation and subsequent preventive mastectomy.':
  '科学家利用遗传连锁定位了人类基因组中许多致病基因的位置。他们通过追踪性状在家系中的传递，并构建衡量各遗传「标记」群之间重组率的连锁图谱，来确定疾病基因的位置。两个 BRCA 基因（其突变可导致乳腺癌与卵巢癌）是最早通过遗传作图发现的基因之一。有乳腺癌与卵巢癌家族史并已接受这些基因突变筛查的女性，常选择预防性手术——演员安吉丽娜·朱莉便公开了自己携带 BRCA 突变并随后接受预防性乳房切除术的经历。',
 'Forensic scientists analyze many items, including documents, handwriting, firearms, and biological samples. They analyze the DNA content of hair, semen, saliva, and blood, and compare it with a database of DNA profiles of known criminals. Analysis includes DNA isolation, sequencing, and sequence analysis; most forensic DNA analysis involves polymerase chain reaction (PCR) amplification of short tandem repeat (STR) loci and electrophoresis to determine the length of the amplified fragment. Only a limited number of genes are needed to identify an individual, and researchers are working to develop a full genome sequencing method that will be sensitive enough that even a single cell of biological material is sufficient for a positive identification.':
  '法医科学家分析多种材料，包括文件、笔迹、枪支与生物样本。他们检测毛发、精液、唾液与血液中的 DNA 含量，并与已知罪犯的 DNA 图谱数据库比对。分析包括 DNA 分离、测序与序列分析；大多数法医 DNA 分析涉及聚合酶链反应（PCR）扩增短串联重复（STR）基因座，再通过电泳确定扩增片段的长度。鉴定一个个体只需有限数目的基因；研究人员正致力于开发灵敏度更高的全基因组测序方法，使哪怕单个细胞的生物材料也足以作出肯定的身份鉴定。',
}

# (slug, block id) -> 中文 os-caption / 图注内容（用于仅图号或来源变化的图）
CH_CHANGES.update({
 ('11-1-the-process-of-meiosis', 'fig-ch11-01-03'):
  '以一组含两条染色体（<em data-effect="italics">n</em> = 2）的细胞为例，可以说明中期 I 染色体的随机自由组合。中期 I 赤道板上有两种可能的同源染色体排列，随后在后期 I 彼此分离。可能产生的不同配子总数为 2<sup><em data-effect="italics">n</em></sup>，其中 <em data-effect="italics">n</em> 等于每组染色体的数目。本例中配子共有四种可能的遗传组合。人类细胞中 <em data-effect="italics">n</em> = 23，因此父本与母本染色体可形成超过八百万种组合。（来源：Rao, A.、Fletcher, S.，德州农工大学生物系）',
 ('13-2-chromosomal-basis-of-inherited-disorders', 'fig-ch13_02_02'):
  '不分离是指同源染色体或姐妹染色单体在减数分裂中未能分离，导致染色体数目异常。不分离可发生在减数分裂 I 或减数分裂 II。（来源：Rao, A. 与 Tag, A.，德州农工大学生物系）',
 ('14-1-historical-basis-of-modern-understanding', 'fig-ch14_01_02'):
  '格里菲思的转化实验使用了肺炎链球菌（<em data-effect="italics">S. pneumoniae</em>）的两个菌株。R 株无致病性，而 S 株有致病性并导致死亡。当格里菲思将热灭活的 S 株与活的 R 株一同注射入小鼠时，小鼠死亡，并从死鼠体内重新分离出 S 株。格里菲思由此得出结论：热灭活 S 株中有某种物质传递给了 R 株，在此过程中将 R 株转化为 S 株。（来源：Rao, A.、Ryan, K. 与 Tag, A.，德州农工大学生物系）',
})

# 图片 alt / aria-label 精译（按英文原文匹配）
FIGURE_ALTS = {
 'Overview of Meiosis. The production of gametes is a crucial process for sexually reproducing organisms. Meiosis is the mechanism used to reduce diploid cells to haploid gametes while introducing genetic diversity. Prior to meiosis, chromosomes are replicated in S-phase to ensure proper number of chromosomes in the resulting gametes. During meiosis, two successive rounds of division reduces the number of chromosomes (ploidy) of the cell by half. going from diploid cells to haploid gametes. Credit: Rao, A., Tag, A, Fletcher, S., and Ryan, K. Department of Biology, Texas A&amp;M University.':
  '减数分裂概述。配子的产生对有性生殖生物至关重要。减数分裂是将二倍体细胞减数为单倍体配子、同时引入遗传多样性的机制。减数分裂前，染色体在 S 期复制，以确保所得配子具有正确的染色体数目。减数分裂期间连续两轮分裂使细胞的染色体数目（倍性）减半，由二倍体细胞变为单倍体配子。（来源：Rao, A.、Tag, A.、Fletcher, S. 与 Ryan, K.，德州农工大学生物系）',
 'This illustration shows nondisjunction that occurs during meiosis I. Nondisjunction during meiosis I occurs when a homologous pair fails to separate, and results in two gametes with n + 1 chromosomes, and two gametes with n  minus 1 chromosomes. Nondisjunction during meiosis I I would occur when sister chromatids fail to separate, and results in one gamete with n + 1 chromosomes, one gamete with n minus 1 chromosomes, and two normal gametes.':
  '此插图显示减数分裂 I 中发生的不分离。减数分裂 I 不分离是指一对同源染色体未能分开，产生两个含 <em data-effect="italics">n</em> + 1 条染色体和两个含 <em data-effect="italics">n</em> − 1 条染色体的配子；减数分裂 II 不分离则是指姐妹染色单体未能分开，产生一个含 <em data-effect="italics">n</em> + 1 条染色体、一个含 <em data-effect="italics">n</em> − 1 条染色体以及两个正常配子。',
 'Three phases of meiosis are shown. In interphase, a pair of chromosomes replicate, resulting in a diploid cell with replicated chromosomes. In Meiosis 1, the chromosomes separate into haploid cells. In Meiosis 2, the sister chromosomes separate.':
  '图中显示减数分裂的三个阶段：间期一对染色体复制，形成含已复制染色体的二倍体细胞；减数分裂 I 中染色体分离进入单倍体细胞；减数分裂 II 中姐妹染色单体分离。',
}

TERM_ZH = {
 'meiosis': '减数分裂', 'meiosis i': '减数分裂 I', 'meiosis ii': '减数分裂 II',
 'crossing over': '互换', 'synapsis': '联会', 'synaptonemal complex': '联会复合体',
 'chiasma': '交叉', 'chiasmata': '交叉', 'homologous chromosomes': '同源染色体',
 'sister chromatids': '姐妹染色单体', 'gamete': '配子', 'gametes': '配子',
 'zygote': '合子', 'haploid': '单倍体', 'diploid': '二倍体',
 'allele': '等位基因', 'alleles': '等位基因', 'genotype': '基因型', 'phenotype': '表型',
 'homozygous': '纯合的', 'heterozygous': '杂合的', 'dominant': '显性的', 'recessive': '隐性的',
 'punnett square': '庞氏方格', 'test cross': '测交', 'monohybrid': '单因子杂交',
 'dihybrid': '双因子杂交', 'law of segregation': '分离定律',
 'law of independent assortment': '自由组合定律', 'linked genes': '连锁基因',
 'sex-linked': '伴性的', 'nondisjunction': '不分离', 'trisomy': '三体',
 'karyotype': '核型', 'polyploidy': '多倍性', 'translocation': '易位',
 'inversion': '倒位', 'deletion': '缺失', 'duplication': '重复',
 'helix': '螺旋', 'transformation': '转化', 'bacteriophage': '噬菌体',
}
