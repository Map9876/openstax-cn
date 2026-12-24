# -*- coding: utf-8 -*-
import sys, re
sys.path.insert(0, 'tools/translations')
from s057_core import run2, hmap, figmap3, pmap_full, block_map

slug = '12-introduction'
Z = {}
Z.update(hmap(slug, {'Introduction': '导言', 'Chapter Outline': '章节大纲'}))
Z.update(figmap3(slug, {
 'fig-00001': '云原生开发与优化对于更安全、更快速、持续地交付软件应用至关重要（图片来源：修改自 James Cridland / Flickr 的“Cloud”，CC BY 2.0）',
}, {
 'fig-00001': '一栋带有“CLOUD”标识的建筑物的照片。',
}))
Z.update(pmap_full(slug, {
 'para-00001': '如今，组织面临更大压力，需要留住依赖更新或新业务能力的客户。这要求组织更安全、更快速、持续地交付软件应用。要使现有应用适配或利用<span data-type="term" class="no-emphasis" id="term-00001" group-by="c">云原生应用</span>开发构建新应用，与传统本地基础设施相比，组织必须遵循一套不同的架构约束，以充分利用云基础设施。',
 'para-00002': '重点应放在如何优化这些应用，以利用云平台提供的能力。云原生开发有四项关键原则，有助于面向云设计应用。第一，应用应采用微服务架构，将软件拆分为小型组件或服务。第二，必须采用<span data-type="term" class="no-emphasis" id="term-00002" group-by="c">容器化</span>来封装微服务并将其隔离，以便开发和部署。这不仅加快开发速度，也使隔离的容器能够快速从一个部署环境迁移到另一个部署环境。<span data-type="term" class="no-emphasis" id="term-00003" group-by="D">Docker</span>等容器化平台（用于部署和运行容器化应用的开源平台）以及<span data-type="term" class="no-emphasis" id="term-00004" group-by="c">容器</span>编排系统（如<span data-type="term" class="no-emphasis" id="term-00005" group-by="K">Kubernetes</span>）在实现这一点上发挥着关键作用。第三，微服务也更容易通过<span data-type="term" class="no-emphasis" id="term-00006" group-by="c">持续集成</span>与<span data-type="term" class="no-emphasis" id="term-00007" group-by="c">持续交付</span>进行管理。这有助于自动开发并扩缩部署高韧性、易管理、可观测的云原生应用。第四，<span data-type="term" class="no-emphasis" id="term-00008" group-by="D">DevOps</span>借助持续交付实践促进云原生应用的协作开发，缩短应用开发与部署生命周期。DevOps 使开发团队能够更快地适应不断变化的用户需求，同时提升业务敏捷性。',
}))
outline = [
 ('12-1', '云原生应用导论'),
 ('12-2', '基于云与云原生应用的部署技术'),
 ('12-3', '云原生应用的 PaaS 与 FaaS 部署示例'),
]
z = block_map(slug)['blk-00003']['en']
for num, title in outline:
    z = re.sub(r'aria-label="Go to Section %s [^"]+"' % re.escape(num),
               'aria-label="前往第 %s 节 %s"' % (num, title), z, count=1)
    z = re.sub(r'(href="%s-[^"]+"[\s\S]*?<span data-type="" itemprop="" class="os-text">)[^<]*(</span>)' % re.escape(num),
               lambda m: m.group(1) + title + m.group(2), z, count=1)
Z['blk-00003'] = z
run2(slug, '导言', Z)
