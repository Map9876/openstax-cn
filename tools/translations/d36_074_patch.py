# -*- coding: utf-8 -*-
"""D36-074 句法与措辞修订：消除逐词硬译、修正人以('may')等误译。"""
import re, sys
sys.path.insert(0, 'tools/translations')
import d36_074_zh as Z
import d36_074_zh as _Z0
BASE_TRANSLATE = _Z0.translate
import d36_074_terms as T
from d36_071_terms import PHRASES as BASE_PHRASES_TERMS
import d36_074_terms as T
from d36_071_terms import PHRASES as BASE_PHRASES

# 修正 ALL 中干扰句法的条目（不改变原文件也可）
Z.ALL.update({
 'may':'可能','might':'可能','May':'5 月',
 'galaxy':'星系','Galaxy':'银河系',
 'a':'','an':'','A':'','the':'',
 'building blocks':'构成单元','building':'建筑','blocks':'单元',
 'block':'单元','approach':'方法','close':'接近','field':'领域',
 'school':'学校','schools':'学校','study':'研究','studying':'学习',
 'natural':'自然的','physical':'物理的','body':'天体','bodies':'天体',
 'special':'特殊的','position':'位置','principle':'原理',
 'accounted':'解释','arose':'产生','rose':'上升','drive':'驱动','driving':'驱动',
 'fate':'命运','field':'领域','working':'工作','work':'工作',
 'deal':'处理','dealing':'处理','familiar':'熟悉的','convert':'换算',
 'conversion':'换算','multiply':'乘','division':'除法','subtraction':'减法',
 'addition':'加法','multiplication':'乘法','exponent':'指数','digit':'数字',
 'decimal':'小数','point':'点','power':'幂','powers':'幂',
 'left':'左侧','right':'右侧','rest':'其余','places':'位数','place':'位',
 'carried':'进行','carry':'进行','along':'沿','alone':'单独',
 'sky':'天空','night':'夜晚','network':'网络','magazine':'杂志',
 'finder':'查询工具','share':'分享','speakers':'演讲者','educate':'教育',
 'public':'公众','professional':'专业的','amateur':'业余的','umbrella':'伞形',
 'newsletter':'通讯','education':'教育','office':'办公室','materials':'材料',
 'society':'学会','societies':'学会','league':'联盟',
 'sights':'景观','sounds':'声音','audio':'音频','video':'视频',
 'software':'软件','electronic':'电子的','app':'应用程序','apps':'应用程序',
 'trick':'技巧','tricks':'技巧','skills':'技能','skill':'技能',
 'math':'数学','grades':'年级','colleges':'大学','universities':'大学',
 'highlight':'重点','notes':'笔记','language':'语言','library':'图书馆',
 'guide':'指南','guides':'指南','tip':'提示','tips':'提示',
 'textbook':'教科书','chapter':'章','section':'节','homework':'作业',
 'assignment':'作业','exam':'考试','quiz':'测验','lecture':'讲座',
 'practice':'练习','review':'复习','memorize':'记忆','understanding':'理解',
 'questions':'问题','problem':'问题','problems':'问题','answer':'答案',
 'answers':'答案','exercise':'练习','exercises':'练习','solution':'解答',
 'instructor':'教师','professor':'教授','professors':'教授','student':'学生',
 'students':'学生','teacher':'教师','class':'课程','course':'课程','time':'时间',
 'effort':'努力','efforts':'努力','advice':'建议',' habits':'习惯',
 'curiosity':'好奇心','questions':'问题','images':'图像','image':'图像',
 'websites':'网站','website':'网站','resources':'资源','resource':'资源',
 'explore':'探索','exploring':'探索','available':'可获得的','free':'免费的',
 'download':'下载','downloading':'下载','copyrighted':'受版权保护的',
 'commercial':'商业的','popular-level':'普及级','nontechnical':'非技术性的',
 'outreach':'外展','advocacy':'倡导','publicity':'宣传','announcing':'发布',
 'founded':'创立','hosting':'主办','community':'社群','organizations':'组织',
 'hobbyists':'爱好者','stargazing':'观星','smartphones':'智能手机',
 'tablets':'平板电脑','telescopes':'望远镜','binoculars':'双筒望远镜',
 'stores':'商店','purchase':'购买','cost':'费用','costs':'成本',
 'inexpensive':'廉价的','expensive':'昂贵的',
})
Z.PHRASE_KEY = sorted([k for k in Z.ALL if (' ' in k or '–' in k or '—' in k or '’' in k) and re.search(r'[A-Za-z]', k)], key=lambda k: (-len(k), k))
Z.WORD_KEY = sorted([k for k in Z.ALL if not (' ' in k or '–' in k or '—' in k or '’' in k) and re.search(r'[A-Za-z]', k)], key=lambda k: (-len(k), k))

