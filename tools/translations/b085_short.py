# -*- coding: utf-8 -*-
from b085_core import load, save, nodes, fig

# ---------- 34 Introduction ----------
slug = '34-introduction'
d = load(slug)
B = {b['id']: b['en'] for b in d['blocks']}
z = {
 'title-34-introduction': '<h2 data-type="document-title"><span class="os-number">34</span> <span class="os-text">导言</span></h2>',
 'fig-ch34_00_01': fig(B['fig-ch34_00_01'],
   '对人类而言，水果和蔬菜对于维持均衡饮食十分重要。（来源：Julie Rybarczyk 作品的修改版）',
   '照片展示市场上出售的各种新鲜蔬菜。'),
 'blk-00001': '<h2 class="os-title">本章大纲</h2>',
 'blk-00003': nodes(B['blk-00003'], [
   '34.1', '消化系统', '34.2', '营养与能量产生', '34.3', '消化系统的过程', '34.4', '消化系统的调节',
 ]).replace('aria-label="Go to Section 34.1 Digestive Systems"', 'aria-label="前往第 34.1 节 消化系统"')
   .replace('aria-label="Go to Section 34.2 Nutrition and Energy Production"', 'aria-label="前往第 34.2 节 营养与能量产生"')
   .replace('aria-label="Go to Section 34.3 Digestive System Processes"', 'aria-label="前往第 34.3 节 消化系统的过程"')
   .replace('aria-label="Go to Section 34.4 Digestive System Regulation"', 'aria-label="前往第 34.4 节 消化系统的调节"'),
 'page_7a1a2a26-bb84-409d-816a-a2270adf0e50_titlecreatedbycookbook':
   '<h2 data-type="document-title" id="page_7a1a2a26-bb84-409d-816a-a2270adf0e50_titlecreatedbycookbook" data-rex-keep="true"><span data-type="" itemprop="" class="os-text">导言</span></h2>',
 'fs-idm154817856': '<p id="fs-idm154817856">所有生物都需要营养物质才能生存。植物可通过光合作用获得细胞功能所需的分子，而大多数动物则通过摄食其他生物来获取营养。在细胞层面，动物功能所必需的生物分子是氨基酸、脂类分子、核苷酸和单糖。然而，所摄入的食物由蛋白质、脂肪和复杂碳水化合物组成。动物必须将这些大分子转化为维持细胞功能所需的简单分子，用以组装新的分子、细胞和组织。将摄入食物转化为所需营养物质是一个多步骤过程，涉及消化与吸收。在消化过程中，食物颗粒被分解为更小的组分，随后被机体吸收。</p>',
}
save(slug, '导言', z)

# ---------- 34 Chapter Summary ----------
slug = '34-chapter-summary'
d = load(slug)
z = {
 'title-34-chapter-summary': '<h2 data-type="document-title"><span class="os-number">34</span> <span class="os-text">本章小结</span></h2>',
 'blk-00001': '<h2 data-type="document-title" data-rex-keep="true"><span class="os-text">本章小结</span></h2>',
 'fs-idp43421888': '<p id="fs-idp43421888">不同动物演化出不同类型的消化系统，以满足各自的饮食需求。人类及许多其他动物具有单胃消化系统，胃只有一个胃室。鸟类演化出含砂囊的消化系统，食物在砂囊中被碾碎成更小碎片，以弥补其无法咀嚼的不足。摄食大量植物材料的反刍动物具有多室胃，可消化粗饲料。拟反刍动物具有与反刍动物相似的消化过程，但不具有四室胃。食物处理包括摄食（进食）、消化（大分子的机械与酶促分解）、吸收（细胞摄取营养物质）和排遗（以粪便形式清除未消化的废物）。</p>',
 'fs-idp22214512': '<p id="fs-idp22214512">多个器官协同工作以消化食物并吸收营养。口腔是摄食的部位，也是食物机械性与化学性分解开始之处。唾液中含有称为淀粉酶的酶，可分解碳水化合物。食团借蠕动通过食管进入胃。胃内环境极酸，胃蛋白酶在胃中消化蛋白质。进一步的消化和吸收发生于小肠。大肠从未消化食物中重吸收水分，并储存废物直至排出。</p>',
 'fs-idm81983216': '<p id="fs-idm81983216">动物饮食应当均衡并满足机体需要。碳水化合物、蛋白质和脂肪是食物的主要成分。某些必需营养物质为细胞功能所需，但动物机体无法合成，包括维生素、矿物质、部分脂肪酸和部分氨基酸。摄入超过所需的食物会以糖原形式储存于肝脏和肌肉细胞，以及脂肪细胞中。脂肪组织过度储存可导致肥胖和严重健康问题。ATP 是细胞的能量货币，由代谢途径产生。多余的碳水化合物和能量以糖原形式储存于体内。</p>',
 'fs-idm29389600': '<p id="fs-idm29389600">消化始于摄食，即食物经口进入。消化与吸收分一系列步骤进行，特异性酶在消化碳水化合物、蛋白质和脂类中发挥重要作用。排遗指将未消化的食物残渣和代谢废物排出体外。虽然大部分吸收发生在小肠，大肠仍负责在吸收过程之后清除剩余水分。衬覆大肠的细胞还能吸收某些维生素以及剩余的盐分和水分。大肠（结肠）也是粪便形成的部位。</p>',
 'fs-idp6066176': '<p id="fs-idp6066176">脑与内分泌系统控制消化过程。脑控制饥饿与饱足反应；内分泌系统控制消化道内消化食物所需激素与酶的释放。</p>',
}
save(slug, '本章小结', z)

