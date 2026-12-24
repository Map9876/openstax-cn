# -*- coding: utf-8 -*-
import sys, re
sys.path.insert(0, 'tools/translations')
from s057_core import run2, hmap, figmap3, pmap_full, block_map

slug = '13-introduction'
Z = {}
Z.update(hmap(slug, {'Introduction': '导言', 'Chapter Outline': '章节大纲'}))
Z.update(figmap3(slug, {
 'fig-00001': '业务需求决定云实现与部署策略，形成基于所选应用工作负载、架构模式与技术的互联系统（图片来源：修改自 Romain Guy / Flickr 的“Cityscape”，公有领域）',
}, {
 'fig-00001': '水畔城市天际线照片，中央为云朵图案，光芒向照片边缘发散。',
}))
Z.update(pmap_full(slug, {
 'para-00001': '通过组合不同云系统，或将云节点与专用网络相连，企业可以构建解决方案架构，充分享受云的全部优势，并使应用具备可扩展性而不受单一云供应商束缚，同时保障可靠性与整体稳健性。',
 'para-00002': 'TechWorks 是一家初创公司，致力于将创新技术作为其可复制商业模式与增长推动力。其愿景是开发下一代安全的、面向超社会的智能自主解决方案。为实现这一目标，TechWorks 需要一套既契合自身目标又控制在预算内的解决方案架构。',
 'para-00003': '公司面临选择：自行搭建并维护本地计算环境，还是使用第三方云服务。搭建本地环境需要在基础设施建设与维护上投入大量初始资金。该选项虽然为开发、扩缩和监控应用提供了完全控制权，但对 TechWorks 而言成本过高。',
 'para-00004': '因此，TechWorks 选择第三方云系统来部署和维护其应用。借助云架构，TechWorks 无需高额前期投入即可获得存储、网络与计算等虚拟化能力。这种做法有助于节省开发成本，同时保持灵活性与可扩展性。',
 'para-00005': '然而，基于云的解决方案也存在取舍，例如对提供商基础设施的访问与控制受限，这可能引入漏洞与依赖。TechWorks 需要回答几个关键问题：如何管理预算以确保应用的有效部署与维护？如何应对客户数据流量的快速增长？面对数据泄露与系统维护应采取什么策略？',
 'para-00006': '在云计算被广泛采用之前，三星、IBM 等许多大型企业依赖庞大的物理基础设施，包括多个自建数据中心。云技术的出现改变了这一格局，实现了资源虚拟化，为企业转向云环境或采用云与物理服务器相结合的混合模式创造了机会。',
 'para-00007': '对于无法负担昂贵本地 IT 基础设施的新兴科技企业而言，完全依赖云资源是一种常见策略。选择设计良好的云架构，对于长期节约成本、保持灵活性、可扩展性与敏捷性至关重要。此外，安全的云架构还有助于缓解潜在的网络威胁。',
 'para-00008': '例如，开发、服务与部署全部依赖单一云基础设施，会使公司在发生数据泄露时面临重大风险。TechWorks 决定采用多云架构，将应用通信、客户服务、访问控制与资源管理分散到不同云系统上。这种做法提升了安全性，并降低了对单一提供商的依赖。',
}))
outline = [
 ('13.1', '混合多云解决方案与云混搭'),
 ('13.2', '大型云 IaaS 主流能力'),
 ('13.3', '大型云 PaaS 主流能力'),
 ('13.4', '迈向智能自主网络化超级系统'),
]
z = block_map(slug)['blk-00003']['en']
for num, title in outline:
    z = re.sub(r'aria-label="Go to Section %s [^"]+"' % re.escape(num),
               lambda m: 'aria-label="前往第 %s 节 %s"' % (num, title), z, count=1)
    z = re.sub(r'(href="%s-[^"]+"[\s\S]*?<span data-type="" itemprop="" class="os-text">)[^<]*(</span>)' % re.escape(num),
               lambda m: m.group(1) + title + m.group(2), z, count=1)
Z['blk-00003'] = z
run2(slug, '导言', Z)
# outline titles restored after finish_one's aria-label normalization
from s047_core import save2
from s057_core import block_map as _bm
z2 = _bm(slug)['blk-00003']['zh']
vals = iter(t for _, t in outline)
z2 = re.sub(r'(<span data-type="" itemprop="" class="os-text">)[^<]*(</span>)',
            lambda m: m.group(1) + next(vals) + m.group(2), z2)
for num, title in outline:
    z2 = re.sub(r'aria-label="前往第 %s 节"' % re.escape(num),
               lambda m: 'aria-label="前往第 %s 节 %s"' % (num, title), z2, count=1)
b = _bm(slug)['blk-00003']['zh']
d = __import__('json').load(open('data/books/introduction-computer-science/pages/13-introduction.json', encoding='utf-8'))
for blk in d['blocks']:
    if blk['id'] == 'blk-00003': blk['zh'] = z2; blk['text_zh'] = __import__('re').sub(r'\s+', ' ', __import__('re').sub(r'<[^>]+>', ' ', z2)).strip()
__import__('json').dump(d, open('data/books/introduction-computer-science/pages/13-introduction.json','w',encoding='utf-8'), ensure_ascii=False, indent=2)
tr = __import__('json').load(open('data/translations/introduction-computer-science/13-introduction.json', encoding='utf-8'))
tr['blocks']['blk-00003'] = z2
__import__('json').dump(tr, open('data/translations/introduction-computer-science/13-introduction.json','w',encoding='utf-8'), ensure_ascii=False, indent=2)