# 逐句改写：在分词翻译之前按英文模式替换为自然中文
SENTENCE = [
 (r'^By the end of this section, you will be able to:$', '学完本节后，你将能够：'),
 (r'^By the end of this chapter, you will be able to:$', '学完本章后，你将能够：'),
 (r'^Describe the chemical building blocks required for life', '描述生命所需的化学构成单元'),
 (r'^Describe the molecular systems and processes driving the origin and evolution of life$', '描述驱动生命起源与演化的分子系统与过程'),
 (r'^Describe the characteristics of a habitable environment$', '描述宜居环境的特征'),
 (r'^Describe some of the extreme conditions on Earth, and explain how organisms have adapted to these conditions$', '描述地球上的一些极端环境，并解释生物如何适应这些条件'),
 (r'^Describe two important properties of the universe that the simple Big Bang model cannot explain$', '描述简单大爆炸模型无法解释的宇宙的两项重要性质'),
 (r'^Explain why these two characteristics of the universe can be accounted for if there was a period of rapid expansion \(inflation\) of the universe just after the Big Bang$', '解释若大爆炸之后宇宙经历过一段快速膨胀（暴胀）时期，为何能说明宇宙的这两项特征'),
 (r'^Name the four forces that control all physical processes in the universe$', '列举控制宇宙中所有物理过程的四种基本相互作用'),
 (r'^The hot Big Bang model that we have been describing is remarkably successful\.', '我们一直描述的热大爆炸模型非常成功。'),
 (r'It accounts for the expansion of the universe, explains the observations of the CMB, and correctly predicts the abundances of the light elements\.', '它解释了宇宙膨胀、宇宙微波背景的观测结果，并正确预言了轻元素的丰度。'),
 (r'As it turns out, this model also predicts that there should be exactly three types of neutrinos in nature, and this prediction has been confirmed by experiments with high-energy accelerators\.', '事实证明，该模型还预言自然界应恰好存在三种中微子，这一预言已由高能加速器实验证实。'),
 (r'We cannot explain just yet, however\.', '然而，我们目前仍无法解释这一点。'),
 (r'why the density of the universe is equal to the critical density', '为什么宇宙的密度恰好等于临界密度'),
 (r'why the universe is balanced so precisely on the knife edge of the critical density', '为什么宇宙如此精确地处于临界密度的刀刃之上'),
 (r'why the night sky is dark', '为什么夜空是暗的'),
 (r'In scientific notation, we generally agree to have only one number to the left of the decimal point\.', '在科学记数法中，我们约定小数点左侧只保留一位数字。'),
 (r'To change 965 to proper form, we must make it 9\.65 and then keep track of the change we have made\.', '要把 965 化为规范形式，需改写为 9.65，并记录所做的变动。'),
 (r'The reason we call this powers-of-ten notation is that our counting system is based on increases of ten', '之所以称其为十的幂记数法，是因为我们的计数体系以十为基数递增'),
 (r'Throughout the textbook, we suggest useful resources for students on the specific topics in a given chapter\.', '全书各章中，我们为学生推荐了与特定主题相关的实用资源。'),
 (r'Here, we offer some websites for exploring astronomy in general', '这里列出一些用于总体探索天文学的网站'),
 (r'Amateur Astronomy Clubs\.', '业余天文社团。'),
 (r'In most large cities and a number of rural areas, there are amateur astronomy clubs', '在多数大城市和不少乡村地区都有业余天文社团'),
 (r'where those interested in the hobby of astronomy gather to observe the sky, share telescopes, hear speakers, and help educate the public about the night sky', '对天文有兴趣的人聚在一起观测天空、共享望远镜、聆听讲座，并向公众普及夜空知识'),
 (r'Composed mainly of professional astronomers\.', '主要由专业天文学家组成。'),
 (r'Scientists today take a multidisciplinary approach to studying the origin, evolution, distribution, and ultimate fate of life in the universe', '如今的科学家以跨学科方法研究宇宙中生命的起源、演化、分布与最终命运'),
 (r'Astrobiology brings together astronomers, planetary scientists, chemists, geologists, and biologists', '天体生物学汇聚了天文学家、行星科学家、化学家、地质学家和生物学家'),
 (r'While no unambiguous evidence for life has yet been found anywhere beyond Earth', '尽管迄今尚未在地球之外发现明确无误的生命证据'),
 (r'life’s chemical building blocks have been detected in a wide range of extraterrestrial environments', '但已在多种地外环境中探测到构成生命的化学单元'),
 (r'Clearly the early Earth itself produced some of the molecular building blocks of life\.', '显然，早期地球自身就产生了部分构成生命的分子单元。'),
 (r'Since the early 1950s, scientists have tried to duplicate in their laboratories the chemical pathways that led to life on our planet\.', '自 20 世纪 50 年代初以来，科学家一直试图在实验室中重现导致地球生命出现的化学途径。'),
 (r'One of the most interesting results of modern radio astronomy has been the discovery of organic molecules in giant clouds of gas and dust between stars\.', '现代射电天文学最有趣的成果之一，是在星际巨型气体与尘埃云中发现了有机分子。'),
 (r'In the same way that', '正如'),
 (r'On the other hand', '另一方面'),
 (r'For example', '例如'),
 (r'In fact', '事实上'),
 (r'In addition', '此外'),
 (r'In other words', '换句话说'),
 (r'As a result', '因此'),
 (r'at the same time', '同时'),
 (r'Let us', '让我们'),
 (r'^We not explain just yet, however\.$', '然而，我们目前仍无法解释这一点。'),
]

