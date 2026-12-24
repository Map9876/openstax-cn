# -*- coding: utf-8 -*-
import sys, re
sys.path.insert(0, 'tools/translations')
from s053_core import run2, figmap2, h3map, block_map

slug = '8-2-data-management-systems'
H3 = {
 'Learning Objectives': '学习目标',
 'Definition and Characteristics': '定义与特征',
 'University Miniworld': '大学 miniworld',
 'Applications of Database Technology': '数据库技术的应用',
 'Specialized Database Systems': '专用数据库系统',
 'Elements of Database Systems': '数据库系统的组成要素',
 'Database Systems and Database Management': '数据库系统与数据库管理',
 'Databases Impact All Industries': '数据库影响所有行业',
 'DBMS Facets': 'DBMS 的各个方面',
 'Data Model Categories': '数据模型类别',
 'Single vs. Multiuser DBMSs': '单用户与多用户 DBMS',
 'DBMS Users': 'DBMS 用户',
 'DBMS Architectures': 'DBMS 体系结构',
 'DBMS Usage Areas': 'DBMS 应用领域',
}
Z = h3map(slug, H3)
Z['page_90f6c9d7-d223-4d91-97be-229daecea06d_titlecreatedbycookbook'] = '<h2 data-type="document-title" id="page_90f6c9d7-d223-4d91-97be-229daecea06d_titlecreatedbycookbook" data-rex-keep="true"><span class="os-number">8.2</span>\n<span class="os-divider"> </span>\n<span data-type="" itemprop="" class="os-text">数据管理系统</span></h2>'
Z.update(figmap2(slug, {
 'fig-00001': 'DBMS 包含多个组件：DBMS 接口、查询处理器、存储管理器、连接管理器、安全管理器、DDL 编译器和数据库实用程序',
 'fig-00002': '这个 MySQL Workbench 图形用户界面示例展示了导航窗口、查询窗口和结果窗口（来源：经 Oracle 许可使用）',
 'fig-00003': '在这个多用户 DBMS 中，多个用户同时访问同一系统',
}))
P = {
 'para-00001': '学完本节后，你将能够：',
 'para-00002': '请记住，数据是你能够收集的任何原始事实，例如数字 48502。当我们处理数据时，就得到了有意义的信息。例如，数字 48502 是一个邮政编码。当相关数据集合在一起时，我们称之为数据库。要存储、检索、编辑和维护数据库中的相关数据，我们需要一种称为数据库管理系统（DBMS）的系统。',
 'para-00003': '数据、数据模型、数据库和 DBMS 这些概念彼此关联。数据涉及可记录且带有隐含意义的已知事实。数据模型是一种抽象模型，包含一组概念，用于描述数据库的结构、操作这些结构的操作以及数据库应遵守的 certain 约束。数据库是特定业务流程或问题情境中相关数据项的集合；大型商业数据库的一个例子是 amazon.com 维护的数据库。DBMS 是用于定义、创建、使用和维护数据库，同时考虑适当安全措施的软件包。miniworld，或称论域（UoD），表示存储在数据库中的现实世界数据的某个方面（例如大学的学生成绩）。数据库方法有许多特征，例如在效率、一致性和维护方面优于文件方法；在应用与数据之间提供松耦合以及数据查询与检索功能；消除冗余并清洗数据；支持多用户事务，使多个用户能够访问相同数据并拥有数据的多种视图；并允许用户和应用之间共享数据。',
 'para-00004': '让我们把大学看作一个 miniworld。在这个 miniworld 中，我们需要定义一个数据字典来描述以下内容：学生、课程、教学班、院系和教师。',
 'para-00005': '请提出一个属于大学环境的 miniworld。定义其中包含的主要条目，例如 STUDENTs = ID + FirstName + LastName。',
 'para-00011': '数据库应用是为高效、安全地收集、存储、访问、检索和管理信息而设计的程序或软件。以下是一些数据库应用的例子：多媒体应用（如 YouTube、Spotify）、生物识别应用（如指纹、视网膜扫描）、可穿戴设备应用（如 Fitbit、Apple Watch）、地理信息系统（GIS）应用（如 Google Maps）、传感器应用（如核反应堆）、大数据应用（如沃尔玛）以及物联网应用（如远程信息处理）。',
 'para-00013': '数据库管理系统的主要组成要素包括硬件、软件、数据、过程、语言和用户。硬件包括计算机和硬盘等物理设备。软件指用于管理和控制数据库的一组程序。数据包括数据库内组织和处理后的原始数据与信息。过程是用于管理数据库的指令。数据库用户是有权访问、分析、更新和维护数据的人（例如信息架构师、数据库设计人员、数据库管理员、数据库应用开发人员和业务用户）。数据库语言用于编写访问和更新数据库中数据的指令。表 8.1 给出了数据库语言的不同示例及其定义和实例。',
 'para-00014': '使用 DBMS 有许多优点，例如控制数据存储中的冗余。当同一份数据保存在数据库中两个不同位置时，就可能出现数据冗余。DBMS 改进了开发和维护工作、多个用户之间的数据共享，并限制对数据的未授权访问。例如，只有 DBA 人员使用特权命令和设施，为程序对象提供持久存储（如面向对象 DBMS 使程序对象持久化），提供存储结构（如索引）以实现高效查询处理。此外，DBMS 提供数据独立性，帮助用户轻松更改数据库。',
 'para-00015': '数据独立性有两种类型。第一种是物理数据独立性，将概念层与物理层分离（例如使用新的存储设备如硬盘）；第二种是逻辑数据独立性，将数据的任何更改与数据格式分离。DBMS 通过添加主键来提供完整性规则，保证每条记录唯一。DBMS 允许你管理结构化、半结构化和非结构化数据。',
 'para-00016': '已组织到格式化数据库中并具有关系键的数据（如关系数据）称为结构化数据。未组织在格式化数据库中但具有某些组织属性的数据（如 XML 数据）称为半结构化数据。既未组织在格式化数据库中、也不具有组织属性的数据（如 PDF）称为非结构化数据。DBMS 提供整个数据库的备份副本，按既定策略（可能每天一次）进行备份。备份副本应存放在安全位置，用于在原始数据发生故障、丢失或损坏时恢复数据库。',
 'para-00017': '数据库、数据库技术以及“大数据”（复杂数据集）对银行、保险、零售、医疗、房地产、电子商务、法律、教育以及近来的社交网络等行业都有巨大影响。数据收集也在推动医学、环境研究、科学和移动技术领域的发展。',
 'para-00019': 'DBMS 包含如图 8.6 所示的各种组件。DBMS 接口是数据库与用户之间的主要通信线路。接口类型很多，例如基于 Web 的、独立查询语言、命令行、基于表单、图形用户界面（GUI）、自然语言、管理接口和网络接口。',
 'para-00020': '连接管理器管理报表、书籍、对象和批处理。对于每个数据库，连接管理器提供连接名称、数据源类型和值。安全管理器是用于保护数据库免受威胁的一组过程。数据描述语言（DDL）编译器将高级语言中的语句翻译为查询求值引擎能理解的低级指令。查询处理器充当用户与 DBMS 数据引擎之间的中介，负责传达查询请求，包括 DML 编译器、查询解析器、查询重写器、查询优化器和查询执行器。存储管理器是负责在数据库中编辑、存储、更新、删除和检索数据的程序，例如事务管理器、缓冲管理器、锁管理器和恢复管理器。DBMS 实用程序是用于管理和控制数据库活动的一组工具，例如装入实用程序、重组实用程序、性能监视实用程序、用户管理实用程序以及备份与恢复实用程序。图 8.7 展示了导航窗口、结果窗口、日志窗口和查询窗口。',
 'para-00022': '数据模型可以是概念模型（用 EER 或 UML 表示法表示）、逻辑模型、物理模型或自描述模型。各种逻辑数据模型可分类如下：',
 'para-00023': '使用单用户 DBMS 时，一次只有一名用户可以使用数据库。多用户 DBMS 允许多名用户并发使用数据库。图 8.8 展示了多用户 DBMS。',
}
for bid, txt in P.items():
    txt = txt.replace('certain 约束', '某些约束')
    Z[bid] = '<p id="%s">%s</p>' % (bid, txt)

