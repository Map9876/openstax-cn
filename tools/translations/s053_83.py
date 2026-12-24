# -*- coding: utf-8 -*-
import sys, re
sys.path.insert(0, 'tools/translations')
from s053_core import run2, figmap2, h3map, block_map

slug = '8-3-relational-database-management-systems'
H3 = {
 'Learning Objectives': '学习目标',
 'Relational Model': '关系模型',
 'Structured Query Language': '结构化查询语言',
 'Relational Algebra': '关系代数',
 'Tuple Relational Calculus and Domain Relational Calculus': '元组关系演算与域关系演算',
 'Query-by-Example (QBE) Language': '示例查询（QBE）语言',
 'Logical Design': '逻辑设计',
 
 'Relational Model Constraints': '关系模型约束',
 'Normalization': '规范化',
 'Relational Database Design': '关系数据库设计',
 'RDBMS and Banking': 'RDBMS 与银行业',
 'Mapping a Conceptual EER Model to a Relational Model': '将概念 EER 模型映射为关系模型',
 'Physical Design': '物理设计',
 'Disk Storage and Basic File Structures': '磁盘存储与基本文件结构',
 'Physical File Organization and Indexing': '物理文件组织与索引',
 'Physical Database Organization': '物理数据库组织',
 'Query Execution Concepts': '查询执行概念',
 'Physical Database Design and Tuning': '物理数据库设计与调优',
 'The Relational Model and Constructors': '关系模型与构造子',
 'RDBMS APIs and Programming Techniques': 'RDBMS API 与编程技术',
 'RDBMS Architectures': 'RDBMS 体系结构',
 'Database APIs': '数据库 API',
 'Object Persistence and Object-Relational Mappings (ORMs)': '对象持久化与对象关系映射（ORM）',
 'Sample RDBMS Applications': 'RDBMS 应用示例',
 'RDBMS Features': 'RDBMS 特性',
 'Transaction Management': '事务管理',
 'Concurrency Control': '并发控制',
 'Data Distribution': '数据分布',
 'Distributed Transaction Management': '分布式事务管理',
 'Parallel and Distributed Processing': '并行与分布式处理',
 'Recovery': '恢复',
 'Security': '安全',
}
Z = h3map(slug, H3)
Z['blk-00017'] = '<h4 data-type="title" class="os-subtitle">\n  <span class="os-subtitle-label">关系数据库管理系统</span></h4>'
Z['page_daaac4dc-e30b-4bc8-b251-82e84d1c3084_titlecreatedbycookbook'] = '<h2 data-type="document-title" id="page_daaac4dc-e30b-4bc8-b251-82e84d1c3084_titlecreatedbycookbook" data-rex-keep="true"><span class="os-number">8.3</span>\n<span class="os-divider"> </span>\n<span data-type="" itemprop="" class="os-text">关系数据库管理系统</span></h2>'
Z.update(figmap2(slug, {
 'fig-00001': '该存储层次结构包括主存储器和辅助存储器',
 'fig-00002': '这个堆文件组织示例展示了如何向内存中的数据块插入一条新记录（记录 4）',
 'fig-00003': '使用索引可以提升查询性能',
 'fig-00004': '两阶段提交协议展示了分布式事务所需的六个步骤',
 'fig-00005': '不同的分布式体系结构包括共享内存、共享磁盘和无共享体系结构',
 'fig-00006': 'SQL 注入使攻击者能够访问机密客户数据，例如教师数据',
}))

def para(bid, txt):
    Z[bid] = '<p id="%s">%s</p>' % (bid, txt)

para('para-00001', '学完本节后，你将能够：')
Z['list-00001'] = '<ul id="list-00001">' + ''.join('<li>%s</li>' % x for x in [
 '讨论关系模型',
 '描述结构化查询语言（SQL）的理论与实践方面',
 '解释如何创建逻辑关系数据库设计',
 '演示如何创建物理关系数据库设计',
 '讨论用于编写关系数据库应用的应用程序编程接口与技术',
 '识别关系数据库管理系统的各个组件',
]) + '</ul>'
para('para-00002', '关系数据库管理系统（RDBMS）是一种将相关数据元素存储在基于行的表结构中的 DBMS。RDBMS 事务是一个单一逻辑工作单元，通过读写操作访问并可能修改数据库内容。多条 SQL 命令可以作为单个 RDBMS 事务（即一个逻辑工作单元）的一部分执行。例如，学生可以通过大学选课系统注册多门课程。为在 RDBMS 中保持一致性，事务须满足称为原子性、一致性、隔离性和持久性（ACID）的性质。这些性质对于通过 RDBMS 执行事务时维护数据一致性、完整性和可靠性必不可少。原子性确保同一事务中的多条 SQL 命令以原子方式（即作为一个整体）执行。在上述示例中，一旦选课事务完成，该学生将成功注册全部三门课程；若因某门课程已满而无法完成，则整个事务不会成功完成。一致性确保只有有效数据被写入数据库。在学生选课示例中，这意味着数据库中存储的注册信息与已完成的注册事务保持一致。隔离性保证并发访问 RDBMS 的多个用户不会受到其他用户所执行事务的影响。在选课示例中，多名学生可以同时注册，且无人会察觉到并发访问带来的副作用。最后，持久性保证信息一旦存入数据库，就会永久保留。在选课示例中，如果一名学生注册成功，其注册信息不会改变，除非该生自行回退并执行退选/改选事务。尽管 ACID 事务性质确保所存数据可靠且准确，但它们也有代价。例如，在 RDBMS 中保证完全隔离需要显著的额外处理时间。')
para('para-00003', '由于使用数据库逻辑模式约束基于行的表结构，并要求每个字段遵守特定类型约束，RDBMS 不擅长存储非结构化或半结构化数据。严格的模式也使 RDBMS 的建立、维护和扩展成本更高。RDBMS 要求用户预先明确具体使用场景，对模式的任何更改通常既困难又耗时。此外，传统 RDBMS 设计用于运行在单个计算机节点上，这意味着处理大量数据时速度明显较慢。对 RDBMS 进行分片是一种将数据库拆分为更小组件的分区方法，可加快管理过程，但在使用分片的同时保持 ACID 合规性颇具挑战。')
para('para-00004', '数据的关系模型建立在关系概念之上。关系是基于集合思想的一个数学概念。该模型最早由 IBM 研究中心的埃德加·F·科德博士（Dr. Edgar F. Codd）于 1970 年提出。关系通常包含一组行。每行中的数据元素表示与现实世界实体或关系相对应的某些事实。在形式化模型中，行称为元组，每列都有一个列标题，用于指明该列中数据项的含义，列标题称为属性名或简称属性。可以选择多个属性构成超键，以唯一标识各个元组。最小超键称为候选键。候选键之所以被视为最小，是因为它们只包含唯一标识元组所需的最少属性。例如，汽车数据库可以使用车辆识别码（VIN）和汽车品牌属性作为候选键；另一个可能的候选键可由车牌号和车辆注册州组成。任选其中一个候选键作为主键，即可为表中每条记录提供唯一标识（表 8.2）。对主键的约束称为键约束，它提供唯一值，若未指定则为列赋予默认值，并在插入数据前检查预定义条件。')

