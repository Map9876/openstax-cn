# -*- coding: utf-8 -*-
"""D36-109 整句/长短语人工精译与中文清理（最长优先匹配）。"""
import re

SENTENCES = [
 ('Connection for AP ®  Courses', '与 AP® 课程的联系'),
 ('Connection for AP® Courses', '与 AP® 课程的联系'),
 ('Science Practice Connection for AP®\xa0Courses', '与 AP® 课程科学实践的联系'),
 ('Everyday Connection for AP®\xa0Courses', '与 AP® 课程的生活联系'),
 ('Test Prep for AP®\xa0Courses', 'AP® 课程备考'),
 ('In this section, you will explore the following question:', '在本节中，你将探索以下问题：'),
 ('In this section, you will explore the following questions:', '在本节中，你将探索以下问题：'),
 ('In this section you will explore the following questions:', '在本节中，你将探索以下问题：'),
 ('Information presented and the examples highlighted in the section support concepts outlined in Big Idea 3 of the AP ® Biology Curriculum Framework.',
  '本节呈现的信息与突出实例支持 AP® 生物学课程框架中大观念 3 所概述的概念。'),
 ('Information presented and the examples highlighted in the section support concepts outlined in Big Idea 1 of the AP ® Biology Curriculum Framework.',
  '本节呈现的信息与突出实例支持 AP® 生物学课程框架中大观念 1 所概述的概念。'),
 ('Information presented and the examples highlighted in the section support concepts outlined in Big Idea 2 of the AP ® Biology Curriculum Framework.',
  '本节呈现的信息与突出实例支持 AP® 生物学课程框架中大观念 2 所概述的概念。'),
 ('The AP ® Learning Objectives listed in the Curriculum Framework provide a transparent foundation for the AP ® Biology course, an inquiry-based laboratory experience, instructional activities, and AP ® exam questions.',
  '课程框架中列出的 AP® 学习目标为 AP® 生物学课程、探究式实验、教学活动与 AP® 考试题目提供了清晰的基础。'),
 ('The Learning Objectives listed in the Curriculum Framework provide a transparent foundation for the AP ® Biology course, an inquiry-based laboratory experience, instructional activities, and AP ® exam questions.',
  '课程框架中列出的学习目标为 AP® 生物学课程、探究式实验、教学活动与 AP® 考试题目提供了清晰的基础。'),
 ('A Learning Objective merges required content with one or more of the seven Science Practices.',
  '学习目标将必学内容与七项科学实践中的一项或多项相结合。'),
 ('The Science Practice Challenge Questions contain additional test questions for this section that will help you prepare for the AP exam.',
  '「科学实践挑战题」包含本节的补充试题，帮助你备考 AP® 考试。'),
 ('Big Idea 1 The process of evolution drives the diversity and unity of life.',
  '大观念 1 演化过程驱动生命的多样性与统一性。'),
 ('Big Idea 2 Biological systems utilize free energy and molecular building blocks to grow, to reproduce, and to maintain dynamic homeostasis.',
  '大观念 2 生物系统利用自由能与分子构件实现生长、繁殖并维持动态稳态。'),
 ('Big Idea 3 Living systems store, retrieve, transmit and respond to information essential to life processes.',
  '大观念 3 生命系统储存、提取、传递并响应对生命过程至关重要的信息。'),
 ('Enduring Understanding 1.B Organisms are linked by lines of descent from common ancestry.',
  '持久理解 1.B 生物体通过共同祖先的血统传承而相互关联。'),
 ('Enduring Understanding 3.A Heritable information provides for continuity of life.',
  '持久理解 3.A 可遗传的信息保证了生命的连续性。'),
 ('Essential Knowledge 3.A.1 DNA, and in some cases RNA, is the primary source of heritable information.',
  '必备知识 3.A.1 DNA（某些情况下为 RNA）是可遗传信息的主要来源。'),
 ('Science Practice 1.1 The student can create representations and models of natural or man-made phenomena and systems in the domain.',
  '科学实践 1.1 学生能够就该领域内的自然或人造现象与系统构建表征和模型。'),
 ('Science Practice 1.4 The student can use representations and models to analyze situations or solve problems qualitatively and quantitatively.',
  '科学实践 1.4 学生能够运用表征与模型定性和定量地分析情境或解决问题。'),
 ('Science Practice 3.1 The student can pose scientific questions.', '科学实践 3.1 学生能够提出科学问题。'),
 ('Science Practice 4.1 The student can justify the selection of the kind of data needed to answer a particular scientific question.',
  '科学实践 4.1 学生能够说明为回答特定科学问题所需数据种类的选择理由。'),
 ('Science Practice 5.1 The student can analyze data to identify patterns or relationships.',
  '科学实践 5.1 学生能够分析数据以识别模式或关系。'),
 ('Science Practice 6.2 The student can construct explanations of phenomena based on evidence produced through scientific practices.',
  '科学实践 6.2 学生能够基于科学实践产生的证据对现象作出解释。'),
 ('Science Practice 6.4 The student can make claims and predictions about natural phenomena based on scientific theories and models.',
  '科学实践 6.4 学生能够基于科学理论与模型对自然现象作出论断与预测。'),
 ('Science Practice 6.5 The student can evaluate alternative scientific explanations.',
  '科学实践 6.5 学生能够评价替代性的科学解释。'),
 ('Science Practice 7.1 The student can connect concepts in and across domain(s) to generalize or extrapolate in and/or across enduring understandings and/or big ideas.',
  '科学实践 7.1 学生能够联系领域内及跨领域的概念，在持久理解和/或大观念之内及之间进行归纳或外推。'),
 ('Science Practice 7.2 The student can connect concepts in and across domain(s) to generalize or extrapolate in and/or across enduring understandings and/or big ideas.',
  '科学实践 7.2 学生能够联系领域内及跨领域的概念，在持久理解和/或大观念之内及之间进行归纳或外推。'),
 ('(credit: modification of work by ', '（来源：'),
 ('(credit: ', '（来源：'),
]