# ---------- 34 Visual Connection Questions ----------
slug = '34-visual-connection-questions'
d = load(slug)
B = {b['id']: b['en'] for b in d['blocks']}
z = {
 'title-34-visual-connection-questions': '<h2 data-type="document-title"><span class="os-number">34</span> <span class="os-text">视觉关联题</span></h2>',
 'blk-00001': '<h2 data-type="document-title" data-rex-keep="true"><span class="os-text">视觉关联题</span></h2>',
 'fs-idp141633968': nodes(B['fs-idp141633968'], [
   '1', '. ', '图 34.11', ' 关于消化系统的陈述，下列哪项是错误的？',
   '食糜是胃中产生的食物与消化液的混合物。',
   '食物先进入大肠，再进入小肠。',
   '在小肠中，食糜与胆汁混合，胆汁乳化脂肪。',
   '胃与小肠之间由幽门括约肌分隔。',
 ]).replace('aria-label="View Figure 34.11"', 'aria-label="查看图 34.11"'),
 'fs-idp27779728': nodes(B['fs-idp27779728'], [
   '2', '. ', '图 34.12', ' 关于小肠的陈述，下列哪项是错误的？',
   '衬覆小肠的吸收细胞具有微绒毛，即增加表面积、有助于食物吸收的细小突起。',
   '小肠内壁有许多褶皱，称为绒毛。',
   '微绒毛内分布有血管和淋巴管。',
   '小肠内部称为管腔。',
 ]).replace('aria-label="View Figure 34.12"', 'aria-label="查看图 34.12"'),
 'fs-idp132327216': nodes(B['fs-idp132327216'], [
   '3', '. ', '图 34.19', ' 关于消化过程的陈述，下列哪项是正确的？',
   '口腔中的淀粉酶、麦芽糖酶和乳糖酶消化碳水化合物。',
   '胃中的胰蛋白酶和脂肪酶消化蛋白质。',
   '胆汁在小肠中乳化脂类。',
   '食物直到小肠才开始被吸收。',
 ]).replace('aria-label="View Figure 34.19"', 'aria-label="查看图 34.19"'),
}
save(slug, '视觉关联题', z)