# Table 8.2 (blk-00005)
tbl = block_map(slug)['blk-00005']['en']
parts = re.split(r'(<t[hd]\b[^>]*>|</t[hd]>)', tbl)
cells = [
 '<u data-effect="underline">车牌号</u>', '发动机序列号', '品牌', '型号', '年份',
 '得克萨斯 ABC-739', 'A69352', '福特', '野马', '02',
 '佛罗里达 TVP-347', 'B43696', '奥兹莫比尔', 'Cutlass', '05',
 '纽约 MPO-22', 'X83554', '奥兹莫比尔', 'Delta', '01',
 '加利福尼亚 432-TFY', 'C43742', '梅赛德斯', '190-D', '99',
 '加利福尼亚 RSK-629', 'Y82935', '丰田', '凯美瑞', '04',
 '得克萨斯 RPN-624', 'U028365', '捷豹', 'XJS', '04',
]
it = iter(cells); out = []; in_cell = False
for p in parts:
    if re.match(r'^<t[hd]\b', p): in_cell = True; out.append(p)
    elif p in ('</th>', '</td>'): in_cell = False; out.append(p)
    elif in_cell: out.append(next(it))
    else: out.append(p)
assert next(it, None) is None
Z['blk-00005'] = ''.join(out)

para('para-00005', '在 RDBMS 中用于管理和查询结构化数据的声明式语言称为结构化查询语言（SQL）。SQL 实现了前面提到的四种子语言：DDL、DML、DQL 和 DCL。SQL 基于关系代数并做了许多扩展。SQL 支持主键、外键、插入数据、删除数据、更新数据、索引、恢复、并发与安全。SQL 除了指定所需数据外，还注重效率。SQL 的主要命令是 <code data-type="code" class="sql inline-code" data-lang="sql"><span class="hljs-keyword">CREATE</span> <span class="hljs-keyword">TABLE</span></code>，用于在数据库中创建新表，例如：')
para('para-00006', '这将创建一个名为 Student 的表，包含三列：ID、LastName 和 ZipCode。<code data-type="code" class="sql inline-code" data-lang="sql"><span class="hljs-keyword">DROP</span> <span class="hljs-keyword">TABLE</span></code> 用于删除数据库中已有的表，<code data-type="code" class="sql inline-code" data-lang="sql"><span class="hljs-keyword">ALTER</span> <span class="hljs-keyword">TABLE</span></code> 用于在已有表中添加、删除或修改列。SQL 模式包含表（即关系），RDBMS 目录存储这些模式。SQL 约束用于为表中数据指定规则，以确保数据的准确性和可靠性。SQL 还有其他特性，如触发器、视图、嵌套/递归查询、权限和元数据。')
para('para-00007', '使用一元和二元运算符对关系进行操作以检索元组的关系数据库查询理论框架，称为关系代数。以下关系代数运算集合是完备集：选择、投影、并、重命名、差和笛卡尔积。之所以完备，是因为任何关系代数运算都可以表示为该集合中运算的序列。')
para('para-00008', '关系代数运算符包括集合运算符和关系运算符。集合运算符包括并、交、差和积，它们都是二元运算符，因为都以两个关系作为操作数并产生一个新关系作为结果。某些情况下，操作数关系需要并兼容，即它们具有相同数量的属性类型且定义在相同域上。下文将关系记为 R，其基数或元组数记为 |R|。')
para('para-00009', '并运算符作用于两个并兼容关系 P 和 Q，得到新关系 <math display="inline"><semantics><mrow><mrow><mi>R</mi><mo>=</mo><mi>P</mi><mo>∪</mo><mi>Q</mi></mrow></mrow><annotation-xml encoding="MathML-Content"><mrow><mi>R</mi><mo>=</mo><mi>P</mi><mo>∪</mo><mi>Q</mi></mrow></annotation-xml></semantics></math>，即：')
para('para-00010', '其中 <math display="inline"><semantics><mrow><mrow><mi>R</mi><mo>=</mo><mo>{</mo><mi>t</mi><mo>|</mo><mi>t</mi><mo>∈</mo><mi>P</mi><mo>&nbsp;</mo><mi>O</mi><mi>R</mi><mo>&nbsp;</mo><mi>t</mi><mo>∈</mo><mi>Q</mi><mo>}</mo></mrow></mrow><annotation-xml encoding="MathML-Content"><mrow><mi>R</mi><mo>=</mo><mo>{</mo><mi>t</mi><mo>|</mo><mi>t</mi><mo>∈</mo><mi>P</mi><mo>&nbsp;</mo><mi>O</mi><mi>R</mi><mo>&nbsp;</mo><mi>t</mi><mo>∈</mo><mi>Q</mi><mo>}</mo></mrow></annotation-xml></semantics></math>，满足 <math display="inline"><semantics><mrow><mrow><mi>max</mi><mfenced><mrow><mfenced close="|" open="|"><mi>P</mi></mfenced><mo>,</mo><mo>&nbsp;</mo><mfenced close="|" open="|"><mi>Q</mi></mfenced></mrow></mfenced><mo>≤</mo><mfenced close="|" open="|"><mi>R</mi></mfenced><mo>≤</mo><mfenced close="|" open="|"><mi>P</mi></mfenced><mo>+</mo><mfenced close="|" open="|"><mi>Q</mi></mfenced></mrow></mrow><annotation-xml encoding="MathML-Content"><mrow><mi>max</mi><mfenced><mrow><mfenced close="|" open="|"><mi>P</mi></mfenced><mo>,</mo><mo>&nbsp;</mo><mfenced close="|" open="|"><mi>Q</mi></mfenced></mrow></mfenced><mo>≤</mo><mfenced close="|" open="|"><mi>R</mi></mfenced><mo>≤</mo><mfenced close="|" open="|"><mi>P</mi></mfenced><mo>+</mo><mfenced close="|" open="|"><mi>Q</mi></mfenced></mrow></annotation-xml></semantics></math>。')
para('para-00012', '交运算符作用于两个并兼容关系 P 和 Q，得到新关系 <math display="inline"><semantics><mrow><mrow><mi>R</mi><mo>&nbsp;</mo><mo>=</mo><mo>&nbsp;</mo><mi>P</mi><mo>&nbsp;</mo><mi>∩</mi><mo>&nbsp;</mo><mi>Q</mi></mrow></mrow><annotation-xml encoding="MathML-Content"><mrow><mi>R</mi><mo>&nbsp;</mo><mo>=</mo><mo>&nbsp;</mo><mi>P</mi><mo>&nbsp;</mo><mi>∩</mi><mo>&nbsp;</mo><mi>Q</mi></mrow></annotation-xml></semantics></math>，使得：')
para('para-00013', '其中 <math display="inline"><semantics><mrow><mrow><mi>R</mi><mo>=</mo><mo>{</mo><mi>t</mi><mo>|</mi><mi>t</mi><mo>∈</mo><mi>P</mi><mo>&nbsp;</mo><mi>A</mi><mi>N</mi><mi>D</mi><mo>&nbsp;</mo><mi>t</mi><mo>∈</mo><mi>Q</mi><mo>}</mo></mrow></mrow><annotation-xml encoding="MathML-Content"><mrow><mi>R</mi><mo>=</mo><mo>{</mo><mi>t</mi><mo>|</mi><mi>t</mi><mo>∈</mo><mi>P</mi><mo>&nbsp;</mo><mi>A</mi><mi>N</mi><mi>D</mi><mo>&nbsp;</mo><mi>t</mi><mo>∈</mo><mi>Q</mi><mo>}</mo></mrow></annotation-xml></semantics></math>，满足 <math display="inline"><semantics><mrow><mrow><mn>0</mn><mo>≤</mo><mfenced close="|" open="|"><mi>R</mi></mfenced><mo>≤</mo><mtext>min</mtext><mfenced><mrow><mfenced close="|" open="|"><mi>P</mi></mfenced><mo>,</mo><mo>&nbsp;</mo><mfenced close="|" open="|"><mi>Q</mi></mfenced></mrow></mfenced></mrow></mrow><annotation-xml encoding="MathML-Content"><mrow><mn>0</mn><mo>≤</mo><mfenced close="|" open="|"><mi>R</mi></mfenced><mo>≤</mo><mtext>min</mtext><mfenced><mrow><mfenced close="|" open="|"><mi>P</mi></mfenced><mo>,</mo><mo>&nbsp;</mo><mfenced close="|" open="|"><mi>Q</mi></mfenced></mrow></mfenced></mrow></annotation-xml></semantics></math>。')
para('para-00015', '差运算符作用于两个并兼容关系 P 和 Q，得到新关系 <math display="inline"><semantics><mrow><mrow><mtext>R</mtext><mo>=</mo><mtext>P</mtext><mo>–</mo><mtext>Q</mtext></mrow></mrow><annotation-xml encoding="MathML-Content"><mrow><mtext>R</mtext><mo>=</mo><mtext>P</mtext><mo>–</mo><mtext>Q</mtext></mrow></annotation-xml></semantics></math>，使得：')
para('para-00016', '其中 <math display="inline"><semantics><mrow><mrow><mi>R</mi><mo>=</mo><mo>{</mo><mi>t</mi><mo>|</mi><mi>t</mi><mo>∈</mo><mi>P</mi><mo>&nbsp;</mo><mi>A</mi><mi>N</mi><mi>D</mi><mo>&nbsp;</mo><mi>t</mi><mo>∉</mo><mi>Q</mi><mo>}</mo></mrow></mrow><annotation-xml encoding="MathML-Content"><mrow><mi>R</mi><mo>=</mo><mo>{</mo><mi>t</mi><mo>|</mi><mi>t</mi><mo>∈</mo><mi>P</mi><mo>&nbsp;</mo><mi>A</mi><mi>N</mi><mi>D</mi><mo>&nbsp;</mo><mi>t</mi><mo>∉</mo><mi>Q</mi><mo>}</mo></mrow></annotation-xml></semantics></math>，满足 <math display="inline"><semantics><mrow> <mrow><mn>0</mn><mo>≤</mo><mfenced close="|" open="|"><mi>R</mi></mfenced><mo>≤</mo><mfenced close="|" open="|"><mi>P</mi></mfenced></mrow></mrow><annotation-xml encoding="MathML-Content"><mrow><mn>0</mn><mo>≤</mo><mfenced close="|" open="|"><mi>R</mi></mfenced><mo>≤</mo><mfenced close="|" open="|"><mi>P</mi></mfenced></mrow></annotation-xml></semantics></math>。')
para('para-00019', '其中 <math display="inline"><semantics><mrow><mrow><mi>R</mi><mo>=</mo><mo>{</mo><mi>r</mi><mo>=</mo><mi>p</mi><mi>q</mi><mo>|</mo><mi>p</mi><mo>∈</mo><mi>P</mi><mo>&nbsp;</mo><mi>A</mi><mi>N</mi><mi>D</mi><mo>&nbsp;</mo><mi>q</mi><mo>∈</mo><mi>Q</mi><mo>}</mo></mrow></mrow><annotation-xml encoding="MathML-Content"><mrow><mi>R</mi><mo>=</mo><mo>{</mo><mi>r</mi><mo>=</mo><mi>p</mi><mi>q</mi><mo>|</mo><mi>p</mi><mo>∈</mo><mi>P</mi><mo>&nbsp;</mo><mi>A</mi><mi>N</mi><mi>D</mi><mo>&nbsp;</mo><mi>q</mi><mo>∈</mo><mi>Q</mi><mo>}</mo></mrow></annotation-xml></semantics></math>，满足 <math display="inline"><semantics><mrow><mrow><mfenced close="|" open="|"><mi>R</mi></mfenced><mo>=</mo><mfenced close="|" open="|"><mi>P</mi></mfenced><mo>×</mo><mfenced close="|" open="|"><mi>Q</mi></mfenced></mrow></mrow><annotation-xml encoding="MathML-Content"><mrow><mfenced close="|" open="|"><mi>R</mi></mfenced><mo>=</mo><mfenced close="|" open="|"><mi>P</mi></mfenced><mo>×</mo><mfenced close="|" open="|"><mi>Q</mi></mfenced></mrow></annotation-xml></semantics></math>。')
para('para-00025', '其中 <math display="inline"><semantics><mrow><mrow><mtext>R</mtext><mo>=</mo><msub><mi>π</mi><mi>L</mi></msub><mfenced><mtext>P</mtext></mfenced></mrow></mrow><annotation-xml encoding="MathML-Content"><mrow><mtext>R</mtext><mo>=</mo><msub><mi>π</mi><mi>L</mi></msub><mfenced><mtext>P</mtext></mfenced></mrow></annotation-xml></semantics></math>，其中投影运算符为 <math display="inline"><semantics><mrow><mi>π</mi></mrow><annotation-xml encoding="MathML-Content"><mi>π</mi></annotation-xml></semantics></math>。')
para('para-00018', '积运算符（也称笛卡尔积、叉积或交叉连接运算符）返回两个关系的笛卡尔积。考虑以下两个关系：供应商关系 P 和产品关系 Q。二者的笛卡尔积由来自 P 和 Q 的元组的所有可能组合构成。结果关系 <math display="inline"><semantics><mrow><mrow><mtext>R</mtext><mo>=</mo><mtext>P</mtext><mo>×</mo><mtext>Q</mtext></mrow></mrow><annotation-xml encoding="MathML-Content"><mrow><mtext>R</mtext><mo>=</mo><mtext>P</mtext><mo>×</mo><mtext>Q</mtext></mrow></annotation-xml></semantics></math> 由一组元组 <math display="inline"><semantics><mrow><mrow><mtext>r</mtext><mo>=</mo><mtext>pq</mtext></mrow></mrow><annotation-xml encoding="MathML-Content"><mrow><mtext>r</mtext><mo>=</mo><mtext>pq</mtext></mrow></annotation-xml></semantics></math> 组成，满足：')
para('para-00021', '选择运算符用于根据选择条件返回关系中元组的一个子集。选择条件可由使用布尔运算符（and、or、not）组合的谓词构成。每个谓词由两个域兼容属性类型的值之间的比较，或某属性类型与该属性类型域中常量值之间的比较组成。')
para('para-00022', '对关系 P 施加选择条件 S 的选择运算符，其结果可表示为：')
para('para-00024', '投影运算符用于在属性类型列表上投影关系。对关系 P 施加属性列表 L 的投影运算符，其结果可表示为：')
para('para-00027', '重命名运算符用于重命名关系的某个属性类型（例如可能发生命名冲突时）。对关系 P 施加重命名运算符将属性类型 B 改名为 A，其结果可表示为：')
para('para-00029', '连接运算符允许根据特定条件（也称连接条件）组合两个关系的元组。连接结果是笛卡尔积（×）与选择的综合效果。对关系 P 和 Q 施加连接条件 j 的连接运算符，其结果可表示如下：')
para('para-00030', '其中 <math display="inline"><semantics><mrow><mrow><mi>R</mi><mo>=</mo><mo>&nbsp;</mo><mi>P</mi><mo>&nbsp;</mo><msub><mi>⋈&nbsp;</mi><mi>j</mi></msub><mi>Q</mi></mrow></mrow><annotation-xml encoding="MathML-Content"><mrow><mi>R</mi><mo>=</mo><mo>&nbsp;</mo><mi>P</mi><mo>&nbsp;</mo><msub><mi>⋈&nbsp;</mi><mi>j</mi></msub><mi>Q</mi></mrow></annotation-xml></semantics></math>，连接运算符为 ⋈，连接条件为 <em data-effect="italics">j</em>。')
para('para-00031', '结果关系 R 由一组 pq 元组组合构成，使得组合元组 r ∈ R 的特征为：')
para('para-00033', '除运算符是二元运算符，用关系 Q 除关系 P，其中 <math display="inline"><semantics><mrow><mrow><mtext>Q</mtext><mo>⊆</mo><mtext>P</mtext></mrow></mrow><annotation-xml encoding="MathML-Content"><mrow><mtext>Q</mtext><mo>⊆</mo><mtext>P</mtext></mrow></annotation-xml></semantics></math>。除运算符的结果可表示为：')
para('para-00034', '其中 <math display="inline"><semantics><mrow><mrow><mtext>R</mtext><mo>=</mo><mtext>P</mtext><mo>÷</mo><mtext>&nbsp;Q</mtext></mrow></mrow><annotation-xml encoding="MathML-Content"><mrow><mtext>R</mtext><mo>=</mo><mtext>P</mtext><mo>÷</mo><mtext>&nbsp;Q</mtext></mrow></annotation-xml></semantics></math>，除运算符为 ÷。')
para('para-00035', '结果关系 R 包含所有属于 P 的元组，并与 Q 中的每个元组组合。注意，除运算符未直接在 SQL 中实现。')
para('para-00036', '选择（σ）、投影（π）、差（–）、积（×）和并（∪）运算符通常称为五个基本运算符，因为所有其他关系代数运算符都可由它们推导得到（导出运算符）。')
para('para-00037', 'SQL 还允许聚合函数和分组操作。对于连接操作，有多种选项，如下所示：')
Z['list-00002'] = '<ul id="list-00002">' + ''.join('<li>%s</li>' % x for x in [
 '<span data-type="term" id="term-00016" group-by="t">θ 连接</span>允许基于 θ 条件合并两个表；theta（θ）指连接条件中的比较运算符。根据 θ 的不同，可分为大于连接、小于连接、大于等于连接、小于等于连接以及等值连接（当使用等号时）。<span data-type="term" id="term-00017" group-by="e">等值连接</span>根据指定列中的匹配值合并表；它等价于 θ 连接，其中 θ 为连接条件中的相等比较运算符。',
 '<span data-type="term" id="term-00018" group-by="n">自然连接</span>基于两个表中的公共列创建隐式连接；它是等值连接的一种变体，会从结果中去除其中一个共享的连接属性类型。',
 '<span data-type="term" id="term-00019" group-by="i">内连接</span>表示两个表的交集；迄今讨论的所有连接都是内连接，因为结果中不包含在对方缺少对应连接值的元组。',
 '<span data-type="term" id="term-00020" group-by="o">外连接</span>表示两个表的并集；外连接运算符也会在结果中包含缺少对应连接值的元组。',
]) + '</ul>'
para('para-00038', '外连接可分为左外连接、右外连接和全外连接。左外连接将左关系（P）的所有元组包含在结果中，要么根据连接条件与右关系（Q）中的对应元组匹配，要么在无法与 Q 中元组匹配时以空值补足。右外连接将右关系（Q）的所有元组包含在结果中，要么根据连接条件与左关系（P）中的对应元组匹配，要么在无法与 P 中元组匹配时以空值补足。全外连接将 P 和 Q 的所有元组包含在结果中，按连接条件匹配对应元组，或在找不到匹配时以空值补足。')
para('para-00040', '在关系数据库中，元组是一行，包含以逗号分隔并用括号括起来的一组值。Python 中元组的一个示例表示员工 Smith、他的电话号码、年龄和邮政编码。')
para('para-00041', '元组中的数据可以是任意类型，例如整数、字符串、浮点数或元组类型。')
para('para-00042', '元组关系演算以元组变量作为关键构件。元组变量指向对应关系（也称范围关系）中的一个元组。元组关系演算表达式为每个元组变量指定一个范围关系、用于选择（元组组合）的条件，以及要从中检索值的属性类型列表。因此，元组关系演算表达式如下所示：')
para('para-00043', '其中 t 表示元组变量，A<sub>i</sub> 表示需要检索其值的属性类型，Cond(t) 表示范围关系及用于选择相关元组的额外条件。考虑以下示例：')
para('para-00044', '条件使用合式公式（wff）指定，该公式可由各种谓词演算原子通过布尔运算符（and、or、not）组合而成。将公式作用于范围关系中的某个元组，结果可为真、假或未知。若结果为真，则该元组被选入结果。关系演算还包括量词，如存在量词（<em data-effect="italics">∃</em> 或 EXISTS）和全称量词（<em data-effect="italics">∀</em> 或 FOR ALL）。含存在量词（<em data-effect="italics">∃</em>）的公式只要至少一个元组满足即求值为真。含全称量词（<em data-effect="italics">∀</em>）的公式则要求范围关系中的每个元组都满足所述条件才求值为真。')
para('para-00045', '域关系演算不使用元组变量，而是定义域变量，其取值范围是属性类型域中的单个值。对于 n 度关系，域演算表达式如下所示：')
para('para-00046', '其中 v<sub>1</sub>、v<sub>2</sub>、…v<em data-effect="italics"><sub>n</sub></em> 表示取值范围为各属性类型域的域变量，COND 表示额外条件。')
para('para-00047', '前面选择专业编号为 3 的所有学生的学号和姓名的元组关系演算查询，现在可写为：')
para('para-00048', '在此我们定义了五个域变量：<em data-effect="italics">a</em> 对应 StudentID 的域，<em data-effect="italics">b</em> 对应 StudentName 的域，<em data-effect="italics">c</em> 对应 StudentAddress 的域，<em data-effect="italics">d</em> 对应 StudentCity 的域，<em data-effect="italics">e</em> 对应 StudentProgram 的域。条件 <em data-effect="italics">e</em> = 3 是一个选择条件。')
para('para-00051', '逻辑设计过程是指基于特定数据模型但与物理细节无关地设计数据库。关系 DBMS 的逻辑设计包括对表、关系和约束的规格说明。逻辑设计分四步进行：将概念模型映射为逻辑模型组件、用规范化验证逻辑模型、验证逻辑模型约束、对照用户需求验证逻辑模型。')
para('para-00052', '为判定关系模式设计的质量，我们遵循关系模式的非正式设计准则，并采用简单的质量度量，例如确保属性语义清晰、减少冗余信息以及减少空值。空值会造成重复工作，浪费存储空间并增加操作难度。')
para('para-00053', '飞机必须经过设计和安全测试。机翼是复杂部件，包含大量零件，形状各异（例如小型飞机的矩形机翼、椭圆形机翼、后掠机翼和梯形机翼），且需要多名设计人员协作完成。机翼通常使用计算机辅助设计（CAD）软件系统设计，这些系统借助数据管理系统来存储和检索数据。')
para('para-00056', '为减少数据冗余、提高数据完整性而构造关系数据库的过程称为数据库规范化。范式适用于表/关系，而不适用于整个数据库。规范化的主要类型有：')
Z['list-00003'] = '<ul id="list-00003">' + ''.join('<li>%s</li>' % x for x in [
 '第一范式（1NF），',
 '第二范式（2NF），',
 '第三范式（3NF），',
 'Boyce-Codd 范式（BCNF），以及',
 '第四范式（4NF）。',
]) + '</ul>'
para('para-00057', '还有更复杂的其他范式。1NF 中每个单元格只能包含一个（原子）值，且每列必须唯一命名。关系模型要求表满足 1NF；2NF 的表必须满足 1NF 且不存在部分依赖。3NF 的表必须满足 2NF 且不存在传递函数依赖。BCNF 是 3NF 的更强版本，用于解决异常问题。4NF 的表必须满足 BCNF/3NF 且不存在多值依赖。以下示例将一张表依次转换为 1NF、2NF 和 3NF。表 8.3 包含原始数据，随后转换为 1NF（表 8.4）、2NF（表 8.5）和 3NF（表 8.6、表 8.7 和表 8.8）。此处假设 Customer Name 是包含 First Name 和 Last Name 的复合属性，因此必须拆解为其组成属性，才能存入满足 1NF 的关系表。')

