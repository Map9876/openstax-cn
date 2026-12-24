# -*- coding: utf-8 -*-
"""S060 batch: chapter review, key terms, summary, intro & short question pages."""
import json, re, sys
sys.path.insert(0, 'tools/translations')
from s057_core import run2, hmap, listmap_full
from s059_parts import qpage, olmap, hmap2

BOOK = 'introduction-computer-science'

# 13-chapter-review: upstream 404; rebuild using the same structure as prior chapter-review pages
SLUG = '13-chapter-review'
TITLE = '章节复习'
items = [
 ('13-summary', '小结'), ('13-key-terms', '关键术语'), ('13-review-questions', '复习题'),
 ('13-conceptual-questions', '概念题'), ('13-practice-exercises', '练习题'),
 ('13-problem-set-a', '习题集 A'), ('13-problem-set-b', '习题集 B'),
 ('13-thought-provokers', '思考题'), ('13-labs', '实验'),
]
en_items = [
 ('13-summary', 'Summary'), ('13-key-terms', 'Key Terms'), ('13-review-questions', 'Review Questions'),
 ('13-conceptual-questions', 'Conceptual Questions'), ('13-practice-exercises', 'Practice Exercises'),
 ('13-problem-set-a', 'Problem Set A'), ('13-problem-set-b', 'Problem Set B'),
 ('13-thought-provokers', 'Thought Provokers'), ('13-labs', 'Labs'),
]
d = {
 'book': BOOK, 'slug': SLUG,
 'title': {'en': 'Chapter Review', 'zh': TITLE},
 'chapter': '', 'chapter_title': '13 Hybrid Multicloud Digital Solutions Development',
 'unit': 'Building Modern End-to-End Solutions to Business and Social Problems',
 'source_url': 'https://openstax.org/books/introduction-computer-science/pages/13-chapter-review',
 'status': 'translated',
 'blocks': [
  {'id': 'title-13-chapter-review', 'tag': 'h2',
   'en': '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">Chapter Review</span></h2>',
   'zh': '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">章节复习</span></h2>',
   'text_en': 'Chapter Review', 'text_zh': TITLE},
  {'id': 'blk-00001', 'tag': 'h2', 'en': '<h2 data-type="title">Chapter Review</h2>',
   'zh': '<h2 data-type="title">章节复习</h2>', 'text_en': 'Chapter Review', 'text_zh': TITLE},
  {'id': 'blk-00002', 'tag': 'ul',
   'en': '<ul>' + ''.join('<li><a href="%s">%s</a></li>' % (h, t) for h, t in en_items) + '</ul>',
   'zh': '<ul>' + ''.join('<li><a href="%s">%s</a></li>' % (h, t) for h, t in items) + '</ul>',
   'text_en': ' '.join(t for _, t in en_items), 'text_zh': ' '.join(t for _, t in items)},
 ]
}
json.dump(d, open('data/books/%s/pages/%s.json' % (BOOK, SLUG), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
json.dump({'title_zh': TITLE, 'blocks': {b['id']: b['zh'] for b in d['blocks']}},
          open('data/translations/%s/%s.json' % (BOOK, SLUG), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('OK %s: %d blocks' % (SLUG, len(d['blocks'])))

# 13-key-terms
slug = '13-key-terms'
D = {
 'def-00001': ('3D 打印（又称增材制造）', '通过增材工艺在计算机控制下逐层铺设材料，设计三维静态物体的过程'),
 'def-00002': ('4D 打印', '通过对 3D 打印所用基础材料进行编程，使物体在制造后能够改变形态或功能'),
 'def-000010': ('可访问性', '解决与残障人士获得等效用户体验相关的歧视性障碍'),
 'def-000020': ('人造人', '加装了生物部件的机器'),
 'def-00003': ('增强现实（AR）', '以虚拟（计算机生成）对象补充真实世界的交互体验，这些对象看起来与真实世界共存于同一空间'),
 'def-000011': ('基础容器镜像', '云服务商提供的容器基础层，用于构建应用'),
 'def-000031': ('仿生机器人学', '专注于设计借鉴自然界普遍原理的机器人，例如从动物与人类智能的演化和发展中汲取经验'),
 'def-000021': ('块存储', '将数据作为块或物理设备（如硬盘驱动器 HDD 或非易失性内存主机控制器接口规范 NVMe）中的物理存储范围进行管理'),
 'def-00005': ('区块链网络', '允许彼此可能并不认识的个人和组织信任并独立验证金融及其他交易记录的对等网络'),
 'def-000012': ('自带云（BYOC）解决方案', '组织允许员工或用户自由选择最适合其任务的云服务商，而非统一限定单一提供商的结构'),
 'def-000052': ('认知机器人学', '致力于创造能够思考、感知、学习、记忆、推理和交互的机器人领域'),
 'def-000032': ('计算服务', '使用户能够获得私有计算环境访问权限的基础设施组件'),
 'def-00004': ('容器管理服务', '将应用及其运行所需的操作系统库封装在一起的方式'),
 'def-000053': ('容器镜像仓库（CR）', '用户可管理其部署到云端环境中各个容器镜像的登记仓库'),
 'def-00006': ('赛博格', '部分部件被机械 replacing 的生物人'),
 'def-000063': ('深度机器学习', '具有许多神经元层的机器学习类型'),
 'def-00007': ('扩展现实（XR；亦称混合现实 [MR]）', '同时涉及真实环境与虚拟环境的现实服务技术'),
 'def-000064': ('文件存储', '以文件形式管理数据的存储服务'),
 'def-00008': ('包容性', '确保不同群体无论所处地域、文化及其他差异特征、习惯或兴趣，都能使用解决方案'),
 'def-00009': ('智能自主网络化超级系统（IANS）', '自主机器构成的智能链条，作为系统协同工作以作出决策并采取行动'),
 'def-000084': ('日志与监控管理', '常见的 Web 与移动云组件，使开发者能够集中管理全部日志数据，并全面掌握应用任意时刻发生的所有事件'),
 'def-000034': ('混搭（mashup）', '组合来自两个 or 更多来源的功能以呈现新服务的基于 Web 的应用'),
 'def-000085': ('混合现实（MR；亦称扩展现实 [XR]）', '同时涉及真实环境与虚拟环境的现实服务技术'),
 'def-00010': ('移动机器人', '能够从一个位置自主导航到另一位置的机器人'),
 'def-000045': ('多云解决方案', '将若干不同计算环境互联成网格，以形成灵活的工作环境'),
 'def-00011': ('纳米技术', '聚焦分子层面的物质，制造尺寸约为 1 至 100 纳米、具有全新组织方式、属性与性能的结构和器件'),
 'def-00012': ('神经信息学', '研究如何构建能够模拟人脑基本功能的计算机'),
 'def-00013': ('神经形态计算', '依赖模仿人脑神经元工作方式的硬件架构'),
 'def-000095': ('NoSQL 数据库', '数据之间关系不受严格管理的数据库管理服务，常采用键值对形式'),
 'def-000105': ('对象存储（亦称 blob 存储）', '以二进制大对象（blob）形式管理数据，每个 blob 可表示任意数据格式'),
 'def-00014': ('量子计算机', '基于量子力学定律与原理执行计算的机器'),
 'def-000115': ('关系数据库服务（RDS）', '严格管理数据间关系的数据库管理服务，通常基于预定义数据模式；是最常见的数据库类型，包括 Oracle DB、MySQL 和 PostgreSQL'),
 'def-00016': ('机械臂', '在固定位置运行以抓取和移动物品的物理工具'),
 'def-00015': ('机器人学', '聚焦机器人及其控制、感知监测与相关信息处理计算机的设计、开发、运行与使用的科学'),
 'def-000125': ('密钥与配置管理', '安全地存储和管理敏感信息，同时支持应用在云端不同环境中扩展与部署'),
 'def-000096': ('浅层机器学习', '神经元层数较少的机器学习类型'),
 'def-000136': ('软件开发工具包（SDK）', '用于访问读写与存储数据所需存储能力的工具集'),
 'def-000146': ('竞价/非紧急计算服务', '使用户能够完成任务，同时允许云服务商在时间合适且成本划算时非紧急地运行任务，从而保持低成本'),
 'def-000156': ('存储访问点', '云架构中的关键组件，通过保障低延迟使用户能够消费数据'),
 'def-000166': ('存储服务', '云服务商提供的基础设施组件，使用户与应用能够读取、写入和访问存储'),
 'def-000106': ('远程命令（telecommand）', '通过网络发送命令以控制设备或传感器的一类物联网网络流量'),
 'def-000116': ('遥测（telemetry）', '汇聚传感器与设备生成的数据并发送至服务器的一类物联网网络流量'),
 'def-00017': ('虚拟计算服务', '使用户请求环境执行任务，任务完成后关闭以将资源释放回云服务商'),
 'def-00018': ('虚拟函数与无服务器计算服务', '在计算环境中运行的应用，以函数形式执行，并在任务完成后关闭'),
 'def-000126': ('虚拟现实（VR）', '将用户沉浸于计算机生成的交互式三维环境中的模拟体验'),
}
D['def-00006'] = ('赛博格', '部分身体部件由机械替代的生物人')
D['def-000034'] = ('混搭（mashup）', '组合来自两个或更多来源的功能以呈现新服务的基于 Web 的应用')
Z = {}
Z.update(hmap(slug, {'Key Terms': '关键术语'}))
for bid, (term, desc) in D.items():
    Z[bid] = '<dl id="%s">\n  <dt>%s</dt>\n  <dd>%s</dd></dl>' % (bid, term, desc)
run2(slug, '关键术语', Z)

# 13-summary
slug = '13-summary'
Z = {}
Z.update(hmap(slug, {'Summary': '小结'}))
Z.update(listmap_full(slug, {
 'list-00003': [
  '混合云解决方案允许本地系统与云服务共存并统一管理，使企业无需将所有资源和数据迁上云即可完成基础设施转型。该方案让企业将部分基础设施和数据保留在本地，同时享受云计算提供的可扩展性。',
  '多云解决方案使企业能够同时连接并探索多个云服务商，从而灵活选择每家云平台上最合适的服务，并仅在基础设施中使用最具成本效益的组件。',
  '云混搭（cloud mashup）的 Web 应用架构允许企业在自身应用中组合来自多个云服务商的不同组件。',
  '未来的云应用致力于在移动与网络边缘部署和管理应用，以最大化性能并降低延迟。这一进展将成为提升物联网及其他实时数据采集服务用户体验的重要阶梯。',
 ],
 'list-00007': [
  '基础设施即服务（IaaS）提供按用量付费的定价模式，使用户能够通过虚拟方式管理应用的数据与服务器，从而利用云服务器。',
  '存储服务提供弹性存储能力，使用户与应用能够按需读写和访问。可能需要存储访问的常见组件包括分析数据、日志信息、应用数据、图像和视频。所有云服务商普遍提供的三种存储服务类型为文件存储、对象存储和块存储。',
  '计算服务为用户提供私有计算环境，以开发或运行本地环境无法执行的任务。常见计算服务包括虚拟计算服务、竞价/非紧急计算服务以及虚拟函数与无服务器计算服务。',
  '内容分发网络（CDN）是遍布全球的服务器与网络基础设施，使世界任何地点都能快速访问该网络。常见的 Web 与移动云组件还包括密钥与配置管理、日志与监控管理。',
  '容器技术将应用及其运行所需的操作系统库封装在一起。借助容器，开发者无需再担心应用开发环境与运行环境之间的不匹配。',
  'Kubernetes（K8S）服务是最受欢迎的容器编排系统。K8S 环境是运行混合云环境的关键系统之一，用户可在其中同时运行本地与云端的应用。',
  '数据管理系统是应用的核心。然而，面对规模过大且复杂的数据，数据库管理通常十分困难。为此，大多数云服务商提供多种托管数据库服务。',
 ],
 'list-00011': [
  '平台即服务（PaaS）适用于既需要 IaaS 功能、又需要用于开发、测试和发布应用的平台的组织。',
  '物联网网络流量大致分为遥测（telemetry）与远程命令（telecommand）两类。遥测汇聚传感器与设备生成的数据并发送至服务器；远程命令则通过网络发送命令以控制设备或传感器。为满足物联网需求，人们开发了 MQTT、AMQP、CoAP、XMPP 和 STOMP 等应用层协议，因为 HTTP 等应用层协议并不适合物联网的遥测与远程命令应用。',
  '大型云厂商提供的物联网服务既包括神经元层数较少的浅层机器学习，也包括神经元层数较多的深度机器学习。大数据分析对组织决策过程至关重要，且需要浅层机器学习服务。大数据分析工具包括 Hadoop 或 Spark 技术栈，它们是包含算法与函数的机器学习库，用于开发机器学习模型与工具。',
  '对于深度学习，云厂商以编程框架的形式提供服务，帮助使用可微编程实现深度学习应用。',
  '区块链使用分布式账本系统将数据和交易存储在开源数据库中。借助区块链 2.0，开发者获得了可编程交易机制，交易可由一个或一组条件触发修改。区块链采用开源框架，使多方无需可信中央权威即可安全、透明地执行交易并共享数据。',
  '虚拟现实（VR）使用户沉浸于计算机生成的交互式三维环境；增强现实（AR）则以虚拟（计算机生成）对象补充真实世界，使其看起来与真实世界共存于同一空间。VR 与 AR 的关键区别在于：VR 旨在让用户沉浸于虚拟环境，而 AR 将虚拟元素引入真实世界。',
  '微软 Azure 提供多种与扩展现实应用相关的 PaaS 服务，包括可用于存储三维模型的 Azure 存储服务、Azure 远程渲染（ARR）、Azure 对象锚点（AOA）、Azure 空间锚点（ASA）、Azure（认知）语音服务与 Azure（认知）视觉服务。Google 以及 Amazon 等其他厂商也提供类似服务。',
  '3D 打印正式名称为增材制造，通过增材工艺在计算机控制下逐层铺设材料，设计三维静态物体。如今多家云厂商已将 3D 打印技术搬上云端。4D 打印进一步增加了对 3D 打印所用基础材料进行编程的能力，所制造物体具备动态特性，可在制造后改变形态或功能。这些物体可组装、拆解并重新组装，形成所需形状与多功能性的宏观尺度物体。',
  '大型云平台以 PaaS 形式提供多种应用开发支持能力，可改善云应用的管理与运维，包括集成管理、身份与安全管理、应用生命周期管理、监控以及管理与治理。',
 ],
 'list-00008': [
  '由高度互联 AI 构成的智能自主网络化超级系统（IANS），正成为链式计算的下一项重大发展：自主机器组成的智能链条作为一个系统协同决策并采取行动。',
  '元宇宙具有持续性，其由三维渲染虚拟元素与空间构成的集体网络遍布全球，并且是共享的，可供海量用户同时访问。',
  '三维混合现实技术拥有促进社稷福祉的无限潜在应用，例如当快速移动的物体朝视障人士方向接近时发出提醒的技术。',
  '随着支持元宇宙的标准与指南不断更新，可用性、可访问性、包容性以及人机交互（HCI）都是重要议题。',
  '超级社会应用在某些机械性活动中替代人类，使人类得以专注于机器无法代劳的活动。',
  '神经信息学致力于构建能够模拟大脑功能的计算机，以处理模糊性与不确定性。',
  '认知机器人学旨在让机器人替代人类进入危险环境与制造流程，或在认知上仿似人类，从而承担对人类有危害的工作。',
  '量子计算机能够遵循量子力学定律执行计算。',
  '智能自主网络化系统（IANS）有望利用纳米技术、机器人学与超级计算等超级社会能力，但人工通用智能的限制使其实际应用仍面临困难。',
 ],
}))
run2(slug, '小结', Z)

# 13-review-questions
slug = '13-review-questions'
Z = {}
Z.update(hmap(slug, {'Review Questions': '复习题'}))
stems = [
 '当组织需要存储敏感信息和/或作为数据同步的中央存储库时，通常会选择哪种解决方案？',
 '哪些云资源由第三方提供，是支持多租户的 fully 托管服务？',
 '在混合云网络中，组织通常使用什么方式进行通信？',
 '哪种云解决方案允许开发者从公开来源选取并组合不同信息，创建自己的应用？',
 '哪种云服务允许组织的员工或用户自由选择最适合其任务的云服务商，而非统一采用单一提供商？',
 '哪种存储服务将数据作为二进制大对象（blob）进行管理？',
 '云计算的哪项基础设施组件使用户能够获得私有计算环境？',
 '哪项云计算组件可在全球范围内加速 Web 与移动工作负载？',
 '云计算中的哪项创新解决了应用开发环境与应用运行环境之间的环境不匹配问题？',
 '哪项服务允许在键值对（key/value pair）下管理数据？',
 '什么是远程命令（telecommand）？',
 '大数据分析需要哪种机器学习类型？',
 '哪项特性确保智能合约免受篡改和未授权修改？',
 '哪种现实技术能将用户沉浸于计算机生成的交互式三维环境中？',
 '4D 打印如何增强 3D 打印？',
 '哪项 PaaS 服务可支持组织的项目管理需求？',
 '哪项技术最有望取代当今的 Web 技术？',
 '哪项技术能够将图像与数据全息叠加到真实生活情境之上？',
 '哪个概念聚焦于设计有效、高效且令人满意的产品？',
 '哪类机器人学利用自然界发现的原理作为设计机器人的方法？',
 '哪个领域致力于构建能够模拟人脑基本功能的计算机？',
 '自动化网络环境与自主网络环境有何不同？',
]
stems[1] = '哪些云资源由第三方提供，是支持多租户的完全托管服务？'
Z.update(qpage if False else {})
# write stems into question-stem divs
bm = __import__('s057_core').block_map(slug)
stem_ids = [b['id'] for b in bm.values() if b['id'].startswith('blk-') and b['id'] != 'blk-00001' and b['tag'] == 'div']
assert len(stem_ids) == len(stems), (len(stem_ids), len(stems))
for bid, zh in zip(stem_ids, stems):
    Z[bid] = '<div data-type="question-stem">%s</div>' % zh
ol_zh = {
 'blk-00005': ['公有云', '混合云', '私有云', '混搭云'],
 'blk-00009': ['公有云', '混合云', '私有云', '混搭云'],
 'blk-00013': ['冷数据备份', '应用程序接口（API）', '本地系统', '集中控制工具'],
 'blk-00017': ['公有云', '混合云', '多云', '混搭云'],
 'blk-00021': ['自带云解决方案（BYOCS）', '混合云', '私有云', '公有云'],
 'blk-00025': ['文件存储', '对象存储', '应用存储', '块存储'],
 'blk-00029': ['计算服务', '文件存储', '软件开发', '存储服务'],
 'blk-00033': ['存储服务', '计算服务', '内容分发网络', '应用存储'],
 'blk-00037': ['对象存储', '容器管理服务', '内容分发网络', '计算服务'],
 'blk-00041': ['内容分发网络', '关系数据库服务', '容器管理服务', 'NoSQL 数据库服务'],
 'blk-00045': [
  '5G 的一项特性，可产生更高射频从而实现更快的数据传输',
  '通过网络发送命令以控制设备或传感器的一类物联网网络流量',
  '5G 的一项特性，使同一地理区域内可同时使用多个物联网设备',
  '汇聚传感器与设备生成的数据并发送至服务器的一类物联网网络流量',
 ],
 'blk-00049': ['浅层机器学习', '远程命令', '遥测', '深度机器学习'],
 'blk-00053': ['深度机器学习', '物联网', '机器学习工具包', '密码学'],
 'blk-00057': ['增强现实（AR）', '虚拟现实（VR）', '扩展现实（XR）', '混合现实（MR）'],
 'blk-00061': [
  '4D 打印在 3D 打印的浅层机器学习之上增加了深度机器学习。',
  '4D 打印在 3D 打印的二维特性之上增加了三维能力。',
  '4D 打印增加了对 3D 打印所用基础材料进行编程的能力。',
  '4D 打印增加了同时使用遥测与远程命令增强 3D 打印的能力。',
 ],
 'blk-00065': ['集成管理', '应用生命周期管理', '监控', '管理与治理'],
 'blk-00069': ['量子计算', '扩展现实（XR）', '区块链 4.0', '元宇宙'],
 'blk-00073': ['神经信息学', '扩展现实（XR）', '量子计算', '虚拟现实（VR）'],
 'blk-00077': ['包容性', '认知计算', '可用性', '可访问性'],
 'blk-00081': ['认知机器人学', '软件机器人学', '仿生机器人学', '操作型机器人学'],
 'blk-00085': ['神经信息学', '仿生机器人学', '机械臂', '纳米技术'],
 'blk-00089': ['它利用人工通用智能（AGI）。', '它往往是可预测的。', '它利用边缘计算。', '它往往是不可预测的。'],
}
Z.update(olmap(slug, ol_zh))
run2(slug, '复习题', Z)

# Short question pages
qpage('13-conceptual-questions', '概念题', '概念题', [
 '解释公有云与私有云的区别。',
 '组织如何作出云部署决策？',
 '设计既能实现系统间便捷通信又能最大化机会成本的 API 系统时，开发者应考虑哪些因素？',
 '多云解决方案与混合云解决方案有何区别？',
 '云混搭有哪些缺点？',
 '在移动或网络边缘运行工作负载意味着什么？',
 '解释文件存储、对象存储与块存储的区别。',
 '竞价/非紧急计算服务与虚拟计算服务有何区别？',
 '解释内容分发网络的工作机制。',
 '什么是 Kubernetes（K8S）服务，它如何使用户受益？',
 '描述关系数据库服务，并给出至少两个此类数据库的例子。',
 '解释浅层机器学习与深度机器学习的区别。',
 '区块链 2.0 能够实现什么？',
 '解释虚拟现实（VR）、增强现实（AR）与扩展现实（XR）之间的区别。',
 '4D 打印能完成哪些 3D 打印无法实现的事情？',
 '列举至少两项大型云平台以 PaaS 服务形式提供的应用开发支持能力，并说明这些服务为何重要。',
 '元宇宙的两个特征是什么？',
 '给出至少两个 XR 技术应用于医疗领域的例子。',
 '在人机交互指南下，可用的系统必须理解人类的各种角色。这些角色是什么？',
 '什么是纳米技术，它如何让 Web 用户受益？',
 '什么是神经形态计算？',
])

qpage('13-practice-exercises', '练习题', '练习题', [
 '你受命为所在组织开发云架构。需要为数千名并发客户部署和管理组织的应用，并存储敏感数据。哪种云架构能满足组织的需求？',
 '随着组织发展，你需要更新云架构。组织需要灵活的工作环境，兼具具竞争力的价格、稳健的安全性、自动化与可扩展性。此时哪种云架构能满足需求？',
 '你的组织近期发生系统故障，导致停机并造成超过一百万美元的损失。为防止再次发生，你建议组织采用多云解决方案。为何提出这一建议？',
 '为说服组织实施多云解决方案，你解释其优势之一是稳健的安全性。为何稳健安全性是多云解决方案的优势？',
 '你需要能快速直接访问文件、并能追踪和管理数据变更的存储服务。哪种存储服务最符合需求，它如何管理数据？',
 '如果预算有限且任务时间安排较为灵活，你可能会使用哪种计算服务，为什么？',
 '组织使用 Web 与移动应用服务所解决的最关键问题之一是什么？',
 '你的同事想构建一个应用，你建议使用容器管理服务。接下来有哪些步骤？',
 '你的同事想实施云解决方案，但担心其业务处理的大型数据库需要快速写入和采集数据。你会就云解决方案给出什么建议？',
 '<div data-type="question-stem"><p>根据以下教程之一实现并记录解决方案，把你的智能手机变成物联网设备：</p>\n<ul>\n<li><a href="https://openstax.org/r/76AzureSamples" rel="noopener nofollow" target="_blank" aria-label="前往 iOS 平台 Azure IoT 示例">iOS 平台 Azure IoT 示例</a></li>\n<li><a href="https://openstax.org/r/76IoTPhone" rel="noopener nofollow" target="_blank" aria-label="前往将智能手机变为物联网设备">将智能手机变为物联网设备</a></li>\n</ul></div>',
 '<div data-type="question-stem">Unity Barracuda 是面向 Unity 的轻量级跨平台神经网络推理库，可在 GPU 和 CPU 上运行神经网络。请按照<a href="https://openstax.org/r/76Barracuda" rel="noopener nofollow" target="_blank" aria-label="前往 Barracuda 安装说明">Barracuda 安装说明</a>操作，阅读<a href="https://openstax.org/r/76Documentation" rel="noopener nofollow" target="_blank" aria-label="前往文档">文档</a>与<a href="https://openstax.org/r/76StarterKit" rel="noopener nofollow" target="_blank" aria-label="前往入门套件文档">入门套件文档</a>。获取 <a href="https://openstax.org/r/76BlazeFace" rel="noopener nofollow" target="_blank" aria-label="前往 BlazeFaceBarracuda 项目">BlazeFaceBarracuda 项目</a>并运行部署。</div>',
 '你聘请了一名开发者制作电子游戏。请绘制一份流程图，说明你期望该游戏具备的功能，并标注哪些功能应采用 VR、AR 和/或 XR。',
 '在互联网上开展调研，记录 XR／元宇宙在医疗以外行业中的应用。',
 '在互联网上开展调研，记录当前可用于支持元宇宙六大关键层（基础设施、访问/接口、虚拟化工具、虚拟世界、经济基础设施与体验）的厂商解决方案。',
 '调研并记录纳米机器人的可行性。',
])

qpage('13-problem-set-a', '习题集 A', '习题集 A', [
 '你的组织实施了混合云网络，但不同平台之间出现通信问题。作为组织的技术经理，你将如何解决？',
 '你的组织依赖私有本地云管理应用与数据。但随着组织发展，该系统维护成本高昂，已不再具备成本效益。组织需要更便宜的选择，同时提供具备稳健安全性的灵活工作环境。你将如何解决？',
 '组织大多数员工远程办公。因此，你建议采用自带云（BYOC）解决方案。你为何推荐这一方案？',
 '按照<a href="https://openstax.org/r/76AmazonS3" rel="noopener nofollow" target="_blank" aria-label="前往本教程">本教程</a>，在 Linux、MacOS 或 Windows（任选其一）上将 Amazon S3 存储桶挂载为驱动器，使该驱动器上存储的文件可在云端共享。',
 '<div data-type="question-stem"><p>在 Microsoft Azure 上启动你自己的 Linux 数据科学虚拟机中的 Jupyter，或运行以下教程容器来执行这些笔记本：</p>\n<pre class="shell" data-lang="shell">docker run -it -p 8888:8888 dbgannon/tutorial\n</pre>\n<p>如有需要，你可能需要使用 Spark 集群，此时可使用 Microsoft Azure HDInsight。</p>\n<ul>\n<li>使用 Azure ML 熟悉机器学习；执行并记录以下练习：<a href="https://openstax.org/r/76AxureML" rel="noopener nofollow" target="_blank" aria-label="前往 Azure ML 示例">Azure ML 示例</a>，它使用 Azure ML 将文档分类器构建为 Web 服务。下载<a href="https://openstax.org/r/76Notebook" rel="noopener nofollow" target="_blank" aria-label="前往笔记本文件">笔记本文件</a>。</li>\n<li>使用 TensorFlow 熟悉深度学习；执行并记录以下练习：<a href="https://openstax.org/r/76Tensorflow" rel="noopener nofollow" target="_blank" aria-label="前往 tensorflow">tensorflow</a>，它演示利用 TensorFlow 构建一个非常简单的逻辑回归分析器，用于研究生录取的简单预测。下载<a href="https://openstax.org/r/76NotebookFile" rel="noopener nofollow" target="_blank" aria-label="前往笔记本文件">笔记本文件</a>。</li>\n</ul></div>',
 '安装 <a href="https://openstax.org/r/76RosMedic" rel="noopener nofollow" target="_blank" aria-label="前往 ROS Melodic">ROS Melodic</a> 及其配套开发环境，并尝试所提供的<a href="https://openstax.org/r/76RosMedTutor" rel="noopener nofollow" target="_blank" aria-label="前往部分教程">教程</a>。',
 '安装 <a href="https://openstax.org/r/76Coppelia" rel="noopener nofollow" target="_blank" aria-label="前往 CoppeliaSim 机器人仿真器集成开发环境">CoppeliaSim 机器人仿真器集成开发环境</a>，并尝试所提供的教程，以了解如何将其与 ROS 结合使用。',
])

qpage('13-problem-set-b', '习题集 B', '习题集 B', [
 '你经营一家小企业并决定扩展业务。为支持扩张，你需要一种云解决方案，既能保持客户数据私密，又能让客户访问多个应用。由于预算有限，该方案必须具有竞争力的价格，并希望有备选供应商以避免系统停机。描述你将实施的云解决方案，并说明选择该方案的原因。',
 '随着业务扩张，你希望为员工在安排工作流程上提供更多灵活性，希望这能让你的企业对应聘的高素质人才更具吸引力。解释如何利用 BYOC 解决方案使工作方式更有吸引力，进而吸引员工加入。',
 '你是大学网站的新闻总监，希望向学生提供校内新闻，以及天气更新和本地、全国新闻。云混搭如何帮助你实现这一目标？',
 '使用<a href="https://openstax.org/r/76Linux" rel="noopener nofollow" target="_blank" aria-label="前往 Linux 教程">Linux 教程</a>、<a href="https://openstax.org/r/76MacOS" rel="noopener nofollow" target="_blank" aria-label="前往 MacOS 教程">MacOS 教程</a>或<a href="https://openstax.org/r/76Windows" rel="noopener nofollow" target="_blank" aria-label="前往 Windows 教程">Windows 教程</a>（任选其一）挂载 Microsoft Azure 文件共享。',
 '访问各大云门户（Amazon AWS、Google GCP、IBM Cloud 和 Microsoft Azure），在每个云上创建基础虚拟机。创建后请删除虚拟机实例，除非近期还会使用（此时请务必停机以限制云资源消耗）。按照<a href="https://openstax.org/r/76BasicVMs" rel="noopener nofollow" target="_blank" aria-label="前往本教程">本教程</a>在 Microsoft Azure 上构建并部署一个简单的 Web 应用。',
 '<div data-type="question-stem"><p>本题需要使用<a href="https://openstax.org/r/76Medium" rel="noopener nofollow" target="_blank" aria-label="前往本教程">本教程</a>。</p>\n<p>该应用是一个类似赌场的方案：用户可对 1 至 10 之间的数字下注，猜中即可在累计 100 次下注后分得所有质押以太币的一部分。</p>\n<ol style="list-style-type:upper-alpha">\n<li>按照教程在以太坊中创建并部署该 DApp（目前暂不在云端）。</li>\n<li>查阅并总结各大云上可用的区块链服务与教程：\n<ul>\n<li><a href="https://openstax.org/r/76AzureCloud" rel="noopener nofollow" target="_blank" aria-label="前往 Microsoft Azure Cloud 上的区块链">Microsoft Azure Cloud 上的区块链</a>（注：微软现已与 Consensys 合作，作为区块链云服务的主要技术伙伴）；注册<a href="https://openstax.org/r/76FreeAccount" rel="noopener nofollow" target="_blank" aria-label="前往免费账户">免费账户</a>并参考<a href="https://openstax.org/r/76Consensys" rel="noopener nofollow" target="_blank" aria-label="前往教程">教程</a></li>\n<li><a href="https://openstax.org/r/76BlockchainAWS" rel="noopener nofollow" target="_blank" aria-label="前往 AWS 上的区块链">AWS 上的区块链</a>及<a href="https://openstax.org/r/76AWSTutor" rel="noopener nofollow" target="_blank" aria-label="前往教程">教程</a></li>\n<li><a href="https://openstax.org/r/76IBMCloud" rel="noopener nofollow" target="_blank" aria-label="前往 IBM Cloud Platform 上的区块链">IBM Cloud Platform 上的区块链</a>及<a href="https://openstax.org/r/76IBMTutor" rel="noopener nofollow" target="_blank" aria-label="前往教程">教程</a></li>\n<li><a href="https://openstax.org/r/76Oracle" rel="noopener nofollow" target="_blank" aria-label="前往 Oracle Cloud 上的区块链">Oracle Cloud 上的区块链</a>及<a href="https://openstax.org/r/76OracleTutor" rel="noopener nofollow" target="_blank" aria-label="前往教程">教程</a></li>\n<li><a href="https://openstax.org/r/76GoogleBlockCh" rel="noopener nofollow" target="_blank" aria-label="前往 Google Cloud 上的区块链">Google Cloud 上的区块链</a></li>\n</ul></li>\n</ol>\n<p>实现/移植 A 部分创建的教程应用，使其能在上述某个大型云平台上运行。</p></div>',
 '安装 <a href="https://openstax.org/r/76SciKit" rel="noopener nofollow" target="_blank" aria-label="前往 scikit-learn">scikit-learn</a> 并探索机器学习。列举至少三种机器学习可帮助你学习并通过本课程的方式。',
 '按照 <a href="https://openstax.org/r/76ROSTutor" rel="noopener nofollow" target="_blank" aria-label="前往 ROS 教程">ROS 教程</a>以及综合用户手册中 <a href="https://openstax.org/r/76CoppSimTutor" rel="noopener nofollow" target="_blank" aria-label="前往 CoppeliaSim 附加教程">CoppeliaSim 的附加教程</a>进行操作。',
 '按照<a href="https://openstax.org/r/76FrankaSim" rel="noopener nofollow" target="_blank" aria-label="前往这些说明">这些说明</a>体验 Franka 仿真器。',
])

qpage('13-thought-provokers', '思考题', '思考题', [
 '本章开头我们提到，TechWorks 的组织者在决定系统架构时提出了以下问题：如何管理预算以使应用得到有效部署与维护？如果应用每天需要处理大量客户数据且预计快速增长怎么办？部署单一云或本地环境基础设施是否足以支撑当前与未来？如何应对数据泄露与系统维护？最终，TechWorks 选择最佳的多云架构，将职责划分到不同云系统：应用通信、客户服务、访问控制与资源管理。你认为 TechWorks 的云解决方案选择是最优的吗？如果你为 TechWorks 提供建议，你会有哪些不同做法，为什么？',
 '描述 TechWorks 如何利用大型云 IaaS 服务创造能够带来营收的产品。给出具体示例，并解释这家初创公司如何为其客户扩展业务。',
 '描述 TechWorks 如何利用大型云 PaaS 服务创造能够带来营收的产品。给出具体示例，并解释这家初创公司如何扩展业务。',
 '假设你在一所职业/技术学校教授木工。你会如何将 XR 应用融入教学工具？列举至少三种使用 XR 应用帮助学生学习木工技能的方式。',
 '你正在使用仿生机器人学设计机器人，帮助行动不便者完成浇水、除草等园艺任务。请发挥创意，讨论两种你将作为该园艺机器人设计原则指导的动物习性。',
 '要发展功能完备的超级社会，需要更深入地理解驱动人类推理与规划的因素。请至少提出三条建议，说明如何获得这种理解，以及如何将其应用于人工智能。',
])

qpage('13-labs', '实验', '实验', [])
