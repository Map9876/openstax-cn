# -*- coding: utf-8 -*-
import re
from b088_core import load, save, nodes, fig, p

OUTLINE = {
 '37-introduction': ('导言', [
   ('37.1', '激素的类型'), ('37.2', '激素如何发挥作用'), ('37.3', '机体过程的调节'),
   ('37.4', '激素产生的调节'), ('37.5', '内分泌腺')]),
 '38-introduction': ('导言', [
   ('38.1', '骨骼系统的类型'), ('38.2', '骨'), ('38.3', '关节与骨骼运动'),
   ('38.4', '肌肉收缩与运动')]),
}

def outline(slug, title_en, title_zh):
    d = load(slug)
    B = {b['id']: b['en'] for b in d['blocks']}
    z = {}
    num = d['chapter']
    z[f'title-{slug}'] = f'<h2 data-type="document-title"><span class="os-number">{num}</span> <span class="os-text">{title_zh}</span></h2>'
    secs = OUTLINE[slug][1]
    ol = nodes(B['blk-00003'], [x for pair in secs for x in pair])
    ol = re.sub(r'aria-label="Go to Section ([0-9.]+) ([^"]+)"',
                lambda m: 'aria-label="前往第 ' + m.group(1) + ' 节 ' + next((t for nn, t in secs if nn == m.group(1)), m.group(2)) + '"', ol)
    z['blk-00003'] = ol
    z['blk-00001'] = '<h2 class="os-title">本章大纲</h2>'
    tid = [k for k in B if k.endswith('_titlecreatedbycookbook')][0]
    z[tid] = B[tid].replace('>' + title_en + '</span>', '>' + title_zh + '</span>')
    return z, B

# ---------- 37 Introduction ----------
slug = '37-introduction'
z, B = outline(slug, 'Introduction', '导言')
z['fig-ch37_00_01'] = fig(B['fig-ch37_00_01'],
  '图示为蝌蚪到成蛙的各个阶段，两栖类的变态发育过程由激素驱动。（来源：“蝌蚪”照片：Brian Gratwicke 作品的修改版）',
  '图 A 显示一只蝌蚪；图 b 显示一只已长出腿但仍留有蝌蚪尾巴的青蛙；图 C 显示一只完全长成的青蛙。')
save(slug, '导言', z)

# ---------- 38 Introduction ----------
slug = '38-introduction'
z, B = outline(slug, 'Introduction', '导言')
z['fig-ch38_00_01'] = fig(B['fig-ch38_00_01'],
  '假肢设计的改进使使用者能够参与更广泛的活动。（来源：Stuart Grout 作品的修改版）',
  '照片显示一名装有义肢的男子在打棒球时伸展身体。')
z['fs-idm213934096'] = p(B['fs-idm213934096'],
  '肌肉系统与骨骼系统为身体提供支撑，并使多种多样的运动成为可能。骨骼系统中的骨保护内脏器官并支撑体重；肌肉系统中的肌肉收缩并牵拉骨骼，从而实现站立、行走、奔跑和抓握物品等各种动作。')
z['fs-idm26054656'] = p(B['fs-idm26054656'],
  '影响肌肉骨骼系统的损伤或疾病可能使人严重丧失活动能力。在人类中，全球最常见的肌肉骨骼疾病由营养不良引起。影响关节的疾患也很普遍，例如关节炎，它会使行动困难，晚期甚至完全丧失活动能力。若关节损伤严重，可能需要进行关节置换手术。')
save(slug, '导言', z)