def simple_table(bid, cells):
    en = block_map(slug)[bid]['en']
    parts = re.split(r'(<t[hd]\b[^>]*>|</t[hd]>)', en)
    it = iter(cells); out = []; in_cell = False
    for p in parts:
        if re.match(r'^<t[hd]\b', p): in_cell = True; out.append(p)
        elif p in ('</th>', '</td>'): in_cell = False; out.append(p)
        elif in_cell: out.append(next(it))
        else: out.append(p)
    assert next(it, None) is None, bid
    Z[bid] = ''.join(out)

simple_table('blk-00023', ['客户姓名','商品 1','商品 2','Shirl Adam','牛奶','面包','Jeff Mark','果汁','水','Rana Park','面包','牛奶'])
simple_table('blk-00025', ['名','姓','商品 1','商品 2','Shirl','Adam','牛奶','面包','Jeff','Mark','果汁','水','Rana','Park','面包','牛奶'])
simple_table('blk-00027', ['名','姓','商品','Shirl','Adam','牛奶','Shirl','Adam','面包','Jeff','Mark','果汁','Jeff','Mark','水','Rana','Park','面包','Rana','Park','牛奶'])
simple_table('blk-00029', ['客户编号','名','姓','1','Shirl','Adam','2','Jeff','Mark','3','Rana','Park'])
simple_table('blk-00031', ['商品编号','商品','1','牛奶','2','面包','3','果汁','4','水'])
simple_table('blk-00033', ['客户编号','商品编号','1','1','1','2','2','3','2','4'])

