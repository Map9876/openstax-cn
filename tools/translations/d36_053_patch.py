# -*- coding: utf-8 -*-
"""D36-053 语序、习语与残留英文后处理"""
import re, sys
sys.path.insert(0, 'tools/translations')
from d36_053_terms import TERM_ZH, LINK_ZH
from d36_053_gloss import BASIC
from d36_053_zh import ALL, cleanup, translate_tokens

# Exact sentence / clause overrides for the most common frames in this book
EXACT = {
 'By the end of this section, you will be able to:': '学完本节后，你将能够：',
 'After studying this chapter, you will be able to:': '学完本章后，你将能够：',
 'Learning Objectives': '学习目标',
 'Chapter Objectives': '本章目标',
 'Compare and contrast anatomy and physiology, including their specializations and methods of study':
   '比较解剖学与生理学的异同，包括各自的专门领域和研究方法',
 'Discuss the fundamental relationship between anatomy and physiology':
   '讨论解剖学与生理学之间的基本关系',
 'Describe the structure of the human body in terms of six levels of organization':
   '按六个结构层次描述人体的结构',
 'List the eleven organ systems of the human body and identify at least one organ and one major function of each':
   '列出人体的十一大器官系统，并指出每个系统至少一种器官及其一项主要功能',
 'Explain the importance of organization to the function of the human organism':
   '解释结构层次化对人体机能的重要性',
 'Distinguish between metabolism, anabolism, and catabolism':
   '区分新陈代谢、合成代谢与分解代谢',
 'Provide at least two examples of human responsiveness and human movement':
   '举出至少两个人类反应性与人类运动的例子',
 'Compare and contrast growth, differentiation, and reproduction':
   '比较生长、分化与生殖的异同',
 'Discuss the role of oxygen and nutrients in maintaining human survival':
   '讨论氧气与营养素在维持人类生存中的作用',
 'Explain why extreme heat and extreme cold threaten human survival':
   '解释极端高温与极端寒冷为何威胁人类生存',
 'Explain how the pressure exerted by gases and fluids influences human survival':
   '解释气体与液体施加的压力如何影响人类生存',
 'Discuss the role of homeostasis in healthy functioning':
   '讨论稳态在健康机能中的作用',
 'Contrast negative and positive feedback, giving one physiologic example of each mechanism':
   '对比负反馈与正反馈，并各举一个生理学实例',
 'Compare and contrast the three major planes of the body':
   '比较人体三大切面的异同',
 'standard reference position used for describing locations and directions':
   '用于描述人体位置与方位的标准参考姿势',
 'is the scientific study of the body’s structures': '是对人体结构进行科学研究',
}

# pattern-based Chinese syntactic frames (applied to full text nodes)
FRAMES = [
 (r'\bthe (?:structure|composition|function|organization|study|role|process|formation|movement|transport|control|regulation|development|growth|division|replication|synthesis|breakdown|exchange) of (?:the )?([A-Za-z][A-Za-z\s\-]+?)(?=[,.;:]|\s(?:is|are|was|were|and|or|that|which|in|by|to|as|with)\b|$)',
  lambda m: m.group(1) + '的' + translate_tokens(m.group(0).split(' of ')[0].split()[-1])),
]

# phrase-level word order fixes on Chinese output
ZH_RULES = [
 ('为科学的研究的', '是对……的科学研究'),
 ('的的研究', '的研究'),
 ('的的功能', '的功能'),
 ('的的结构', '的结构'),
 ('的的', '的'),
 ('于术语的', '按'),
 ('在……之间', '……之间'),
 ('区分在……之间', '区分'),
 ('比较与对比', '比较……与……的异同：'),
 ('作用的', '……的作用'),
 ('解释为何极端热与极端cold威胁', '解释极端高温与极端寒冷为何威胁'),
 ('解释如何压力exerted由', '解释由……施加的压力如何影响'),
 ('识别性质的水该制造其必需至生命', '识别水的性质及其对生命不可或缺的原因'),
 ('讨论作用的盐于身体functioning', '讨论盐在人体功能中的作用'),
 ('讨论作用的buffers于helping身体维持pH稳态', '讨论缓冲液如何帮助身体维持 pH 稳态'),
 ('识别四个类型的organic分子必需至人类functioning', '识别维持人体功能所必需的四类有机分子'),
 ('解释chemistrybehind碳的affinity为covalentlybonding于organic化合物', '解释碳在有机化合物中形成共价键的化学亲和力'),
 ('提供例的三个类型的carbohydrates', '举出三类碳水化合物的例子'),
 ('描述结构的蛋白质', '描述蛋白质的结构'),
 ('识别四个types的lipids', '识别四类脂质'),
 ('解释如何组成', '解释如何组成'),
 ('描述结构的细胞膜', '描述细胞膜的结构'),
 ('解释作用的', '解释……的作用'),
 ('讨论重要性的', '讨论……的重要性'),
 ('为重要的', '很重要'),
 ('为必需的', '是必需的'),
 ('为可用的', '可用'),
 ('为不同的', '不同'),
 ('为相同的', '相同'),
 ('为已知的', '称为'),
 ('为称为', '称为'),
 ('称为为', '称为'),
 ('至形成', '形成'),
 ('至产生', '产生'),
 ('至导致', '导致'),
 ('至维持', '维持'),
 ('至提供', '提供'),
 ('至允许', '使'),
 ('至确保', '确保'),
 ('至防止', '防止'),
 ('至促进', '促进'),
 ('至完成', '完成'),
 ('至描述', '描述'),
 ('至识别', '识别'),
 ('至解释', '解释'),
 ('至理解', '理解'),
 ('至控制', '控制'),
 ('至调节', '调节'),
 ('至决定', '决定'),
 ('至测量', '测量'),
 ('至观察', '观察'),
 ('由……组成', '由……组成'),
 ('与与', '与'),
 ('及及', '及'),
 ('于于', '于'),
 ('为为', '为'),
 ('是是', '是'),
 ('在在', '在'),
 ('至至', '至'),
 ('由由', '由'),
 ('对对', '对'),
 ('了了', '了'),
 ('，,', '，'),
 ('。。', '。'),
 ('；;', '；'),
 ('：:', '：'),
 ('？？', '？'),
 (',', '，'),
 (':', '：'),
 ('(', '（'),
 (')', '）'),
 (';', '；'),
 ('?', '？'),
 ('!', '！'),
]

def polish(s):
    """Polish translated HTML: fill remaining English words, fix punctuation/order."""
    # First protect tags and math
    parts = re.split(r'(<[^>]+>|<math[\s\S]*?</math>)', s)
    out = []
    for p in parts:
        if p.startswith('<') or not p.strip():
            out.append(p)
            continue
        # direct exact replacements
        z = p
        for a, b in ZH_RULES:
            if a in z:
                z = z.replace(a, b)
        z = cleanup(z)
        out.append(z)
    return ''.join(out)
