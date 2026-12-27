# -*- coding: utf-8 -*-
"""D36-104 短语与句法改写（题型、AP 标准、定义句）。"""
import re
from d36_104_terms import TERMS
from d36_104_headings import HEADINGS, LABELS

PHRASE = {
 'by the end of this section, you will be able to':'学完本节后，你将能够：',
 'by the end of this chapter, you will be able to':'学完本章后，你将能够：',
 'which of the following statements is false':'以下哪项陈述是错误的',
 'which of the following statements is true':'以下哪项陈述是正确的',
 'which of the following statements best':'以下哪项陈述最能',
 'which of the following is not':'以下哪项不是',
 'which of the following are not':'以下哪些不是',
 'which of the following is best':'以下哪项最',
 'which of the following is':'以下哪项是',
 'which of the following are':'以下哪些是',
 'which of the following':'以下哪项',
 'which of these':'以下哪项',
 'what is the difference between':'……与……有何区别',
 'what is the':'……是什么？',
 'what are the':'……有哪些？',
 'what is':'……是什么？',
 'what are':'……有哪些？',
 'why is':'为什么', 'why does':'为什么', 'why do':'为什么',
 'how does':'……如何', 'how do':'……如何', 'how many':'多少', 'how much':'多少',
 'define':'定义', 'explain why':'解释为何', 'explain how':'解释……如何',
 'explain':'解释', 'describe how':'描述……如何', 'describe':'描述',
 'compare and contrast':'比较……与……的异同', 'distinguish between':'区分',
 'discuss':'讨论', 'identify':'指出', 'list':'列出',
 'true or false':'判断正误',
 'in addition to':'除……外', 'in the form of':'以……形式',
 'in response to':'响应', 'in the presence of':'在……存在时',
 'in the absence of':'在缺乏……的情况下', 'in the case of':'在……情况下',
 'in terms of':'就……而言', 'with the exception of':'除……外',
 'as a result of':'由于', 'as a result':'因此', 'on the other hand':'另一方面',
 'at the same time':'同时', 'in other words':'换句话说',
 'for example':'例如', 'such as':'例如', 'in general':'一般而言',
 'in particular':'尤其', 'in contrast':'相比之下', 'by contrast':'相比之下',
 'in fact':'事实上', 'of course':'当然', 'as well as':'以及',
 'rather than':'而非', 'instead of':'而非', 'because of':'由于', 'due to':'由于',
 'in order to':'为了', 'lead to':'导致', 'leads to':'导致',
 'result in':'导致', 'results in':'导致', 'consists of':'由……组成',
 'consist of':'由……组成', 'composed of':'由……组成', 'made up of':'由……组成',
 'is called':'称为', 'are called':'称为', 'is known as':'称为',
 'are known as':'称为', 'referred to as':'称为', 'is defined as':'定义为',
 'more than':'多于', 'less than':'少于', 'at least':'至少', 'at most':'至多',
 'up to':'多达', 'one of the':'……之一', 'a number of':'若干',
 'a variety of':'多种', 'the majority of':'大多数', 'the rest of':'其余的',
 'according to':'根据', 'compared to':'与……相比', 'compared with':'与……相比',
 'similar to':'类似于', 'different from':'不同于', 'regardless of':'不论',
 'and so on':'等等', 'that is to say':'也就是说',
 'is located in':'位于', 'are located in':'位于', 'is found in':'可见于',
 'are found in':'可见于', 'is used to':'用于', 'are used to':'用于',
 'is responsible for':'负责', 'are responsible for':'负责',
 'is composed of':'由……组成', 'are composed of':'由……组成',
 'is made up of':'由……组成', 'is a type of':'是一种', 'is a kind of':'是一种',
 'part of':'……的一部分', 'a part of':'……的一部分',
 'the number of':'……的数目', 'the amount of':'……的量',
 'the level of':'……的水平', 'the concentration of':'……的浓度',
 'the function of':'……的功能', 'the structure of':'……的结构',
 'the surface of':'……的表面', 'the walls of':'……的壁',
 'the movement of':'……的运动', 'the diffusion of':'……的扩散',
 'the transport of':'……的运输', 'the exchange of':'……的交换',
 'the production of':'……的生成', 'the release of':'……的释放',
 'the binding of':'……的结合', 'the presence of':'……的存在',
 'the absence of':'……的缺乏', 'the formation of':'……的形成',
 'the breakdown of':'……的分解', 'the ability to':'……的能力',
 'the site of':'……的部位', 'the result of':'……的结果',
 'the cause of':'……的原因', 'as a consequence':'因而',
 'by means of':'通过', 'in addition':'此外', 'does not':'不',
 'do not':'不', 'did not':'未', 'cannot':'无法', 'is not':'不是',
 'are not':'不是', 'there is':'存在', 'there are':'存在',
 'it is':'这是', 'they are':'它们是', 'that is':'即',
 'takes place':'发生', 'take place':'发生', 'taking into account':'考虑到',
 'carbon dioxide':'二氧化碳', 'sulfur dioxide':'二氧化硫',
 'hydrogen sulfide':'硫化氢', 'sulfuric acid':'硫酸',
 'nitric acid':'硝酸', 'phosphoric acid':'磷酸', 'carbonic acid':'碳酸',
 'lactic acid':'乳酸', 'acetic acid':'乙酸', 'citric acid':'柠檬酸',
 'fatty acid':'脂肪酸', 'amino acid':'氨基酸', 'nucleic acid':'核酸',
 'big idea':'大观念', 'enduring understanding':'持久理解',
 'essential knowledge':'必备知识', 'science practice':'科学实践',
 'learning objective':'学习目标', 'ap biology curriculum framework':'AP® 生物学课程框架',
 'curriculum framework':'课程框架', 'science practice challenge questions':'科学实践挑战题',
 'test prep for ap':'AP® 课程备考', 'connection for ap':'与 AP® 课程的联系',
 'teacher support':'教师支持', 'link to learning':'拓展学习',
 'visual connection':'视觉联系', 'evolution connection':'演化联系',
 'career connection':'职业联系', 'everyday connection':'生活联系',
 'plasma membrane':'质膜', 'plasma membranes':'质膜',
 'cell membrane':'细胞膜', 'cell membranes':'细胞膜',
 'phospholipid bilayer':'磷脂双分子层', 'lipid bilayer':'脂质双分子层',
 'fluid mosaic model':'流动镶嵌模型', 'concentration gradient':'浓度梯度',
 'electrochemical gradient':'电化学梯度', 'proton gradient':'质子梯度',
 'sodium-potassium pump':'钠钾泵', 'active transport':'主动运输',
 'passive transport':'被动运输', 'bulk transport':'批量运输',
 'facilitated diffusion':'协助扩散', 'facilitated transport':'协助运输',
 'simple diffusion':'简单扩散', 'receptor-mediated endocytosis':'受体介导的胞吞',
 'cellular respiration':'细胞呼吸', 'aerobic respiration':'需氧呼吸',
 'anaerobic respiration':'厌氧呼吸', 'oxidative phosphorylation':'氧化磷酸化',
 'substrate-level phosphorylation':'底物水平磷酸化',
 'electron transport chain':'电子传递链', 'citric acid cycle':'柠檬酸循环',
 'krebs cycle':'克雷布斯循环', 'glycolysis':'糖酵解',
 'acetyl coa':'乙酰辅酶 A', 'coenzyme a':'辅酶 A',
 'atp synthase':'ATP 合酶', 'atp yield':'ATP 产量',
 'adenosine triphosphate':'腺苷三磷酸', 'adenosine diphosphate':'腺苷二磷酸',
 'free energy':'自由能', 'activation energy':'活化能',
 'kinetic energy':'动能', 'potential energy':'势能',
 'first law of thermodynamics':'热力学第一定律',
 'second law of thermodynamics':'热力学第二定律',
 'law of thermodynamics':'热力学定律',
 'extracellular matrix':'细胞外基质', 'intercellular junction':'细胞间连接',
 'intercellular junctions':'细胞间连接', 'tight junction':'紧密连接',
 'tight junctions':'紧密连接', 'gap junction':'间隙连接',
 'gap junctions':'间隙连接', 'cell wall':'细胞壁',
 'rough endoplasmic reticulum':'粗面内质网',
 'smooth endoplasmic reticulum':'光面内质网',
 'endoplasmic reticulum':'内质网', 'golgi apparatus':'高尔基体',
 'mitochondrial matrix':'线粒体基质', 'intermembrane space':'膜间隙',
 'outer mitochondrial membrane':'线粒体外膜', 'inner mitochondrial membrane':'线粒体内膜',
 'phosphate group':'磷酸基团', 'hydroxyl group':'羟基',
 'carboxyl group':'羧基', 'amino group':'氨基',
 'hydrogen ion':'氢离子', 'hydroxide ion':'氢氧根离子',
 'sodium ion':'钠离子', 'potassium ion':'钾离子',
 'calcium ion':'钙离子', 'chloride ion':'氯离子',
 'red blood cell':'红细胞', 'red blood cells':'红细胞',
 'white blood cell':'白细胞', 'white blood cells':'白细胞',
 'membrane protein':'膜蛋白', 'membrane proteins':'膜蛋白',
 'transport protein':'转运蛋白', 'transport proteins':'转运蛋白',
 'channel protein':'通道蛋白', 'channel proteins':'通道蛋白',
 'carrier protein':'载体蛋白', 'carrier proteins':'载体蛋白',
 'integral protein':'整合蛋白', 'integral proteins':'整合蛋白',
 'peripheral protein':'外周蛋白', 'peripheral proteins':'外周蛋白',
 'water molecule':'水分子', 'water molecules':'水分子',
 'energy source':'能量来源', 'energy consumption':'能量消耗',
 'energy-releasing':'放能的', 'energy-requiring':'需能的',
 'energy-storing':'储能的', 'energy-carrying':'携带能量的',
 'high-energy':'高能的', 'low-energy':'低能的',
 'carbon dioxide molecule':'二氧化碳分子',
 'united states':'美国', 'united states of america':'美国',
}