def sent_translate(s0):
    s = s0.replace('’t ', 'not ').replace("'t ", 'not ')
    s = s.replace('Let’s', 'Let us').replace('let’s', 'let us').replace("Let's", 'Let us').replace("let's", 'let us')
    s = s.replace('Let s', 'Let us').replace('let s', 'let us')
    # 先做句法与固定译法替换（在英文原文上）
    for k, v in [('The hot Big Bang model that we have been describing is remarkably successful.', '我们一直描述的热大爆炸模型非常成功。'), ('Describe two important properties of the universe that the simple Big Bang model cannot explain', '描述简单大爆炸模型无法解释的宇宙的两项重要性质'), ('in detail', '详细地'), ('more detail', '更详细'), ('for example', '例如'),
                 ('in general', '总体上'), ('on the other hand', '另一方面'),
                 ('in other words', '换句话说'), ('as a result', '因此'),
                 ('in addition', '此外'), ('at least', '至少'), ('more than', '超过'),
                 ('less than', '少于'), ('such as', '例如'), ('according to', '根据'),
                 ('because of', '由于'), ('due to', '由于'), ('instead of', '而不是'),
                 ('along with', '连同'), ('together with', '与……一起'),
                 ('the same as', '与……相同'), ('similar to', '类似于'),
                 ('different from', '不同于'), ('one of the', '……之一'),
                 ('part of', '……的一部分'), ('a number of', '若干'),
                 ('a kind of', '一种'), ('a type of', '一类'), ('a series of', '一系列'),
                 ('a variety of', '多种'), ('a pair of', '一对'), ('a function of', '……的函数'),
                 ('on Earth', '在地球上'), ('on Mars', '在火星上'),
                 ('in the universe', '在宇宙中'), ('in our Galaxy', '在银河系中'),
                 ('in the Solar System', '在太阳系中'), ('of the universe', '宇宙的'),
                 ('of the Earth', '地球的'), ('of the Sun', '太阳的'),
                 ('the universe', '宇宙'), ('the Sun', '太阳'), ('the Earth', '地球'),
                 ('the Moon', '月球'), ('the Milky Way', '银河系'),
                 ('cosmic microwave background (CMB)', '宇宙微波背景（CMB）'),
                 ('CMB', '宇宙微波背景'), ('the Galaxy', '银河系'),
                 ('our Galaxy', '银河系'), ('our solar system', '我们的太阳系'),
                 ('the Solar System', '太阳系'), ('solar system', '太阳系'),
                 ('Milky Way Galaxy', '银河系'), ('Milky Way', '银河系'),
                 ('Big Bang', '大爆炸'), ('big bang', '大爆炸'),
                 ('Cosmic Microwave Background', '宇宙微波背景'),
                 ('cosmic microwave background', '宇宙微波背景')]:
        s = re.sub(r'(?<![A-Za-z])' + re.escape(k) + r'(?![A-Za-z])', lambda m, v=v: v, s, flags=re.I)
    for pat, rep in SENTENCE:
        s = re.sub(pat, lambda m: rep, s, flags=re.I)
    if not re.search(r'[A-Za-z]{2}', s):
        return s
    # 替换多词术语，再逐词翻译剩余英文
    for k, v in TERM_MULTI:
        if ' ' not in k or not re.search(r'[A-Za-z]{2}', k): continue
        s = re.sub(r'(?<![A-Za-z])' + re.escape(k) + r'(?![A-Za-z])', lambda m, v=v: v, s, flags=re.I)
    parts = re.split(r'([\u4e00-\u9fff]+)', s)
    out = []
    for p in parts:
        if re.search(r'[A-Za-z]{2}', p): out.append(BASE_TRANSLATE(localize(p)))
        else: out.append(p)
    return ''.join(out)