# ---------- 37 Visual Connection Questions ----------
slug = '37-visual-connection-questions'
d = load(slug)
B = {b['id']: b['en'] for b in d['blocks']}
z = {
 'title-37-visual-connection-questions': '<h2 data-type="document-title"><span class="os-number">37</span> <span class="os-text">视觉关联题</span></h2>',
 'blk-00001': '<h2 data-type="document-title" data-rex-keep="true"><span class="os-text">视觉关联题</span></h2>',
 'fs-idp98730432': nodes(B['fs-idp98730432'], [
   '1', '. ', '图 37.5', ' 热激蛋白（HSP）之所以如此命名，是因为它们帮助错误折叠的蛋白质重新折叠。当温度升高（即“热激”）时，热激蛋白因从 NR/HSP 复合物中释放而被激活。与此同时，HSP 基因的转录也被激活。你认为细胞为什么通过提高帮助错误折叠蛋白重新折叠的蛋白质活性来应对热激？',
 ]).replace('aria-label="View Figure 37.5"', 'aria-label="查看图 37.5"'),
 'fs-idp8439312': nodes(B['fs-idp8439312'], [
   '2', '. ', '图 37.11', ' 胰腺肿瘤可能导致胰高血糖素分泌过多。I 型糖尿病源于胰腺无法产生胰岛素。关于这两种疾病，下列哪项陈述正确？',
   '胰腺肿瘤与 I 型糖尿病对血糖水平的影响相反。',
   '胰腺肿瘤与 I 型糖尿病都会引起高血糖。',
   '胰腺肿瘤与 I 型糖尿病都会引起低血糖。',
   '胰腺肿瘤与 I 型糖尿病都会导致细胞无法摄取葡萄糖。',
 ]).replace('aria-label="View Figure 37.11"', 'aria-label="查看图 37.11"'),
 'fs-idm28564128': nodes(B['fs-idm28564128'], [
   '3', '. ', '图 37.14', ' 甲状腺功能亢进是指甲状腺活动过度。甲状腺功能减退是指甲状腺活动不足。以下两位患者最可能患哪种疾病？',
   '患者 A 的症状包括体重增加、畏寒、心率偏低和疲劳。',
   '患者 B 的症状包括体重减轻、大量出汗、心率加快和入睡困难。',
 ]).replace('aria-label="View Figure 37.14"', 'aria-label="查看图 37.14"'),
}
save(slug, '视觉关联题', z)

# ---------- 37 Critical Thinking Questions ----------
slug = '37-critical-thinking-questions'
d = load(slug)
B = {b['id']: b['en'] for b in d['blocks']}
CT = [
 ('fs-idp84290144', '21', '尽管人体内存在多种激素，但根据其化学结构可分为三类。这三类是什么？区分它们的一项因素是什么？'),
 ('fs-idp122188384', '22', '胰岛素储存在哪里？为什么会被释放？'),
 ('eip-876', '23', '胰高血糖素是促使机体向血液释放葡萄糖的肽类激素。胰高血糖素如何帮助维持全身稳态？还有哪些激素参与调节血糖周期？'),
 ('fs-idp180103136', '24', '请说出激素受体的两项重要功能。'),
 ('fs-idp117962432', '25', '激素如何介导变化？'),
 ('eip-116', '26', '为什么类固醇激素信号传导不需要 cAMP 介导的信号放大？请描述类固醇信号是如何被放大的。'),
 ('fs-idp6887664', '27', '请列举并描述一种由腺垂体（垂体前叶）分泌的激素和一种由神经垂体（垂体后叶）分泌的激素的功能。'),
 ('fs-idp11932112', '28', '描述生长激素（GH）的一项直接作用。'),
 ('eip-530', '29', '研究人员最近证明，承受压力的人比没有压力的人更容易患普通感冒。受感染的患者经历的是哪种压力？为什么这种压力会使他们更易感染病毒？'),
 ('fs-idp72654608', '30', '激素的产生与释放主要受什么控制？'),
 ('fs-idm182164944', '31', '比较并对照激素性刺激与体液性刺激。'),
 ('eip-48', '32', '口服避孕药通过每日向以卵巢为基础的系统递送合成孕激素起作用。请说明为何这是一种有效的避孕方法。'),
 ('fs-idp223599504', '33', '醛固酮调节什么？它又是如何受到刺激的？'),
 ('fs-idm48155344', '34', '肾上腺髓质含有两类分泌细胞，它们分别是什么，功能如何？'),
 ('eip-928', '35', '垂体后叶受损会如何影响抗利尿激素（ADH）及抑制性激素的产生与释放？'),
]
z = {
 'title-37-critical-thinking-questions': '<h2 data-type="document-title"><span class="os-number">37</span> <span class="os-text">批判性思维题</span></h2>',
 'blk-00001': '<h2 data-type="document-title" data-rex-keep="true"><span class="os-text">批判性思维题</span></h2>',
}
for bid, num, text in CT:
    z[bid] = nodes(B[bid], [num, '. ', text])
save(slug, '批判性思维题', z)