# 形态派生：由核心术语表自动补全复数、过去式与进行时
def _derive():
    out = {}
    for k, v in TERMS.items():
        if not re.fullmatch(r"[a-z][a-z\- ]+", k):
            continue
        if k.endswith('y') and len(k) > 2:
            out[k[:-1] + 'ies'] = v
        elif not k.endswith(('s','x','ch','sh','z')):
            out[k + 's'] = v
        else:
            out[k + 'es'] = v
        if not k.endswith('e'):
            out[k+'ed'] = v
            out[k+'ing'] = v
        else:
            out[k+'d'] = v
            out[k[:-1]+'ing'] = v
        out[k+'al'] = v
        out[k+'ly'] = v
    return out

DERIVED = _derive()
ALL_PHRASE = dict(PHRASE)
ALL_PHRASE.update(DERIVED)
PHRASE_KEY = sorted([k for k in ALL_PHRASE if re.search(r'[A-Za-z]', k)],
                    key=lambda k: (-len(k.split()), -len(k), k))
PHRASE_TOK = [[w.lower() for w in k.split()] for k in PHRASE_KEY]
PHRASE_RE = re.compile(r'\b(' + '|'.join(re.escape(k) for k in sorted(PHRASE.keys(), key=len, reverse=True)) + r')\b', re.I)
SENTENCE = []
