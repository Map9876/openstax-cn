# -*- coding: utf-8 -*-
"""D36-118 AP® 标准对照表逐格人工精译。"""
from d36_117_tables import CELLS as BASE_CELLS

LABELS = {
 'Big Idea': '大观念', 'Topic': '主题', 'Learning Objective': '学习目标',
 'Essential Knowledge': '必备知识', 'Science Practice': '科学实践',
}

CELLS = {
 'Big Idea 3': '大观念 3',
 'Big Idea 4': '大观念 4',
 '3. Information Storage and Transmission: Living systems store, retrieve, transmit, and respond to information essential to life processes.':
  '3. 信息储存与传递：生命系统储存、提取、传递并响应对生命过程至关重要的信息。',
 '5.1 Meiosis': '5.1 减数分裂',
 '5.1.A Explain how meiosis results in the transmission of chromosomes from one generation to the next.':
  '5.1.A 解释减数分裂如何使染色体从一代细胞传递至下一代。',
 '5.1.A.1 Meiosis is a process that ensures the formation of haploid gamete cells, sometimes referred to as daughter cells, in sexually reproducing diploid organisms.':
  '5.1.A.1 减数分裂是在有性生殖的二倍体生物中确保形成单倍体配子细胞（有时称为子代细胞）的过程。',
 '5.1.A.2 Meiosis I involves the following steps:<span data-type="newline"><br></span>\ni. Prophase I: Homologous chromosomes pair up and condense, synapsis occurs and then chiasmata may form, meiotic spindle begins to form, centrosomes move to the opposite poles of the cell, and the nuclear envelope  breaks down.<span data-type="newline"><br></span>\nii.  Metaphase I: Meiotic spindle fibers align homologous pairs of chromosomes along the equator of the cell at the metaphase plate.<span data-type="newline"><br></span>\niii. Anaphase I: Homologous chromosomes separate, while sister chromatids remain attached, as meiotic spindle fibers pull chromosomes toward poles.<span data-type="newline"><br></span>\niv. Telophase I: Meiotic spindle breaks down, a new nuclear envelope develops, a cleavage furrow (animal cell) or cell plate (plant cell) forms, and cytokinesis occurs. Two haploid daughter cells are formed (at the end of meiosis I).':
  '5.1.A.2 减数分裂 I 包括以下步骤：<span data-type="newline"><br></span>\ni. 前期 I：同源染色体配对并凝缩，发生联会，随后可能形成交叉；减数分裂纺锤体开始形成，中心体移向细胞两极，核膜解体。<span data-type="newline"><br></span>\nii. 中期 I：减数分裂纺锤丝将同源染色体对排列在细胞赤道的中期板上。<span data-type="newline"><br></span>\niii. 后期 I：减数分裂纺锤丝将染色体拉向两极时，同源染色体分离，而姐妹染色单体仍保持相连。<span data-type="newline"><br></span>\niv. 末期 I：减数分裂纺锤体解体，新的核膜形成，出现分裂沟（动物细胞）或细胞板（植物细胞），并发生胞质分裂，形成两个单倍体子代细胞（减数分裂 I 结束时）。',
 '5.1.A.3 Meiosis II involves the following steps:<span data-type="newline"><br></span>\ni. Prophase II: Meiotic spindle forms; sister chromatids connected at the centromere attach to meiotic spindle.<span data-type="newline"><br></span>\nii. Metaphase II: Chromosomes align along the metaphase plate; the kinetochore of each chromatid is attached to a microtubule extending from the poles.<span data-type="newline"><br></span>\niii. Anaphase II: Proteins at the centromeres break down, and sister chromatids are pulled apart and toward opposite poles in the cell.<span data-type="newline"><br></span>\niv.  Telophase II: Meiotic spindle breaks down, a new nuclear envelope develops, a cleavage furrow (animal cell) or a cell plate (plant cell) forms, chromatids begin to decondense, and cytokinesis occurs. Four haploid daughter cells are formed, each with an unduplicated chromatid.':
  '5.1.A.3 减数分裂 II 包括以下步骤：<span data-type="newline"><br></span>\ni. 前期 II：减数分裂纺锤体形成；在着丝粒处相连的姐妹染色单体附着于减数分裂纺锤体。<span data-type="newline"><br></span>\nii. 中期 II：染色体排列在中期板上；每条染色单体的动粒与来自两极的微管相连。<span data-type="newline"><br></span>\niii. 后期 II：着丝粒处的蛋白质降解，姐妹染色单体被拉开并移向细胞相反两极。<span data-type="newline"><br></span>\niv. 末期 II：减数分裂纺锤体解体，新的核膜形成，出现分裂沟（动物细胞）或细胞板（植物细胞），染色单体开始解凝缩，并发生胞质分裂，形成四个单倍体子代细胞，每个细胞含未复制的染色单体。',
 '5.1.B Describe similarities and differences between the phases and outcomes of mitosis and meiosis.':
  '5.1.B 描述有丝分裂与减数分裂各阶段及结果的异同。',
 '5.1.B.1 Mitosis and meiosis are similar in the use of a spindle apparatus to move chromosomes but differ in the number of cells produced and the genetic content of the daughter cells.':
  '5.1.B.1 有丝分裂与减数分裂都利用纺锤体装置移动染色体，但二者产生的细胞数目与子代细胞的遗传组成不同。',
 '1.B Concept Explanation- Explain biological concepts and processes.':
  '1.B 概念解释——解释生物学概念与过程。',
 '5.2 Meiosis and Genetic Diversity': '5.2 减数分裂与遗传多样性',
 '5.2.A Explain how the process of meiosis generates genetic diversity.':
  '5.2.A 解释减数分裂过程如何产生遗传多样性。',
 '5.2.A.1 Correct separation of the homologous chromosomes in meiosis I and sister chromatids in meiosis II ensures that each gamete receives a haploid (1n) set of chromosomes that comprises an assortment of both maternal and paternal chromosomes. When incorrect separation occurs (nondisjunction), gametes are no longer haploid.':
  '5.2.A.1 减数分裂 I 中同源染色体与减数分裂 II 中姐妹染色单体的正确分离，确保每个配子获得一套单倍体（1n）染色体，其中包含母本与父本染色体的组合。若发生错误分离（不分离），配子便不再是单倍体。',
 '5.2.A.2 During prophase I of meiosis, non-sister chromatids exchange genetic material via a process called crossing over (recombination), which increases genetic diversity among the resultant gametes.':
  '5.2.A.2 在减数分裂前期 I 中，非姐妹染色单体通过称为互换（重组）的过程交换遗传物质，从而增加所得配子的遗传多样性。',
 '5.2.A.3 Sexual reproduction in eukaryotes increases genetic variation, including crossing over, random assortment of chromosomes during meiosis, and subsequent fertilization of gametes.<span data-type="newline"><br></span>\n\nExclusion statement-  Knowledge of the details of  sexual reproduction cycles in various plants and animals is beyond the scope of the AP<sup>®</sup> Exam. ':
  '5.2.A.3 真核生物的有性生殖增加遗传变异，包括互换、减数分裂中染色体的随机组合以及随后的配子受精。<span data-type="newline"><br></span>\n\n排除说明——掌握各种植物与动物有性生殖周期的细节超出 AP<sup>®</sup> 考试范围。',
 '5.2.A.3 Sexual reproduction in eukaryotes increases genetic variation, including crossing over, random assortment of chromosomes during meiosis, and subsequent fertilization of gametes.':
  '5.2.A.3 真核生物的有性生殖增加遗传变异，包括互换、减数分裂中染色体的随机组合以及随后的配子受精。',
 '3.A Questions and Methods- Identify or pose a testable question based on an observation, data, or a model.':
  '3.A 提问与方法——依据观察、数据或模型提出可检验的问题。',
 '5.3 A.1 Mendel’s laws of segregation and independent assortment can be applied to genes that are on different chromosomes.':
  '5.3 A.1 孟德尔的分离定律与自由组合定律可适用于位于不同染色体上的基因。',
 '5.3 Mendelian Genetics': '5.3 孟德尔遗传学',
 '5.3.A Explain the inheritance of genes and traits as described by Mendel’s laws.':
  '5.3.A 解释孟德尔定律所描述的基因与性状的遗传。',
 '5.3.A.2 In most cases, fertilization involves the fusion of two haploid gametes, restoring the diploid number of chromosomes and increasing genetic variation in populations by creating new combinations of alleles in the zygote.':
  '5.3.A.2 多数情况下，受精涉及两个单倍体配子的融合，恢复二倍体染色体数目，并通过在合子中产生新的等位基因组合增加种群的遗传变异。',
 '5.3.A.2 In most cases, fertilization involves the fusion of two haploid gametes, restoring the diploid number of chromosomes and increasing genetic variation in populations by creating new combinations of alleles in the zygote. i. Rules of probability can be applied to analyze the passing of single-gene traits from parent to offspring. ii. Monohybrid, dihybrid, and test crosses can be used to determine whether alleles are dominant or recessive.':
  '5.3.A.2 多数情况下，受精涉及两个单倍体配子的融合，恢复二倍体染色体数目，并通过在合子中产生新的等位基因组合增加种群的遗传变异。i. 概率规则可用于分析单基因性状由亲本向后代的传递。ii. 单因子杂交、双因子杂交与测交可用于判定等位基因是显性还是隐性。',
 '5.3.A.2 In most cases, fertilization involves the fusion of two haploid gametes, restoring the diploid number of chromosomes and increasing genetic variation in populations by creating new combinations of alleles in the zygote. i. Rules of probability can be applied to analyze the passing of single-gene traits from parent to offspring. ii. Monohybrid, dihybrid, and test crosses can be used to determine whether alleles are dominant or recessive. iii. An organism’s genotype is the set of alleles inherited for one or more genes by an individual organism. An organism’s genotype can be homozygous or heterozygous for each gene. iv. An organism’s phenotype is the observable expression of the inherited traits. v. Patterns of inheritance (autosomal, genetically linked, sex-linked) and whether an allele is dominant or recessive can often be predicted from data, including pedigrees. Punnett squares can be used to predict the genotypes and phenotypes of parents and offspring. Relevant Equations Laws of Probability: If A and B are mutually exclusive, then: P(A or B) = P(A) + P(B) If A and B are independent, then: P(A and B)= P(A) x P(B)':
  '5.3.A.2 多数情况下，受精涉及两个单倍体配子的融合，恢复二倍体染色体数目，并通过在合子中产生新的等位基因组合增加种群的遗传变异。i. 概率规则可用于分析单基因性状由亲本向后代的传递。ii. 单因子杂交、双因子杂交与测交可用于判定等位基因是显性还是隐性。iii. 生物体的基因型是个体为一个或多个基因所继承的等位基因集合；对每个基因而言，基因型可以是纯合的或杂合的。iv. 生物体的表型是所遗传性状可观察到的表现。v. 遗传模式（常染色体遗传、遗传连锁、伴性遗传）以及等位基因的显隐性，通常可由包括系谱图在内的数据加以预测。庞氏方格可用于预测亲本与后代的基因型和表型。相关公式 概率定律：若 A 与 B 互斥，则 P(A 或 B) = P(A) + P(B)；若 A 与 B 相互独立，则 P(A 且 B) = P(A) × P(B)',
 '5.4 A Explain deviations from Mendel’s model of the inheritance of traits.':
  '5.4 A 解释偏离孟德尔性状遗传模型的现象。',
 '5.4 Non-Mendelian Genetics': '5.4 非孟德尔遗传学',
 '5.4.A.1 Patterns of inheritance of many traits do not follow the ratios predicted by Mendel’s laws and can be identified by quantitative analysis, when the observed phenotypic ratios statistically differ from the predicted ratios.':
  '5.4.A.1 许多性状的遗传方式不遵循孟德尔定律所预测的比例；当观察到的表型比例与预测比例存在统计学差异时，可通过定量分析加以识别。',
 '5.4.A.1 Patterns of inheritance of many traits do not follow the ratios predicted by Mendel’s laws and can be identified by quantitative analysis, when the observed phenotypic ratios statistically differ from the predicted ratios. i. Genes located on the same chromosome are referred to as being genetically linked. The probability that these linked genes segregate together during meiosis can be used to calculate the map distance (or map units) between them on a chromosome. This calculation is called gene or genetic mapping.':
  '5.4.A.1 许多性状的遗传方式不遵循孟德尔定律所预测的比例；当观察到的表型比例与预测比例存在统计学差异时，可通过定量分析加以识别。i. 位于同一染色体上的基因称为遗传连锁基因。这些连锁基因在减数分裂中共同分离的概率可用于计算它们在染色体上的图距（或图距单位），该计算称为基因作图或遗传作图。',
 '5.4.A.1 Patterns of inheritance of many traits do not follow the ratios predicted by Mendel’s laws and can be identified by quantitative analysis, when the observed phenotypic ratios statistically differ from the predicted ratios. ii. Codominance occurs when the phenotype from both alleles is expressed such that the heterozygote would have a different phenotype than either homozygote. iii. Incomplete dominance occurs when neither allele of a gene can mask the other, so the phenotype of the heterozygote is a blended version of the dominant and recessive phenotypes.':
  '5.4.A.1 许多性状的遗传方式不遵循孟德尔定律所预测的比例；当观察到的表型比例与预测比例存在统计学差异时，可通过定量分析加以识别。ii. 共显性是指两个等位基因的表型均得到表达，使杂合子的表型不同于任一纯合子。iii. 不完全显性是指一个基因的两个等位基因都不能掩盖另一个，因而杂合子的表型是显性与隐性表型的融合形式。',
 '5.4.A.2 Some traits, known as sex-linked traits (X- or Y-linked), are determined by genes on sex chromosomes. The pattern of inheritance of sex-linked traits can often be predicted from data, including pedigrees, indicating the genotypes and phenotypes of both parents and offspring.':
  '5.4.A.2 某些性状（称为伴性性状，即 X 连锁或 Y 连锁）由性染色体上的基因决定。伴性性状的遗传模式通常可由包括系谱图在内的数据预测，从而确定亲本与后代的基因型和表型。',
 '5.4.A.3 Pleiotrophy is a phenomenon in which the expression of a single gene results in multiple traits or effects; these traits therefore do not segregate independently.':
  '5.4.A.3 多效性是指单个基因的表达产生多种性状或效应，因而这些性状不会独立分离。',
 '5.4.A.4 Some traits result from non-nuclear inheritance. i. Chloroplast and mitochondria are randomly assorted to gametes and daughter cells; thus, traits determined by chloroplast and mitochondrial DNA do not follow simple Mendelian rules. ii. In animals, mitochondria are usually transmitted by the egg and not by the sperm; thus, traits determined by the mitochondrial DNA are typically maternally inherited. iii. In plants, mitochondria and chloroplasts are transmitted in the ovule and not pollen; as such, mitochondrial-determined and chloroplast-determined traits are typically maternally inherited.':
  '5.4.A.4 某些性状源于非核遗传。i. 叶绿体与线粒体随机分配至配子与子细胞，因此由叶绿体 DNA 与线粒体 DNA 决定的性状不遵循简单的孟德尔规律。ii. 在动物中，线粒体通常由卵细胞而非精子传递，故由线粒体 DNA 决定的性状通常呈母系遗传。iii. 在植物中，线粒体与叶绿体通过胚珠而非花粉传递，故由线粒体与叶绿体决定的性状通常呈母系遗传。',
 '5.5 Environmental Effects on Phenotype': '5.5 环境对表型的影响',
 '5.5.A Explain how the same genotype can result in multiple phenotypes under different environmental conditions.':
  '5.5.A 解释同一基因型在不同环境条件下如何产生多种表型。',
 '5.5.A.1 Environmental conditions influence gene expression and can lead to phenotypic plasticity (e.g., the ability of individual genotypes to produce different phenotypes.':
  '5.5.A.1 环境条件影响基因表达，并可导致表型可塑性（即单个基因型产生不同表型的能力）。',
 '5.C Statistical Tests and Data Analysis- Perform chi-square hypothesis testing':
  '5.C 统计检验与数据分析——进行卡方假设检验',
 '5.C Statistical Tests and Data Analysis- Perform chi-square hypothesis testing.':
  '5.C 统计检验与数据分析——进行卡方假设检验。',
 '6.1 DNA and RNA Structure': '6.1 DNA 与 RNA 的结构',
 '6.1.A Describe the structures involved in passing hereditary information from one generation to the next.':
  '6.1.A 描述参与将遗传信息由一代传递至下一代的结构。',
 '6.1.B Describe the characteristics of DNA that allow it to be used as hereditary material.':
  '6.1.B 描述使 DNA 能够充当遗传物质的特性。',
 '6.7 Mutations': '6.7 突变',
 '6.7.B Explain how changes in genotype may result in changes in phenotype.':
  '6.7.B 解释基因型的变化如何导致表型的变化。',
 '6.7.B.2 Errors in mitosis or meiosis can result in changes in phenotype. i. Changes in chromosome number resulting from nondisjunction often result in new phenotypes caused by triploidy (aneuploidy). ii. Changes in chromosome number often results in disorders with developmental limitations. iii. Alterations in chromosome structure lead to genetic disorders. Exclusion statement- Knowledge of specific disorders related to changes in chromosome number is beyond the scope of the AP ® Exam.':
  '6.7.B.2 有丝分裂或减数分裂中的错误可导致表型变化。i. 不分离引起的染色体数目变化常因三倍性（非整倍性）产生新的表型。ii. 染色体数目变化常导致伴有发育受限的疾病。iii. 染色体结构改变会导致遗传病。排除说明——掌握与染色体数目变化相关的具体疾病超出 AP<sup>®</sup> 考试范围。',
 '6.D Argumentation- Explain the relationship between experimental results and larger biological concepts, processes, or theories.':
  '6.D 论证——解释实验结果与更宏观的生物学概念、过程或理论之间的关系。',
 '6.E Predict the causes of a change in, or disruption to, one or more components in a biological system.':
  '6.E 预测生物系统中一个或多个组分发生变化或受到破坏的原因。',
 '5.5.A.1 Environmental conditions influence gene expression and can lead to phenotypic plasticity (e.g., the ability of individual genotypes to produce different phenotypes.':
  '5.5.A.1 环境条件影响基因表达，并可导致表型可塑性（即单个基因型产生不同表型的能力）。',
}

ALL_CELLS = {'Topic': '主题',}
ALL_CELLS.update(BASE_CELLS)
ALL_CELLS.update(CELLS)

def translate_table(en):
    """逐格翻译 AP® 标准对照表，保留全部 HTML 结构；未收录单元格回退通用引擎。"""
    import re, html as H
    from d36_114_core import E
    def cell(m):
        inner = m.group(1)
        plain = re.sub(r'\s+', ' ', re.sub('<[^>]+>', ' ', inner).replace('\xa0', ' ')).strip()
        zh = ALL_CELLS.get(inner.strip()) or ALL_CELLS.get(plain)
        if zh is None and inner.strip() in LABELS:
            zh = LABELS[inner.strip()]
        if zh is None:
            zh = E.translate_block({'id': 'cell', 'tag': 'p', 'en': '<p>' + inner + '</p>'}, '')
            zh = re.sub(r'^<p[^>]*>', '', zh)
            zh = re.sub(r'</p>$', '', zh)
        return m.group(0).replace(inner, zh, 1)
    return re.sub(r'<t[dh][^>]*>([\s\S]*?)</t[dh]>', cell, en)