para('para-00058', '将数据建模为带有行和列的一组表，称为关系数据库设计（RDD）。每行代表一条记录，每列代表一个属性。RDD 包含五个阶段：')
Z['list-00004'] = '<ol id="list-00004">' + ''.join('<li>%s</li>' % x for x in [
 '需求分析阶段，评估组织的信息需求。',
 '逻辑设计阶段，基于阶段 1 创建概念模型（实体—关系 [ER] 模型）。ER 描述特定知识领域中相互关联的属性。',
 '物理设计阶段，最大化数据库效率（统一建模语言 [UML]）。UML 帮助开发人员可视化不同部件之间的关系。',
 '实现阶段，将 ER 图中开发的表转换为 SQL。',
 '监控与维护阶段，确保 RDBMS 正常运行。',
]) + '</ol>'
para('para-00060', '设计好 ER 图后，需要将其转换为可由任何 RDBMS 直接实现的关系模型。ER 建模有助于创建依赖实体及其相互关系的概念模型。关系的度表示它关联了多少个实体。因此，关系可以是一元、二元、三元，更一般地说是 n 元。')
para('para-00061', '基数比用于指定在二元关系中相互关联的元组数量（即 1-1、1-N、N-1、M-N）。')
para('para-00062', 'ER 模型允许多值属性，用于表示包含值列表的属性。例如，一辆汽车实体可能有一个多值颜色属性，包含该车所有可用颜色的列表。')
para('para-00063', '在 ER 建模中，弱实体是指无法仅凭自身属性唯一标识、必须依赖强实体提供标识所需上下文的实体类型。例如，公司员工可能因健康保险而登记家属。此时家属实体是弱实体，需要使用作为强实体的员工 ID 才能完整标识该家属。')
para('para-00064', '将 EER 模型映射为关系模型须遵循以下步骤：')
Z['list-00005'] = '<ol id="list-00005">' + ''.join('<li>%s</li>' % x for x in [
 '常规实体类型的映射。创建一张表，包含该实体的所有简单属性，并选取其中一个码属性作为主键。若所选码来自 EER 模型中的复合属性，则对应的简单属性集合共同构成主键。',
 '弱实体类型的映射。为每个弱实体创建一张表，包含其所有简单属性，并包含构成所关联强实体码的属性。此时主键是所关联强实体的主键与弱实体的部分码（若有）的组合。',
 '二元 1:1 联系类型的映射。一种方案是为每个参与实体创建一个关系，在其中一个关系中选定主键，并在第二个关系中设置引用该主键的外键。某些情况下，将两个参与实体的关系合并为一个，或在两个关系之间创建交叉引用（即联系关系）更为合适。',
 '二元 1:N 联系类型的映射。为每个参与实体创建一个关系。将联系“一”端的主键作为外键添加到“多”端。也可采用联系关系，但很少这样做。',
 '二元 M:N 联系类型的映射。为每个参与实体创建一个关系，同时再创建一个联系关系，并将表示参与实体类型的各关系的主键作为外键纳入其中；这些外键的组合构成该联系关系的主键。',
 '多值属性的映射。为每个多值属性创建一个新关系，其中包含与原实体类型中多值属性对应的属性，并将包含该多值属性的实体所对应关系的主键作为外键纳入。新关系的主键由该多值属性对应属性与外键组合而成。',
 '<em data-effect="italics">n</em> 元联系类型的映射。为每个 <em data-effect="italics">n</em> 元联系创建联系关系，并将表示参与实体类型的各关系的主键作为外键纳入。',
 '特化或泛化的映射。将每个含 m 个子类 {S<sub>1</sub>, S<sub>2</sub>, . . . , S<em data-effect="italics"><sub>m</sub></em>} 和泛化超类 C 的特化（其中 C 的属性为 {k, a<sub>1</sub>, . . . a<em data-effect="italics"><sub>n</sub></em>}，k 为主码）转换为关系模式，可采用以下四种方案之一：方案 8A：超类与子类各建多个关系；方案 8B：仅建子类多个关系；方案 8C：单个关系加一个类型属性；方案 8D：单个关系加多个类型属性。',
 '联合类型的映射。当映射一个其定义超类具有不同码的范畴时，通常在创建与该范畴对应的关系时指定一个新的码属性，称为代理键。',
]) + '</ol>'
para('para-00065', '将逻辑概念赋予物理构造称为物理数据库设计。物理设计步骤的输入是系统的逻辑表示。这是数据库设计人员与 DBA 的共同职责。物理设计的主要责任是在确保数据完整性的同时优化性能。物理设计关注的主要问题有存储介质、文件结构和索引。数据库使用“标准”文件系统存储在磁盘上，而非为数据库“定制”的文件系统。数据库运行在未经修改的通用操作系统上。')
para('para-00066', '数据库表存储在磁盘存储设备中——即存储数据的存储器件——如硬盘、闪存、磁盘、光盘和磁带，如图 8.9 所示。表中的记录可以是定长的（即记录长度完全相同），也可以是变长的（即记录长度不同）。所有记录被划分到块中，记录长度可以超过块大小，这称为跨块记录。假设每个关系存储为一个文件，每个元组是文件中的一个记录。文件可以是有序的（即记录按某字段排序），也可以是无序的（即记录没有任何顺序）。平均记录访问时间是系统访问一条记录所需的平均时间。廉价磁盘冗余阵列（RAID）将信息分布在低成本硬盘阵列上。')
para('para-00067', '文件组织与索引用于尽量减少频繁查询所需的块访问次数。文件组织类型很多，最常用的是顺序组织、相对组织和索引组织。在顺序文件组织中，记录按存储顺序排列，新记录追加在末尾。在相对组织中，为每条记录分配一个数字键，以便随时重新排列记录顺序。与相对组织类似，索引组织也使用键，但键是唯一且固定的。此外还有许多其他文件组织类型，如堆、散列、B+ 和聚簇文件组织。文件组织中的堆指无序的记录集合，新记录被放在任何有空闲空间的位置，不强制特定顺序。图 8.10 给出了堆文件组织的示例。')
para('para-00069', '处理查询包括五个步骤：')
Z['list-00006'] = '<ol id="list-00006">' + ''.join('<li>%s</li>' % x for x in [
 '解析：检查查询语法、用户权限、表名和属性名',
 '<span data-type="term" id="term-00051" group-by="t">翻译</span>：从高级语言翻译为机器语言',
 '<span data-type="term" id="term-00052" group-by="o">优化器</span>：选择最佳执行计划',
 '<span data-type="term" class="no-emphasis" id="term-00053" group-by="e">执行</span>：运行所选计划',
 '<span data-type="term" class="no-emphasis" id="term-00054" group-by="e">求值</span>：返回查询结果',
]) + '</ol>'
para('para-00071', '假设你要在一个巨大的数据库中查找某条特定记录，而该记录位于末尾。为检索该记录，系统逐条顺序移动记录，处理耗时很长。让我们借助表 8.9 来完成这个 SQL 练习。')
simple_table('blk-00053', ['员工','编号','名','姓','国家','1','Sam','Smith','美国','2','Adam','Bell','英国','3','Matt','John','美国','4','John','Zack','美国','5','Andy','Dave','英国'])
para('para-00072', '我们使用以下 SQL 语句查找“Andy”：')
para('para-00073', '查找 Andy 需要五次比较，因为 Andy 位于表的末尾。然而，如果按字母顺序对数据进行排序（表 8.10），查找姓名会更快（只需两次比较）。')
simple_table('blk-00055', ['员工排序','名','姓','索引','Adam','Bell','2','Andy','Dave','5','John','Zack','4','Matt','John','3','Sam','Smith','1'])
para('para-00074', '索引保存已排序的字段，并从每条记录指向数据存储所在的对应记录（图 8.11）。')
para('para-00075', '索引有助于提升查询过程的性能。在 SQL 中创建索引可更快地从数据库检索数据。以下是创建索引和创建唯一索引的 SQL 语法。注意，<span data-type="term" class="no-emphasis" id="term-00057" group-by="U">UNIQUE</span> 指索引中所有行都必须唯一，即在该索引的所有列上，任一行都不能与另一行具有相同的非空值。')
para('para-00076', '此外，你可以随时使用 drop 语句删除索引：')
para('para-00077', '为属性建立索引需要一个键；不过，索引可以由一个或多个属性构成。如果一张表需要多个索引，我们需要决定对哪个属性进行聚簇。通常情况下，索引使用二叉树、B 树或 B+ 树实现。实践中，B+ 树在数据库系统中更为常用。二叉树是每个节点最多有两个子节点的树；B 树将二叉树推广为可有多个子节点，也可能只有一个子节点；B+ 树则是每个节点有大量子节点的树，但在某些情况下（如等值条件）使用散列索引更高效。规范化数据库是通过消除数据冗余来增强表中数据完整性的数据库。反规范化是一种提高规范化数据库性能的策略，它添加冗余数据（如额外属性）、新增表或创建实例，主要目标是通过让数据更易于访问来缩短查询运行时间。')
para('para-00078', '关系模型使用两类构造子。一种是“聚合”，通过聚合包含不同类型数据的各列来创建表；另一种是“集合”，使表中能够汇集多条记录。')
para('para-00080', '这种方法是否存在局限？')
para('para-00082', '数据库架构是对设计的表示，帮助设计、开发、实现和维护 DBMS。本节介绍 RDBMS 体系结构、数据库 API、对象持久化与对象关系映射（ORM）以及 RDBMS 应用示例。')
para('para-00083', '关系数据库管理系统（RDBMS）体系结构可分为集中式系统体系结构和分层系统体系结构。在集中式体系结构中，DBMS 的职责由单一集中实体——大型机数据库——承担，如今这种方案已很少见，成本高且难以维护。分层体系结构旨在通过将强大中心计算机的计算能力与个人计算机（PC）的灵活性相结合，解耦集中式配置。')
para('para-00085', '在分层 DBMS 系统体系结构中，客户端应用可以查询数据库服务器并接收结果。既可以使用进程内 DBMS（如 SQLite），也可以访问独立 DBMS 服务器（如 Postgres）。希望利用 DBMS 所提供服务的客户端应用，需使用由 DBMS 提供的特定 API。该数据库 API 暴露一个接口，客户端应用可通过它访问和查询 DBMS。数据库服务器接收客户端发出的调用，执行相关操作后返回结果。很多情况下，客户端与服务器接口通过网络套接字实现，在计算机网络上协同工作。数据库 API 的主要目标是暴露一个接口，使其他方能够利用 DBMS 提供的服务。大多数 DBMS 厂商提供专有的、特定于 DBMS 的 API（缺点是客户端应用必须知晓服务器端将使用哪种 DBMS）。此外，也提出了通用、与厂商无关的 API，它们便于将应用移植到多种 DBMS 上。')
para('para-00089', 'RDBMS 包含多项特性，如事务管理、并发控制、数据分布、分布式事务管理、分布式与并行处理、恢复以及安全。')
para('para-00090', '大多数数据库系统是多用户的。虽然事务管理允许多个用户并发访问同一数据，但可能引发不同类型的异常，从而导致 DBMS 或其环境出错。RDBMS 必须确保事务支持下文所述的 ACID（原子性、一致性、隔离性、持久性）性质。')
para('para-00091', '事务是由单个用户或应用引发的一组数据库操作，应视为一个不可分割的工作单元（例如同一客户两个银行账户之间的转账）。事务要么完全成功，要么完全失败。')
para('para-00094', '将数据存储在多个位置以提高数据可用性和检索性能的过程称为数据复制。位于不同站点的多个数据库可能需要实时同步，以确保一致性和最佳性能（例如分片）。分片有以下几种类型：')
Z['list-00007'] = '<ul id="list-00007">' + ''.join('<li>%s</li>' % x for x in [
 '<span data-type="term" id="term-00075" group-by="v">垂直分片</span>：由数据列的一个子集组成；可通过 JOIN 查询获得全局视图；当某节点只关心元组的部分属性时很有用',
 '<span data-type="term" id="term-00076" group-by="h">水平分片（分库分表）</span>：分片由满足查询谓词的行组成；可通过 UNION 查询获得全局视图；在 NoSQL 数据库中很常见',
 '<span data-type="term" id="term-00077" group-by="m">混合分片</span>：结合水平分片与垂直分片；可通过 JOIN + UNION 查询获得全局视图',
]) + '</ul>'
para('para-00095', '分布式事务是跨多个数据库系统执行的一组操作。分布式事务管理协调多个数据库之间的资源。事务管理器使用两阶段提交（2PC）决定提交还是回滚事务。2PC 的步骤如图 8.12 所示。')
para('para-00097', '许多数据库（包括 NoSQL）使用并行处理，即多个处理器同时处理不同任务或同一任务的不同部分，从而能够并发处理大量数据。分布式数据库系统将数据及数据检索功能分布到多个数据源或位置。图 8.13 展示了分布式数据库的不同体系结构。在共享内存体系结构中，运行 DBMS 软件的多个互连处理器共享相同的中央存储器和辅助存储器。在共享磁盘体系结构中，每个处理器有自己的中央存储器，但通过网络附加存储（NAS）或存储区域网络（SAN）与其他处理器共享辅助存储器。在无共享体系结构中，每个处理器拥有自己的中央存储器和硬盘单元，数据共享通过处理器之间网络通信实现。')
para('para-00098', '可扩展性是衡量系统为响应任何系统变化而扩展（提高或降低）性能和/或成本的能力。可扩展性可通过垂直扩展（提高每个节点的容量）和水平扩展（增加更多节点）实现。并行数据库侧重于为提升性能而进行数据分布，以及查询内并行与查询间并行。联邦数据库采用无共享体系结构中的节点，每个节点运行独立的 DBMS 实例并采用水平数据分片。')
para('para-00101', '使用一组控制措施保护数据安全、保证高度机密性，称为数据库安全。数据库面临的安全问题包括人为错误（如共享密码和弱密码）、SQL 注入（在数据库查询中使用 SQL 攻击字符串）、溢出攻击（向固定长度内存块写入大量数据导致溢出）、拒绝服务攻击（DoS，使用大量请求使服务器崩溃）以及内部和外部攻击（图 8.14）。')
para('para-00102', '保护数据库的方法有很多，例如自主访问控制（可使用一组策略授予或拒绝对象访问）、强制访问控制（限制授予或拒绝对资源对象访问的能力）、统计数据库安全（侧重保护数据库中存储的统计值）、加密（将数据转换为秘密代码以隐藏真实含义）以及公钥基础设施（管理数据库所需的一组角色和策略）。')
run2(slug, '8.3 关系数据库管理系统', Z)
