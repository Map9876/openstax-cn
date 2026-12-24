# -*- coding: utf-8 -*-
from s027_core import load, save, finish, audit
from s027_short import trans_headings

slug = '4-introduction'
d = load(slug)
B = {b['id']: b['en'] for b in d['blocks']}
z = trans_headings(d)
z['splosh'] = '''<div class="os-figure has-splash" id="splosh"><figure class="splash ui-has-child-figcaption" data-id="splosh">
 <span data-type="media" data-alt="每个点代表从人类（左）与狨猴（右）死后运动皮层分离出的单个细胞。依据全局 mRNA 表达（转录组）将点分组为多个细胞簇；云状排列中有十余个簇，各以不同颜色标示。">
 <button type="button" aria-label="点击放大图片：每个点代表从人类（左）与狨猴（右）死后运动皮层分离出的单个细胞。依据全局 mRNA 表达（转录组）将点分组为多个细胞簇；云状排列中有十余个簇，各以不同颜色标示。" class="image-button-wrapper"><img src="/apps/image-cdn/v1/f=webp/apps/archive/20260604.144757/resources/999b9c39aa6182a2cc9e8c5d0d7b2df1" data-media-type="image/png" alt="每个点代表从人类（左）与狨猴（右）死后运动皮层分离出的单个细胞。依据全局 mRNA 表达（转录组）将点分组为多个细胞簇。" width="1950" height="900" loading="lazy"></button>
 </span>
 <figcaption class="os-caption-container">
 <span class="os-title-label">图 </span><span class="os-number">4.1</span><span class="os-divider"> </span>
 <span class="os-title" data-type="title">人类与狨猴脑单细胞 RNA 测序示例</span>
 <span class="os-divider"> </span>
 <span class="os-caption">每个点代表从人类或狨猴死后运动皮层分离出的单个细胞。依据全局 mRNA 表达（转录组）将点聚类为相似细胞群。图片来源：Bakken 等《人类、狨猴与小鼠初级运动皮层细胞多样性演化》单细胞数据示例，biorXiv，<a href="https://www.biorxiv.org/content/10.1101/" aria-label="前往 https://www.biorxiv.org/content/10.1101/" data-bare-link="true">https://www.biorxiv.org/content/10.1101/</a> 2020.03.31.016972v2 CC-BY-NC-ND 4.0</span>
</figcaption></figure></div>'''
# keep original image src / attributes from source, only replace alt/aria/caption
import re
orig = B['splosh']
s = re.sub(r'(data-alt=")[^"]*(")', lambda m: m.group(1)+'每个点代表从人类（左）与狨猴（右）死后运动皮层分离出的单个细胞。依据全局 mRNA 表达（转录组）将点分组为多个细胞簇；云状排列中有十余个簇，各以不同颜色标示。'+m.group(2), orig)
s = re.sub(r'(aria-label="Click to enlarge image of )[^"]*(")', lambda m: m.group(1)+'每个点代表从人类（左）与狨猴（右）死后运动皮层分离出的单个细胞。依据全局 mRNA 表达分组为多个细胞簇'+m.group(2), s)
s = s.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
s = s.replace('>Example of single cell RNAseq from human and marmoset brains.<', '>人类与狨猴脑单细胞 RNA 测序示例。')
s = re.sub(r'(<span class="os-caption">)([\s\S]*?)(</span>)', lambda m: m.group(1)+'每个点代表从人类或狨猴死后运动皮层分离出的单个细胞。依据全局 mRNA 表达（转录组）将点聚类为相似细胞群。图片来源：Bakken 等《人类、狨猴与小鼠初级运动皮层细胞多样性演化》单细胞数据示例，biorXiv，<a href="https://www.biorxiv.org/content/10.1101/" aria-label="前往 https://www.biorxiv.org/content/10.1101/" data-bare-link="true">https://www.biorxiv.org/content/10.1101/</a> 2020.03.31.016972v2 CC-BY-NC-ND 4.0'+m.group(3), s)
z['splosh'] = s
z['blk-00001'] = '<h2 class="os-title">本章纲要</h2>'
z['blk-00003'] = B['blk-00003']
for a, b in [
 ('>4.1 How Do We Choose A Model System?<', '>4.1 如何选择模式系统？<'),
 ('>4.2 How Do We Compare Brains?<', '>4.2 如何比较不同动物的大脑？<'),
 ('>4.3 How Do Brains Vary in Size?<', '>4.3 大脑大小如何变化？<'),
 ('>4.4 How Do Connections Differ Across Species?<', '>4.4 不同物种的神经连接有何差异？<'),
 ('>4.5 How Can Diverse Species Help Us Make Inferences about Human Neurobiology?<', '>4.5 多样化物种如何帮助我们推断人类神经生物学？<'),
 ('>4.6 How Can Brain Organoids Help Us Make Inferences about Brain Evolution?<', '>4.6 脑类器官如何帮助我们推断脑的演化？<'),
 ('aria-label="Go to Section 4.1 How Do We Choose A Model System?"', 'aria-label="前往 4.1 如何选择模式系统？"'),
 ('aria-label="Go to Section 4.2 How Do We Compare Brains?"', 'aria-label="前往 4.2 如何比较不同动物的大脑？"'),
 ('aria-label="Go to Section 4.3 How Do Brains Vary in Size?"', 'aria-label="前往 4.3 大脑大小如何变化？"'),
 ('aria-label="Go to Section 4.4 How Do Connections Differ Across Species?"', 'aria-label="前往 4.4 不同物种的神经连接有何差异？"'),
 ('aria-label="Go to Section 4.5 How Can Diverse Species Help Us Make Inferences about Human Neurobiology?"', 'aria-label="前往 4.5 多样化物种如何帮助我们推断人类神经生物学？"'),
 ('aria-label="Go to Section 4.6 How Can Brain Organoids Help Us Make Inferences about Brain Evolution?"', 'aria-label="前往 4.6 脑类器官如何帮助我们推断脑的演化？"'),
]:
    z['blk-00003'] = z['blk-00003'].replace(a, b)
