# -*- coding: utf-8 -*-
from s046_core import save2, nodes, set_nodes, figmap, finish_one
import re
import json, re

# ---- 2-practice-exercises ----
slug = '2-practice-exercises'
d = json.load(open('data/books/introduction-computer-science/pages/%s.json' % slug))
Z = {
 'title-2-practice-exercises': '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">练习题</span></h2>',
 'blk-00001': '<h3 data-type="title"><span class="os-text">练习题</span></h3>',
 'blk-00003': '<div data-type="question-stem">想一个可以分解为多层更小问题的复杂问题。说明计算思维如何帮助你为这个复杂问题设计解决方案。</div>',
 'blk-00005': '''<div data-type="question-stem">请阅读以下描述如何制作花生酱果冻三明治算法的伪代码：
<ol style="list-style-type:lower-alpha">
<li>取出花生酱。</li>
<li>取出果冻。</li>
<li>取出面包。</li>
<li>打开花生酱罐。</li>
<li>打开果冻罐。</li>
<li>打开面包袋。</li>
<li>取出一片面包。</li>
<li>再取出一片面包。</li>
<li>把刀浸入花生酱。</li>
<li>把花生酱涂在一片面包上。</li>
<li>把刀浸入果冻。</li>
<li>把果冻涂在另一片面包上。</li>
<li>把两片面包合在一起。</li>
</ol>
请编写一个新算法，利用抽象来减少原算法的步骤数，并可作为制作任意三明治的通用模式。</div>''',
 'blk-00007': '<div data-type="question-stem">查阅资料了解斐波那契数列是什么。编写伪代码计算斐波那契数列中的第 <i>n</i> 个数。利用递归来建模一种计算模式。</div>',
 'blk-00009': '<div data-type="question-stem">建立一个描述「经营你的日常生活」这一业务的模型。请注意，这并非建议你把人生当作企业来经营。<i>提示</i>：回答本题时，想一想日常活动涉及的各种参与者、场所和流程，并仿照本章中交易业务模型给出的结构创建简单模型。</div>',
 'blk-00011': '<div data-type="question-stem">为某个企业解决方案绘制应用架构图，该方案使用智能合约完成支付与交易日志记录。可以借鉴本章的插图，不必完全重新绘制。</div>',
}
save2(slug, '练习题', Z)

# ---- 2-labs ----
slug = '2-labs'
d = json.load(open('data/books/introduction-computer-science/pages/%s.json' % slug))
save2(slug, '实验', {
 'title-2-labs': '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">实验</span></h2>',
 'blk-00001': '<h3 data-type="title"><span class="os-text">实验</span></h3>',
})

# ---- 2-thought-provokers ----
slug = '2-thought-provokers'
d = json.load(open('data/books/introduction-computer-science/pages/%s.json' % slug))
save2(slug, '思考题', {
 'title-2-thought-provokers': '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">思考题</span></h2>',
 'blk-00001': '<h3 data-type="title"><span class="os-text">思考题</span></h3>',
 'blk-00003': '<div data-type="question-stem">以 TechWorks 为例，它全力致力于利用创新技术促进业务增长。请描述它如何最好地运用计算思维来创造能够带来业务的产品或服务。给出具体例子，并解释这家初创企业如何能够扩展由此形成的业务（即：在增加客户数量的同时持续支撑运营成本）。<i>提示</i>：有些公司设立孵化部门提出创新想法，再通过解决方案加速器加快把这些想法转化为实用方案的过程。</div>',
 'blk-00005': '<div data-type="question-stem">以我们这家全力致力于利用创新技术促进业务增长的初创公司为例。请描述它如何最好地运用适应性设计复用来创造能够带来业务的产品或服务。给出具体例子，并解释这家初创企业如何能够扩展由此形成的业务（即：在增加客户数量的同时持续支撑运营成本）。<i>提示</i>：公司可以决定从专有目录中出售可复用的设计模型及其实现；也可以专注于提供咨询服务，从自有模型出发构建完整解决方案。</div>',
 'blk-00007': '<div data-type="question-stem">以我们这家全力致力于利用创新技术促进业务增长的初创公司为例。请描述它如何最好地将架构演进为可用产品，以创造能够带来业务的产品或服务。给出具体例子，并解释这家初创企业如何能够扩展由此形成的业务（即：在增加客户数量的同时持续支撑运营成本）。</div>',
})

# ---- 2-problem-set-a ----
slug = '2-problem-set-a'
d = json.load(open('data/books/introduction-computer-science/pages/%s.json' % slug))
save2(slug, '习题集 A', {
 'title-2-problem-set-a': '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">习题集 A</span></h2>',
 'blk-00001': '<h3 data-type="title"><span class="os-text">习题集 A</span></h3>',
 'blk-00003': '''<div data-type="question-stem">创建一个算法，向机器人说明如何过马路。运用计算思维把问题分解为更小的部分。请参考下表来引导思考。
<div class="os-table"><table class="unnumbered">
<tbody>
<tr>
<td>任务</td>
<td>分解</td>
<td>模式识别</td>
<td>抽象</td>
<td>算法</td>
</tr>
<tr>
<td>过马路</td>
<td>车辆、动作、决策</td>
<td>找出可以归为一组的不同考量，形成需要完成事项的模式。</td>
<td>实际演示一遍过马路。你的做法和别人有什么不同？</td>
<td>用伪代码或流程图写出你的指令。</td>
</tr>
</tbody>
</table></div></div>''',
 'blk-00005': '<div data-type="question-stem">创建一个算法，说明如何烘烤一个四层婚礼蛋糕。</div>',
 'blk-00007': '<div data-type="question-stem">回顾一下你试图求出从 A 点到 B 点驾车路线时发生的过程。</div>',
 'blk-00009': '<div data-type="question-stem">为一家专门承保房屋和车主的保险公司创建企业架构业务模型。</div>',
 'blk-00011': '<div data-type="question-stem">为上一题创建的保险公司业务模型设计两种可选的企业技术架构模型。</div>',
 'blk-00013': '<div data-type="question-stem">为一家虚构的、专注于房屋与汽车保险的公司的 Web 2.0 响应式网站绘制应用架构图，并假设该公司除网站外还向客户提供原生应用程序。</div>',
})