Z['list-00001'] = '<ul id="list-00001">' + ''.join('<li>%s</li>' % x for x in [
 '定义数据管理系统的重要术语和特征',
 '解释刻画数据库管理系统的各个方面',
]) + '</ul>'

# Table 8.1: replace th and td texts (preserve SQL code blocks)
en_tbl = block_map(slug)['blk-00013']['en']
parts = re.split(r'(<t[hd]\b[^>]*>|</t[hd]>)', en_tbl)
cell_zh = [
 '语言', '定义', '关系 DBMS（SQL）',
 '<span data-type="term" id="term-00015" group-by="d">数据库描述语言（DDL）</span>',
 '用于在数据库管理系统中创建、更新和删除存储结构', None,
 '<span data-type="term" id="term-00016" group-by="d">数据操作语言（DML）</span>',
 '用于在数据库管理系统中创建、更新和删除数据', None,
 '<span data-type="term" id="term-00017" group-by="d">数据查询语言（DQL）</span>',
 '用于查询数据库', None,
 '<span data-type="term" id="term-00018" group-by="d">数据控制语言（DCL）</span>',
 '用于控制数据库管理系统中可用特性的使用', None,
]
it = iter(cell_zh)
out = []
in_cell = False
for p in parts:
    if re.match(r'^<t[hd]\b', p):
        in_cell = True; out.append(p)
    elif p == '</th>' or p == '</td>':
        in_cell = False; out.append(p)
    elif in_cell:
        z = next(it)
        out.append(p if z is None else z)
    else:
        out.append(p)
