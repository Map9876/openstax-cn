# -*- coding: utf-8 -*-
import sys, re
sys.path.insert(0, 'tools/translations')
from s057_core import run2, hmap, figmap3, pmap_full, block_map

slug = '11-introduction'
Z = {}
Z.update(hmap(slug, {'Introduction': '导言', 'Chapter Outline': '章节大纲'}))
Z.update(figmap3(slug, {
 'fig-00001': '在面向多个系统应用的 Web 应用开发中，构建响应式设计需要多种角色协同参与（图片来源：修改自“190827-F-ND912-035”，作者 Tech. Sgt. R. J. Biermann / Lt. Col. Wilson / 美国空军，公有领域）',
}, {
 'fig-00001': '一名用户正在使用计算机的照片。',
}))
Z.update(pmap_full(slug, {
 'para-00001': 'TechWorks 今年正为一条新产品线开发多个 Web 应用。其中一个应用是 AI 图像生成网站兼图像拍卖平台。公司请来一位外部顾问，顾问判定混合式 Web 2.0/3.0 架构最适合这一方案。然而，负责实施工作的工程团队需要积累 Web 3.0 技术经验。因此，顾问建议 TechWorks 挑选一款流行的内部桌面待办事项管理应用，将其重构为基于 Web 2.0/3.0 混合架构的应用，使工程师能够获得各种 Web 应用框架与技术的实践经验，同时还能随时随地访问自己的待办事项。',
}))
outline = [
 ('11-1', '现代 Web 应用架构'),
 ('11-2', '使用 Bootstrap 和 Django 的响应式 Web 应用开发示例'),
 ('11-3', '使用 Bootstrap/React 和 Node 的响应式 Web 应用开发示例'),
 ('11-4', '使用 Bootstrap/React 和 Django 的响应式 Web 应用开发示例'),
 ('11-5', '使用 React Native 与 Node 或 Django 的原生 Web 应用开发示例'),
 ('11-6', '基于以太坊区块链的 Web 2.0/Web 3.0 应用示例'),
]
z = block_map(slug)['blk-00003']['en']
for num, title in outline:
    z = re.sub(r'aria-label="Go to Section %s [^"]+"' % re.escape(num),
               'aria-label="前往第 %s 节 %s"' % (num, title), z, count=1)
    z = re.sub(r'(href="%s-[^"]+"[\s\S]*?<span data-type="" itemprop="" class="os-text">)[^<]*(</span>)' % re.escape(num),
               lambda m: m.group(1) + title + m.group(2), z, count=1)
Z['blk-00003'] = z
run2(slug, '导言', Z)