OVERRIDE = [
 ('AP ®', 'AP®'), ('AP®®', 'AP®'),
 ('NAD⁺⁺', 'NAD⁺'), ('NADP⁺⁺', 'NADP⁺'),
 ('与 AP® 课程的联系 ® 课程', '与 AP® 课程的联系'),
 ('NAD⁺<sup>+</sup>', 'NAD⁺'), ('NADP⁺<sup>+</sup>', 'NADP⁺'),
]

RULES = [
 ('由于所示在表中', '如表所示'), ('由于所示在表', '如表所示'),
 ('由于所示在中 tables', '如表所示'), ('由于所示在 tables', '如表所示'),
 ('由于曾是此前 stated', '如前所述'), ('如前 stated', '如前所述'),
 ('由于我们 learned', '如我们所知'), ('由于我们 explored', '如我们所探讨的'),
 ('低于需氧的条件', '在有氧条件下'), ('低于无氧的条件', '在无氧条件下'),
 ('在有氧 conditions', '在有氧条件下'), ('在无氧 conditions', '在无氧条件下'),
 ('氧不是现存的', '没有氧气'), ('氧是不可获得的', '没有氧气'),
 ('……是什么根本的差异在之间', '……有何根本区别'),
 ('……是什么 relevance 的', '……与……有何关联'),
 ('……是什么', '……是什么'), ('……有哪些', '……有哪些'), ('……如何', '……如何'),
 ('当……时', '当……时'), ('……被', '……被'),
 ('在……之中', '在……之中'), ('在……之间', '在……之间'),
 ('……的该', '……的'), ('……的', '……的'),
 ('……中', '……中'), ('……上', '……上'), ('……下', '……下'),
 ('……之内', '……之内'), ('……期间', '……期间'),
 ('……形式', '……形式'), ('……水平', '……水平'),
 ('……之一', '……之一'), ('……的一部分', '……的一部分'),
 ('至控制', '以控制'), ('至测量', '以测量'), ('至确定', '以确定'),
 ('至解释', '以解释'), ('至观察', '以观察'), ('至发现', '以发现'),
 ('至测试', '以检验'), ('至获得', '以获得'), ('至保持', '以保持'),
 ('至使', '以使'), ('至产生', '以产生'), ('至传递', '以传递'),
 ('至接受', '以接受'), ('至附着', '以附着'), ('至结合', '以结合'),
 ('至进入', '以进入'), ('至形成', '以形成'), ('至构建', '以构建'),
 ('至包括', '以包括'), ('至允许', '以允许'), ('至支持', '以支持'),
 ('至促进', '以促进'), ('至减少', '以减少'), ('至增加', '以增加'),
 ('至提高', '以提高'), ('至避免', '以避免'), ('至防止', '以防止'),
 ('至保护', '以保护'), ('至维持', '以维持'), ('至提供', '以提供'),
 ('至完成', '以完成'), ('至实现', '以实现'), ('至导致', '以导致'),
 ('使用至', '用于'), ('需要至', '需要'), ('能够至', '能够'),
 ('允许至', '允许'), ('导致至', '导致'), ('相似至', '类似于'),
 ('相关至', '与……相关'), ('贡献至', '有助于'), ('导致至', '导致'),
 ('被使用至', '被用于'), ('被用于至', '被用于'),
 ('讨论与学生', '与学生讨论'),
 ('顶部离开的细胞 reads:', '左上角单元格内容为：'),
 ('顶部正好细胞 reads:', '右上角单元格内容为：'),
 ('第二离开的细胞 reads:', '第二行左侧单元格内容为：'),
 ('第二正好细胞 reads:', '第二行右侧单元格内容为：'),
 ('第三离开的细胞 reads:', '第三行左侧单元格内容为：'),
 ('第三正好细胞 reads:', '第三行右侧单元格内容为：'),
 ('第四离开的细胞 reads:', '第四行左侧单元格内容为：'),
 ('第四正好细胞 reads:', '第四行右侧单元格内容为：'),
 ('表与二 columns 与四 rows. 顶部离开的细胞 reads:', '表格含两列四行。左上角单元格内容为：'),
 ('此 ', '此'), ('的该', '的'), ('该该', '该'),
 ('与与', '与'), ('在在', '在'), ('是是', '是'), ('为为', '为'),
 ('的的', '的'), ('于于', '于'), ('和和', '和'),
 ('是否是否', '是否'), ('是否是', '是'), ('是否不', '不'),
 ('如何许多', '多少'), ('如何多', '有多少'), ('如何远', '有多远'),
 ('如何大', '有多大'), ('如何长', '有多长'), ('如何我们', '我们如何'),
 ('于在', '在'), ('于与', '与'), ('至至', '至'), ('由由', '由'),
 ('是位于', '位于'), ('是由', '由'), ('是可见于', '可见于'),
 ('是 由', '由'), ('是 在', '在'), ('是 与', '与'),
 ('被 称为', '称为'), ('被 激活', '被激活'), ('被 释放', '被释放'),
 ('被 使用', '被使用'), ('被 发现', '被发现'), ('被 运输', '被运输'),
 ('被 分泌', '被分泌'), ('被 吸收', '被吸收'), ('被 感染', '被感染'),
 ('大约约', '约'), ('是约', '约为'), ('一另一', '另一个'),
 ('一相同', '相同'), ('作为 一', '作为一种'),
]
RULES.sort(key=lambda x: -len(x[0]))

def cleanup(s):
    for a, b in OVERRIDE:
        s = s.replace(a, b)
    for a, b in RULES:
        s = s.replace(a, b)
    s = re.sub(r'(?<=[\u4e00-\u9fff])\.(?=\s|$)', '。', s)
    s = re.sub(r'(?<=[\u4e00-\u9fff])\?', '？', s)
    s = re.sub(r'(?<=[\u4e00-\u9fff])\!', '！', s)
    s = re.sub(r'(?<=[\u4e00-\u9fff]):(?=\s|$)', '：', s)
    s = re.sub(r' +([，。；：、！？）])', r'\1', s)
    s = re.sub(r'([，。；：、！？（]) +', r'\1', s)
    s = re.sub(r'(?<=[\u4e00-\u9fff]) +(?=[\u4e00-\u9fff])', '', s)
    s = re.sub(r'([，。；：、！？）])\1+', r'\1', s)
    s = s.replace('AP®®', 'AP®').replace('AP ®', 'AP®')
    return s