# ---------- 34.4 Digestive System Regulation ----------
slug = '34-4-digestive-system-regulation'
d = load(slug)
B = {b['id']: b['en'] for b in d['blocks']}
OBJ = ['讨论神经调节在消化过程中的作用', '解释激素如何调节消化']
z = {
 'title-34-4-digestive-system-regulation': '<h2 data-type="document-title"><span class="os-number">34</span> <span class="os-text">34.4 消化系统的调节</span></h2>',
 'abstract-1': '<p>学完本节后，你将能够：</p>',
 'abstract-2': '<ul><li>' + OBJ[0] + '</li><li>' + OBJ[1] + '</li></ul>',
 'page_e204ddb5-6b0b-4f59-a04b-267723dbdbd5_titlecreatedbycookbook':
   '<h2 data-type="document-title" id="page_e204ddb5-6b0b-4f59-a04b-267723dbdbd5_titlecreatedbycookbook" data-rex-keep="true"><span class="os-number">34.4</span>\n<span class="os-divider"> </span>\n<span data-type="" itemprop="" class="os-text">消化系统的调节</span></h2>',
 'para-00001': '<p id="para-00001">学完本节后，你将能够：</p>',
 'list-00001': '<ul id="list-00001">\n<li>' + OBJ[0] + '</li><li>' + OBJ[1] + '</li></ul>',
 'fs-idp100625632': '<p id="fs-idp100625632">脑是饥饿与饱足感觉的控制中心。消化系统的功能通过神经与激素反应受到调节。</p>',
 'blk-00001': '<h3 data-type="title">对食物的神经反应</h3>',
 'fs-idp48082448': nodes(B['fs-idp48082448'], [
   '当闻到、看到或想到食物时（如', '图 34.20', '所示），首先出现的反应是唾液分泌。自主神经系统受食物刺激而激活，促使唾液腺分泌更多唾液，为消化做准备。与此同时，胃开始产生盐酸以消化食物。回想一下，食管及消化道其他器官的蠕动受脑控制；脑也使这些肌肉为运动做好准备。当胃充盈时，脑中检测饱足感的区域会发出饱胀信号。胃部控制存在三个相互重叠的阶段——头期、胃期和肠期——每一阶段都需要多种酶，并同样受神经控制。',
 ]).replace('aria-label="View Figure 34.20"', 'aria-label="查看图 34.20"'),
 'fig-ch34_04_01': fig(B['fig-ch34_04_01'],
   '看到一盘食物会引发口腔分泌唾液及胃产生盐酸。（来源：Kelly Bailey）',
   '照片显示餐桌上摆放着几盘食物。'),
 'blk-00003': '<h4 data-type="title">消化分期</h4>',
 'fs-idp67338288': nodes(B['fs-idp67338288'], [
   '对食物的反应甚至在食物进入口腔之前就已开始。摄食的第一阶段称为', '头期',
   '，由食物刺激引发的神经反应所控制。视觉、意念和嗅觉等各方面都会触发神经反应，导致唾液与胃液分泌。头期的胃液与唾液分泌也可由想到食物而引起。此时，如果你想象一块巧克力或一片酥脆的薯片，唾液分泌增加就是对这一念头的头期反应。中枢神经系统使胃做好接收食物的准备。',
 ]),
 'fs-idp71992480': nodes(B['fs-idp71992480'], [
   '当食物到达胃中，', '胃期',
   '随即开始，它在头期刺激的基础上进一步加强。胃酸和酶处理摄入的物质。胃期由以下因素刺激：（1）胃壁扩张，（2）胃内容物 pH 升高，（3）存在未消化物质。该阶段包括局部、激素和神经反应，这些反应刺激分泌与强力收缩。',
 ]),
 'blk-00005': '<h3 data-type="title">对食物的激素反应</h3>',
 'fs-idp43763984': nodes(B['fs-idp43763984'], [
   '内分', '泌', '系统',
   '控制体内各腺体的反应以及激素在适当时间的释放。',
 ]),
 'fs-idp269884304': nodes(B['fs-idp269884304'], [
   '受激素控制的重要因素之一是胃内的酸性环境。在胃期，胃窦 G 细胞因蛋白质存在而分泌激素', '胃泌素',
   '。胃泌素刺激胃酸即盐酸（HCl）释放，帮助消化蛋白质。然而，当胃排空后，无需再维持酸性环境，一种称为', '生长抑素',
   '的激素会停止盐酸释放。这由负反馈机制控制。',
 ]),
 'fs-idp240446848': nodes(B['fs-idp240446848'], [
   '在十二指肠中，来自肝、胰和胆囊的消化分泌物在肠期对食糜的消化起重要作用。为中和酸性食糜，一种称为', '胰泌素',
   '的激素刺激胰腺产生碱性碳酸氢盐溶液并输送至十二指肠。胰泌素与另一种激素', '胆囊收缩素',
   '（CCK）协同作用。CCK 不仅刺激胰腺产生必需的胰液，还刺激胆囊将胆汁释放入十二指肠。',
 ]),
 'fs-idp42565824': nodes(B['fs-idp42565824'], [
   '另一层激素控制取决于食物成分。高脂食物消化耗时较长。小肠分泌一种称为', '胃抑制肽',
   '的激素，减缓肠道蠕动，使高脂食物有更多时间被消化和吸收。',
 ]),
}
save(slug, '消化系统的调节', z)