assert next(it, None) is None
Z['blk-00013'] = ''.join(out)

Z['list-00002'] = '<ul id="list-00002">' + ''.join('<li>%s</li>' % x for x in [
 '<span data-type="term" id="term-00035" group-by="h">层次 DBMS</span>是一种数据模型，其中数据组织为树状模型，DML 是过程式且面向记录的，查询处理器是逻辑的，内部数据模型相互交织（例如 IBM 的 IMS）。',
 '<span data-type="term" id="term-00036" group-by="n">网状 DBMS</span>是一种数据模型，其中数据组织为网状模型，DML 是过程式且面向记录的，查询处理器是逻辑的，内部数据模型相互交织（例如 Computer Associates 的 CA-IDMS）。',
 '<span data-type="term" id="term-00037" group-by="r">关系 DBMS</span>是一种数据模型，其中数据组织为关系数据模型，使用 SQL 作为声明式、面向集合的数据库语言，查询处理器在逻辑数据模型与内部数据模型之间严格分离。关系 DBMS 是业界最流行的类型（例如 Oracle 的 MySQL 开源数据库、Oracle DBMS、IBM 的 DB2 以及 Microsoft SQL）。',
 '<span data-type="term" id="term-00038" group-by="o">面向对象 DBMS</span>是一种数据模型，其中数据组织为面向对象（OO）数据模型，在与 OO 宿主语言配合使用时避免阻抗失配。 it 也称为 OODBMS 或 ODB（例如 Versant 的 db4o 开源数据库、Intersystems 的 Caché、GemTalk Systems 的 GemStone/S，由于复杂度较高，它们仅在细分市场取得成功）。',
 '<span data-type="term" id="term-00039" group-by="X">XML DBMS</span>是一种使用 XML 数据模型存储数据的数据模型。它可以是原生 XML DBMS（例如 BaseX 和 eXist），将 XML 文档的树结构映射到物理存储结构；也可以是支持 XML 的 DBMS（例如 Oracle 和 IBM Db2），即在现有 DBMS 上扩展存储 XML 数据的能力。',
 '非仅限 SQL 的 DBMS，即 <span data-type="term" id="term-00040" group-by="N">NoSQL DBMS</span>，包含多种大型非结构化数据，分为文档型、图型、<span data-type="term" class="no-emphasis" id="term-00041" group-by="k">键值存储</span>和<span data-type="term" class="no-emphasis" id="term-00042" group-by="c">面向列的数据库</span>。NoSQL DBMS 注重可扩展性以及处理不规则或高度易变数据结构的能力（例如 <span data-type="term" class="no-emphasis" id="term-00043" group-by="A">Apache Hadoop</span>、<span data-type="term" class="no-emphasis" id="term-00044" group-by="M">MongoDB</span>、<span data-type="term" class="no-emphasis" id="term-00045" group-by="N">Neo4j</span>）。当数据不遵循特定顺序或性质时，就会出现不规则数据结构。易变数据通常存储在高速缓存中，容易丢失。',
]).replace(' it 也称为', '它也称为')
run2(slug, '8.2 数据管理系统', Z)