# ---- 2-problem-set-b ----
slug = '2-problem-set-b'
d = json.load(open('data/books/introduction-computer-science/pages/%s.json' % slug))
save2(slug, '习题集 B', {
 'title-2-problem-set-b': '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">习题集 B</span></h2>',
 'blk-00001': '<h3 data-type="title"><span class="os-text">习题集 B</span></h3>',
 'blk-00003': '''<div data-type="question-stem">创建一个算法，向机器人说明如何玩石头剪刀布游戏。运用计算思维把问题分解为更小的部分。请参考下表来引导思考。
<div class="os-table"><table class="unnumbered">
<tbody>
<tr>
<td>任务</td>
<td>分解</td>
<td>模式识别</td>
<td>抽象</td>
<td>算法</td>
</tr>
<tr>
<td>石头剪刀布</td>
<td>动作、选择、时机、获胜条件</td>
<td>找出可以归为一组的不同考量，形成需要完成事项的模式。</td>
<td>实际玩一局游戏，想想你执行了哪些动作。</td>
<td>用伪代码或流程图写出你的指令。</td>
</tr>
</tbody>
</table></div></div>''',
 'blk-00005': '''<div data-type="question-stem">创建一个算法，向机器人说明如何玩井字棋游戏。运用计算思维把问题分解为更小的部分。请参考下表来引导思考。
<div class="os-table"><table class="unnumbered">
<tbody>
<tr>
<td>任务</td>
<td>分解</td>
<td>模式识别</td>
<td>抽象</td>
<td>算法</td>
</tr>
<tr>
<td>井字棋</td>
<td>可走的步法、获胜条件</td>
<td>找出可以归为一组的不同考量，形成需要完成事项的模式。</td>
<td>与人对弈一局。你采用了哪些取胜策略？</td>
<td>用伪代码或流程图写出你的指令。</td>
</tr>
</tbody>
</table></div></div>''',
 'blk-00007': '<div data-type="question-stem">在互联网上做一些调研，尽可能多地拼凑出你所能想到的各个行业的企业架构。</div>',
 'blk-00009': '<div data-type="question-stem">为本章上一节所记录的交易业务与技术模型绘制云原生应用架构图。</div>',
 'blk-00011': '<div data-type="question-stem">某公司希望开发一套业务解决方案：为经过某城市特定路口超速行驶的汽车拍摄车牌，向驾驶者发送罚单并管理罚款缴纳。请为此方案绘制一张富有创意的云混搭应用架构图。注意，设计中应包含物联网（IoT）、机器学习和区块链 PaaS 服务。</div>',
 'blk-00013': '<div data-type="question-stem">记录一个模式目录的架构，该目录可用于提供对解决方案架构图的访问，从而加速主流业务解决方案的创建。</div>',
})

# ---- 3-introduction ----
slug = '3-introduction'
d = json.load(open('data/books/introduction-computer-science/pages/%s.json' % slug))
F = figmap(slug, {}, cap_zh={
 'fig-00001': '在线地图应用表示地点、位置与地图数据，同时提供浏览周边、查找地点和获取导航路线等功能。选择适当的数据结构组合来管理地点、位置与地图数据的集合，再配合高效的查找与导航算法，既能优化用户通过地图找路线的体验，也能最优地利用计算资源。（来源：Copyright Rice University, OpenStax，CC BY-NC-SA 4.0 许可；数据来源：OpenStreetMap，Open Database License；来源：Copyright Rice University, OpenStax，CC BY-NC-SA 4.0 许可）',
}, alt_zh={
 'fig-00001': '一张城市地图，蓝线连接两个点。搜索栏旁标有「自动补全」，蓝线旁标有「导航路线」，地图其余部分旁标有「协调地点、位置与地图数据」。'
})
Z = dict(F)
Z.update({
 'title-3-introduction': '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">导言</span></h2>',
 'blk-00001': '<h2 class="os-title">章节大纲</h2>',
 'blk-00003': re.sub(r'(<span class="os-text">)([^<]+)(</span>)',
     lambda m, k=[0]: m.group(1) + ['数据结构与算法导论', '算法设计与发现', '算法的形式化性质', '算法范式', '按问题分类的示例算法', '计算机科学理论'][k.__setitem__(0, k[0]+1) or k[0]-1] + m.group(3),
     next(b['en'] for b in d['blocks'] if b['id'] == 'blk-00003')),
 'page_63481810-ce08-4652-b115-7424cb09029a_titlecreatedbycookbook': '<h2 data-type="document-title" id="page_63481810-ce08-4652-b115-7424cb09029a_titlecreatedbycookbook" data-rex-keep="true"><span data-type="" itemprop="" class="os-text">导言</span></h2>',
})
Z['fig-00001'] = re.sub(r'(?<![a-zA-Z-])(alt=")[^"]*(")', lambda m: m.group(1) + '一张城市地图，蓝线连接两个点。搜索栏旁标有「自动补全」，蓝线旁标有「导航路线」，地图其余部分旁标有「协调地点、位置与地图数据」。' + m.group(2), Z['fig-00001'], count=1)

save2(slug, '导言', Z)
