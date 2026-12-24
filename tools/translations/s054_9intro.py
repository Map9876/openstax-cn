# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, 'tools/translations')
from s054_core import run2, figmap2, pmap, block_map

slug = '9-introduction'
Z = {}
Z['title-' + slug] = '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">导言</span></h2>'
Z['blk-00001'] = '<h2 class="os-title">章节大纲</h2>'
Z['blk-00003'] = '<ul class="os-chapter-objectives">' + ''.join(
 '<li class="os-chapter-objective">\n  <a class="os-chapter-objective" href="%s" aria-label="前往第 %s 节" data-page-slug="%s" data-page-uuid="%s" data-page-fragment="">\n    <span class="os-number">%s</span>\n    <span class="os-divider"> </span>\n    <span data-type="" itemprop="" class="os-text">%s</span>\n  </a>\n</li>' % (href, num, href, uuid, num, name)
 for href, uuid, num, name in [
  ('9-1-software-engineering-fundamentals','07b820b4-ad38-463e-b374-4ad4a2307e19','9.1','软件工程基础'),
  ('9-2-software-engineering-process','5f4c64cb-d298-4b5c-b8a2-168eddcbf338','9.2','软件工程过程'),
  ('9-3-special-topics','569fb58b-c0ef-49c1-86da-ab005343de91','9.3','专题'),
 ]) + '</ul>'
Z['page_85931f44-a298-43bf-b990-34335a4a3890_titlecreatedbycookbook'] = '<h2 data-type="document-title" id="page_85931f44-a298-43bf-b990-34335a4a3890_titlecreatedbycookbook" data-rex-keep="true"><span data-type="" itemprop="" class="os-text">导言</span></h2>'
Z.update(figmap2(slug, {
 'fig-00001': '软件工程用于开发日常生活中使用的解决方案，例如控制汽车仪表盘上的数字仪表以优化驾驶体验（图片来源：左图改编自 Nicholas A. Tonelli 的“Flickr - Nicholas T – Enduring”，Wikimedia Commons，CC BY 2.0；中图改编自 Nan Palmero 的“Lexus LF-A”，Flickr，CC BY 2.0；右图改编自 Jay Galvin 的“M25, Orbital, Approaching Bright - Heads up Display”，Flickr，CC BY 2.0）',
}))
Z.update(pmap(slug, {
 'para-00001': '什么是软件工程？软件工程为什么重要？软件工程是如何开展的？软件工程影响着每一个行业和生活的方方面面。软件工程带来革命性变革的一个领域是汽车工业。为使仪表盘自动化的软件正被一次次重新设计，通过通用抬头显示等软件方案来增强驾驶体验。这类显示在视线高度提供车速和导航信息，使驾驶员在行驶中无需低头查看仪表盘。',
 'para-00002': '如今软件无处不在，它的存在正在改变传统行业。例如，软件在汽车中的重要性空前提高，汽车制造商也以越来越多的投入予以回应。数字医疗设备的开发同样促使医疗行业加大软件投入。甚至客户支持业务也因使用<span data-type="term" class="no-emphasis" id="term-00001" group-by="G">生成式人工智能（GenAI）</span>软件（如 <span data-type="term" class="no-emphasis" id="term-00002" group-by="C">ChatGPT</span>）回答有关疾病及其传播的问题而发生变化。随着软件开发支出增加，传统企业转变为软件及其开发扮演重要且往往关键角色的技术公司。嵌入式系统、通信技术、机器学习以及智能自主解决方案（如自动驾驶汽车、大语言模型（如 ChatGPT）、胰岛素泵及其他可穿戴健康技术）的进步，将在大多数行业进一步推动这一趋势。',
 'para-00003': '软件工程聚焦于软件的设计与开发。随着企业推进数字化转型，软件工程师必须了解并运用可靠原则来构建所参与的解决方案。他们必须与企业架构师和解决方案架构师协作，熟悉软件工程生命周期过程，以满足所在企业的需求，并运用方法、技术与工具设计出有意义的软件。',
 'para-00004': '随着业务演进和技术变化，对软件工程师的期望也在变化。例如，四十年前的普通汽车在运行时几乎不涉及软件工程。而当今汽车工业中，软件工程师正在创造各类方案并融入整辆车的各个环节：从运行于仪表盘交互屏幕上、提供音乐系统和导航辅助的软件，到支持免提通话控制的软件。随着汽车中的软件工程方案持续演进并应用于驾驶的方方面面，它们正为自动驾驶汽车铺平道路。软件工程师面临诸多挑战，因为软件工程过程始终需要针对每个项目量身定制，软件工程师必须能够协助理解、设计、构建并部署推动项目前进的软件方案。因此，为支持抬头显示、车道偏离系统乃至胎压偏低等机械故障提醒等嵌入式功能的汽车开发软件，其过程与为帮助_users_记录锻炼和监测睡眠模式的应用开发智能手表软件截然不同。尽管软件工程师遵循一定过程来推导所构建的方案，但他们必须不断调整，以应对所处业务环境中的问题与变化，并改进所用的技术与方法。',
 'para-00005': '软件工程师还需要理解业务需求，以确保所创建的软件方案取得成功。当需求不断变化，或项目相关人员的期望相互冲突时，这一点更为困难。正如有人给朋友发短信商量晚餐计划，却发现话题变成了“鸭子”和其他鸟类学问题一样，即便是“自动纠正拼写错误的单词”这样看似直截了当的需求，也存在多种解读。此外，判断方案的错误行为究竟源于代码缺陷还是对需求的误解，常常导致软件工程师与客户之间的困惑与分歧。为尽量减少此类问题，软件工程师应理解自身角色，熟悉软件工程过程、可用的方案与技术类型，以及它们在特定时间对特定项目的适用性。',
}))
Z['para-00004'] = Z['para-00004'].replace('为帮助_users_记录锻炼', '为帮助用户记录锻炼')
run2(slug, '导言', Z)
