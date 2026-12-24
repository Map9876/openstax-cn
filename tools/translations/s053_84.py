# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, 'tools/translations')
from s053_core import run2, figmap2, h3map

slug = '8-4-nonrelational-database-management-systems'
H3 = {
 'Learning Objectives': '学习目标',
 'Legacy Databases': '遗留数据库',
 'Hierarchical Model': '层次模型',
 'Non-First Normal Form DBMSs': '非第一范式 DBMS',
 'Object Databases and Object Persistence': '对象数据库与对象持久化',
 'Principles of Object Persistence': '对象持久化原则',
 'OODBMSs and ODBs': 'OODBMS 与面向对象数据库',
 'MongoDB': 'MongoDB',
 'Extended Relational Databases': '扩展关系数据库',
 'Limitations of the Relational Model': '关系模型的局限',
 'Active RDBMS Extensions': '主动 RDBMS 扩展',
 'Object-Relational RDBMS Extensions': '对象关系 RDBMS 扩展',
 'Nonrelational Database Management System': '非关系数据库管理系统',
 'XML Databases': 'XML 数据库',
 'Differences between XML and Relational Data': 'XML 与关系数据的差异',
 'Mappings between XML and Object-Relational Data': 'XML 与对象关系数据之间的映射',
 'IT Solutions and Security Issues': 'IT 解决方案与安全问题',
 'Unstructured Data and NoSQL Databases': '非结构化数据与 NoSQL 数据库',
 'Key-Value Stores': '键值存储',
 'Tuple and Document Stores': '元组与文档存储',
 'Column-Oriented Databases': '面向列的数据库',
 'Graph-Based Databases': '基于图的数据库',
 'Other NoSQL Databases': '其他 NoSQL 数据库',
 'Transaction Management and Concurrency in NoSQL Databases': 'NoSQL 数据库中的事务管理与并发',
 'C++ and Databases': 'C++ 与数据库',
 'Query Languages and APIs for NoSQL Databases': 'NoSQL 数据库的查询语言与 API',
 'Cloud and Other Data Management Services': '云及其他数据管理服务',
 'Cloud Data as a Service (DaaS)': '云数据即服务（DaaS）',
 'Blockchain DBMSs': '区块链 DBMS',
}
Z = h3map(slug, H3)
Z['page_72cbc6b8-56a1-4a29-b540-f508c10c4dec_titlecreatedbycookbook'] = '<h2 data-type="document-title" id="page_72cbc6b8-56a1-4a29-b540-f508c10c4dec_titlecreatedbycookbook" data-rex-keep="true"><span class="os-number">8.4</span>\n<span class="os-divider"> </span>\n<span data-type="" itemprop="" class="os-text">非关系数据库管理系统</span></h2>'
Z.update(figmap2(slug, {
 'fig-00001': '层次模型展示了一个根父节点连接到三个子节点',
 'fig-00002': '服务概要说明服务做什么，服务基础说明如何访问它，服务模型说明它如何工作',
 'fig-00003': '同一段代码分别用 (a) XML 和 (b) JSON 编写，展示了两种格式的差异',
 'fig-00004': '该图可视化了基于树的 DOM API：(a) 显示输入 XML 代码，(b) 突出显示内存中的树表示，(c) 展示对应的 DOM 树',
}))
def para(bid, txt): Z[bid] = '<p id="%s">%s</p>' % (bid, txt)
para('para-00001', '学完本节后，你将能够：')
Z['list-00001'] = '<ul id="list-00001">' + ''.join('<li>%s</li>' % x for x in [
 '讨论各类遗留数据库管理系统',
 '解释非第一范式（NFNF）数据库管理系统的功能',
 '识别对象数据库与对象持久化的各种特征',
 '区分各种关系数据库管理系统扩展',
 '描述 XML 数据库',
 '总结非结构化数据以及非仅限 SQL（NoSQL）数据库的兴起',
 '区分与云相关的数据管理服务及其他类型的数据库',
]) + '</ul>'
para('para-00002', '非关系数据库是不采用行和列等传统方式存储数据的数据库。相反，非关系数据库根据所存数据的类型，采用不同的存储模型以满足特定需求。关系数据库通常将数据存储在表中，列表示数据的属性，行表示单条记录。这种结构经过优化，适合使用 SQL 查询快速检索和操作数据。相比之下，非关系数据库针对存储和查询大量数据进行了优化，通常采用专门格式以实现高效索引与查询。这种格式可能包括列式存储和压缩技术。')
para('para-00003', '平面文件数据库和多文件关系数据库是两种主要的遗留 DBMS。平面文件数据库使用简单结构将数据存储在文本文件中，文件中每行保存一条记录。多文件关系数据库比平面文件结构更灵活，因为它为创建和更新数据提供了更多功能，包含多个相互关联、由行和列组成的数据表。')
para('para-00004', '层次模型是以记录形式存储数据并组织为树形结构的模型。其结构为父子关系，每个父节点可以连接一个或多个子节点，如图 8.15 所示。例如，IBM IMS 是用于联机事务处理（OLTP）的层次数据库管理系统软件。')
para('para-00008', '面向对象数据库管理系统（OODBMS）提供唯一的对象标识符来访问每个对象。持久化在时间和空间上建立，即使父对象被删除，该对象仍然存在，这意味着它在时间上是持久的。OODBMS 的一个例子是 db4o，这是一个面向 Java 和 .NET 环境的开源可嵌入对象数据库。它使开发人员能够直接存储和检索对象，而无需将对象映射到关系数据库模式。')
para('para-00009', '当某对象在被从内存中移除之前一直不被删除时，就出现了对象持久化。换句话说，瞬时对象只在程序运行期间需要，程序终止时即可丢弃。持久化策略包括按类持久化、按创建持久化、按标记持久化、按继承持久化和按可达性持久化。')
para('para-00011', 'OODBMS 约于 1985 年出现，最初是面向对象编程语言的扩展。面向对象程序员将开发成果作为对象存储，并在 OODBMS 中修改已有对象以生成新对象。OODBMS 以透明方式存储持久对象，支持持久化正交性，并保证 ACID 性质。OODBMS 有许多局限，如缺乏通用数据模型、与 RDBMS 相比经验不足、支持不足以及复杂度高。对象数据管理组（ODMG）成立于 1991 年，基于对象管理组（OMG）标准，其主要思想是制定一组规范以开发对象数据库应用。ODMG 经历了五次修订，最后一版为 ODMG 3.0。大多数主流数据库应用是将面向对象编程语言与 RDBMS 结合使用，而非使用对象关系映射（ORM）。')
para('para-00013', '扩展关系数据库（ERDBMS）结合了 RDBMS 与 OODBMS 的特征。ERDBMS 产品提供关系数据模型和查询语言，并扩展纳入 OODBMS 的特性。')
para('para-00016', '对象关系 DBMS（ORDBMS）保留关系作为基本构造块、SQL 作为核心 DDL/DML，但使用了以下 OO 扩展：用户定义类型（UDT）、用户定义函数（UDF）、继承、行为、多态、集合类型、大对象（LOB）以及递归 SQL 查询。')
para('para-00017', '有人告诉你，一种新型数据结构已经发布，它刻画了从位于网络边缘的传感器采集的新数据形式。')
para('para-00019', '可扩展标记语言（XML）是一种类似 HTML 的标记语言，但标签由用户自定义，不使用 HTML 那样的预定义标签。XML 最古老的模式语言是文档类型定义（DTD）。XML Schema 是描述 XML 文档结构的元数据。可扩展样式表语言（XSL）定义了 XML 的特性与语法，包含用于转换 XML 文档的语言（XSLT）和用于指定格式的 XML 词汇表（XSL-FO）。XML 命名空间是可用作 XML 文档中元素名称的一组名称。XML 路径语言（XPath）使用路径表达式选取 XML 文档中的节点。XML 数据库是一种数据持久化系统，其中数据以 XML 格式指定和存储。它易于编码，但 XML 数据库尚无普遍接受的规则。')
para('para-00021', '本体是使用 Web 本体语言（OWL）描述现实世界实体及实体间关系的语义数据（图 8.16）。要将 XML 数据转换并映射到关系数据库，可使用基于表的映射，将数据从 XML 等外部源复制到选定的表中。数据库模式是定义数据库内数据如何组织的结构。模式无关映射将 OWL 类和实例数据都存放在单张表中，便于解析文件并装入数据库。模式感知映射则将 OWL 模式映射到相应的表，再将实例数据装入所选表。')
para('para-00022', 'IT 解决方案可帮助应对组织可能面临的一系列安全问题。常见的安全 IT 解决方案包括加密和防病毒软件。')
para('para-00024', '非结构化数据是不按数据模型组织、无法存储在传统关系数据库中的数据。NoSQL 数据库与模式无关，提供了存储和操作大量非结构化与半结构化数据所需的灵活性。用户在设置时无需知道将存储哪些类型的数据，系统可以适应数据类型和模式的变化。NoSQL 数据库设计为将数据分布在不同节点上，通常具有更强的水平可扩展性和容错性。MongoDB Atlas 是一个完全托管、在云端运行的 NoSQL 数据库系统示例。')
para('para-00025', 'NoSQL DBMS 不遵循 ACID，且不保证数据一致性。NoSQL DBMS 提供的是最终一致性：当旧数据被覆盖时，可能暂时返回略有偏差的结果。例如，谷歌搜索引擎的索引不能在人们同时搜索某个词时覆盖其数据，因此搜索期间不会给出最新结果，但会给出它能提供的最佳答案。虽然这种机制不适用于必须保证数据一致性的场景（如金融交易），但对于要求速度而非绝对精确的任务完全够用。')
para('para-00027', '元组与文档存储数据库以 XML 或 JSON 格式存储数据，以文档名称作为键，以文档内容作为值。')
para('para-00032', '随着数据量增长，并行事务数量也随之增加。此时可通过扩展系统能力（垂直扩展）或将多台服务器组成集群（水平扩展）来提升容量。NoSQL 数据库为了性能与可用性，将数据分布在数据库节点集群上。')
para('para-00033', '在许多 NoSQL 实现中（如 Cassandra、谷歌的 BigTable、亚马逊的 DynamoDB），所有节点实现相同功能，并能通过成员协议充当请求协调者。成员协议检查每个节点的可用性，使节点之间更容易应用索引，但不保证每个节点在任何时刻都知晓其他所有节点。散列是将键转换为另一个值以实现哈希表的过程。一致性散列可避免在增删节点时将每个键重新映射到新节点。一致性散列使用取模运算符（%）在服务器间分布键，语法为 (H(key) = key % N)，其中 N 为服务器数量。最终一致性意味着数据及其副本在每次事务之后的某个时间点达到一致。NoSQL 数据库被归为最终一致性，因为它保证的是最新信息；因此，许多 NoSQL 数据库基于 CAP 定理提供所谓的最终一致性。CAP 定理指出，分布式计算机系统无法同时满足以下三个性质：一致性（所有节点在同一时刻看到相同数据）、可用性（保证每个请求都收到响应，表明成功或失败）以及分区容错性（即使节点宕机或新增节点，系统仍继续工作）。')
para('para-00034', '要求你用 C++ 开发一个程序，该程序需要存储并检索数据以供后续使用。')
para('para-00036', '对于此应用，你会推荐哪种类型的非关系数据库管理系统？')
para('para-00038', '在数据库应用中处理 XML 需要先解析文档，再使用诸如文档对象模型（DOM API）之类的 API 处理代码。DOM API 是基于树的 API（即内存表示是一棵树）。图 8.18 展示了 XML 代码及其对应 DOM 树的示例。')
para('para-00040', '数据即服务（DaaS）是一种利用云来存储、处理和管理数据的技术。DaaS 使用 Web 服务处理位于互联网上的数据。许多厂商提供 DaaS，如 Azure、AWS、GCP 和 IBM Cloud。亚马逊云服务（AWS）为 DaaS 提供了多种方案，例如面向关系数据库的 Aurora、RDS 和 Redshift，以及面向键值数据库的 DynamoDB。')
para('para-00042', '安全记录状态变迁的技术称为区块链。由于比特币等加密货币的应用，它引起了全世界的关注。在医疗保健领域，区块链技术可用于建立安全透明的系统来管理医疗数据，有助于改善患者隐私、减少欺诈并提升医疗系统效率。区块链 DBMS 是一种以块数据结构存储数据的数据库，每个块通过提供密码学安全性和不可变性与其他块相连。')
run2(slug, '8.4 非关系数据库管理系统', Z)