z['blk-00005'] = '<h4 data-type="title" class="os-subtitle">Christine J. Charvet</h4>'
z['page_b0d7ce1d-32a5-4d9d-8a86-0b156060bec2_titlecreatedbycookbook'] = B['page_b0d7ce1d-32a5-4d9d-8a86-0b156060bec2_titlecreatedbycookbook'].replace('>Introduction<', '>引言<')
z['para-00001'] = '<p id="para-00001">对神经系统的研究，其活力源自对不同物种大脑与行为的考察。比较神经科学通过研究人类与非人动物，来理解跨物种的脑结构、功能、演化与发育。浏览神经科学领域的成果便可发现，多样的模式系统促成了我们今日对神经生物学的认识。例如，关于动作电位的大部分知识来自枪乌贼（Schwiening，2012）。霍奇金与赫胥黎因枪乌贼研究获诺贝尔奖，他们选择枪乌贼部分是因为其轴突相对粗大，便于研究。胡贝尔与维泽尔也因在猫身上的开创性工作获诺贝尔奖；选择猫是因为猫日常生活高度依赖敏锐视觉，对猫神经生物学的研究带来了视觉理解的突破（Daw，2009）。大鼠的应用则在学习与记忆的神经生物学领域催生了许多洞见；之所以选大鼠，是因为易于在实验室条件下研究，且能学会多种任务。除这些常规研究模型外，裸鼹鼠、蝙蝠和田鼠等具有独特适应与行为的物种，被用于探究行为与特化的基础。我们将涉及这些例子，并考察感觉生理学、回声定位、社会纽带形成与双亲照护的神经基础（Moss 与 Sinha，2003；Striedter，2005；Buffenstein 等，2012）。比较神经科学整合跨模式系统的发现，提炼出适用于多样物种的生物组织原理，同时增进对物种特异性适应的理解（Striedter，2016）。由于直接研究人类及部分动物存在伦理限制，比较神经科学家转而在一系列物种以及类器官中研究相关过程。</p>'
z['para-00003'] = '<p id="para-00003">研究多样物种之所以重要，是因为我们可以提炼出广泛适用于各生物系统的生物组织基本原理。除增进对物种多样性的认识外，本章还将聚焦于使人类脑相对于其他物种显得突出的特征。与许多其他哺乳动物相比，人脑有若干特征似乎独一无二。例如，人类大脑相对于许多其他物种而言较大；某些支持语言的神经结构似乎为人类独有；此外，相对于许多物种，人类寿命更长、延长。尽管这些特征看似人类特有，比较神经科学领域却一直存在分歧：研究有时侧重人与他种之间的差异，有时又侧重相似性。本章重现了这一主题。具体而言，我们讨论许多常被认为人类独有的特征，其实也能在其他物种中观察到。因此，寻找人类特有的神经特征至今仍是一个活跃的研究领域。</p>'
z['para-00004'] = '<p id="para-00004">在以下几节中，我们将概述比较神经科学的主题、方法与进路。讨论这些主题时，我们会涉及在不同生物组织层次（我们称为尺度）上探测到的发现。有些科学家聚焦微观尺度，关注基因表达或表观遗传修饰（即可能影响基因表达的 DNA 结构变化）等问题。另一些科学家关注中观尺度，即跨越细胞、组织与器官的层次，例如发育过程中的细胞迁移或细胞数量研究。还有一些科学家聚焦宏观尺度，考察器官或整个生物体。</p>'
save(slug, '引言', finish(z, d))