TERM_PHRASES = sorted([(k, v) for k, v in list(T.AMEND.items()) + list(T.TERM_ZH.items()) + list(T.TITLES.items()) + list(BASE_PHRASES)
                       if re.search(r'[A-Za-z]{2}', k)], key=lambda kv: -len(kv[0]))
TERM_PHRASES = [(k, v) for k, v in TERM_PHRASES if k.lower().startswith(('the ', 'a ', 'an ')) is False or ' ' in k]
TERM_SINGLE = [(k, v) for k, v in TERM_PHRASES if ' ' not in k and '–' not in k and '—' not in k and '’' not in k
               and re.fullmatch(r'[A-Za-z][A-Za-z\-]*', k)]
TERM_SINGLE_MAP = dict(TERM_SINGLE)
TERM_MULTI = [(k, v) for k, v in TERM_PHRASES if k not in TERM_SINGLE_MAP]

def localize(s):
    # 先保护 URL、编号与纯 acronym
    if re.search(r'https?://|www\.|\.(org|com|edu|net|gov|pdf|html|ly)(/|$)', s): return s
    def repl(m):
        w = m.group(0)
        v = TERM_SINGLE_MAP.get(w.lower()) or Z.ALL.get(w) or Z.ALL.get(w.lower()) or Z.ALL.get(w.capitalize())
        return v if v is not None else w
    s = re.sub(r'[A-Za-z][A-Za-z\-]*', repl, s)
    # 多词术语在分词结果上匹配（忽略多余空格）
    sq = re.sub(r'\s+', ' ', s)
    # 多词术语只按英文原词匹配（分词后的中文会打断连续英文短语）
    for k, v in TERM_MULTI:
        if ' ' not in k or not re.search(r'[A-Za-z]{2}', k): continue
        if re.search(r'[\u4e00-\u9fff]', sq): break
        pat = r'(?<![A-Za-z])' + r'\s+'.join(re.escape(x) for x in k.split()) + r'(?![A-Za-z])'
        sq = re.sub(pat, lambda m, v=v: v, sq, flags=re.I)
    return sq

Z.translate = sent_translate
