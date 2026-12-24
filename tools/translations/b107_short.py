# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, 'tools/translations')
from b107_core import *

# ---- 11-critical-thinking-questions ----
d = load('11-critical-thinking-questions')
by = title_block('11-critical-thinking-questions', '11', '批判性思维题')
by['blk-00001'] = '<h2 data-type="document-title" data-rex-keep="true"><span class="os-text">批判性思维题</span></h2>'
ct11 = {
 'fs-idp112132800': '如果一个人把某一植物物种的一把种子撒在一片区域内，自然选择在这种情况下会如何起作用？',
 'fs-idm229798992': '解释哈代－温伯格平衡原理。',
 'fs-idm96945888': '描述自然选择，并举出一个种群中自然选择正在发挥作用的例子。',
 'fs-idm68656': '为什么科学家把痕迹结构视为进化的证据？',
 'fs-idm173335072': '为什么岛链为适应辐射的发生提供了理想条件？',
 'fs-idm139229504': '两个鱼类物种最近经历了同域物种形成。每个物种的雄鱼具有不同体色，雌鱼借此识别并选择本物种的配偶。一段时间后，污染使湖水变得十分浑浊，雌鱼难以分辨颜色。这种情况下可能会发生什么？',
 'fs-idm36424896': '科学上「理论」的含义与日常用语中该词的含义有何不同？',
 'fs-idm33620864': '解释为什么「猴子比老鼠更进化」这种说法不正确。',
}
for b in d['blocks'][2:]:
    by[b['id']] = q_problem(b['en'], ct11[b['id']])
save('11-critical-thinking-questions', '批判性思维题', by)

# ---- 12-introduction ----
d = load('12-introduction')
by = title_block('12-introduction', '12', '导言')
by['fig-ch12_00_01'] = fig105(d['blocks'][1]['en'],
 '尽管外形差异很大，这只蜜蜂与这朵花的亲缘关系却很远。（图片来源：修改自 John Beetham 的作品）',
 '照片显示一只蜜蜂正在花上采集花蜜。')
by['blk-00001'] = '<h2 class="os-title">本章大纲</h2>'
by['blk-00003'] = toc_ul(d['blocks'][3]['en'], ['组织地球上的生命', '确定进化关系'])
by['page_25ab18f3-c97a-40b1-84dd-31d407bf19f6_titlecreatedbycookbook'] = page_head(d['blocks'][4]['en'], '导言')
save('12-introduction', '导言', by)

# ---- 12-chapter-summary ----
d = load('12-chapter-summary')
by = head12('12-chapter-summary', '12', '章节小结')
summ = [
 '科学家不断获得新的信息，帮助理解地球上生命的进化历史。每一类生物都经历了自身独特的进化历程，即其系统发育。每种生物都与其他生物存在亲缘关系；基于形态学和遗传学证据，科学家试图描绘地球上全部生命的进化路径。历史上，人们曾按分类学系统组织生物；而如今，许多科学家构建系统发育树来展示进化关系，分类学系统也expected应当反映进化关系。',
 '为构建系统发育树，科学家必须收集能够建立生物之间进化联系的性状信息。利用形态和分子数据，科学家着力识别同源性状与同源基因。生物之间的相似性可能来自共同的进化历史（同源），也可能来自各自独立的进化路径（同功）。识别出同源信息后，科学家用分支系统学将这些事件组织起来，以确定进化时间线。科学家应用最大简约性原则，即最可能的事件顺序大概是最简单、最短的路径。就进化事件而言，这就是与证据相符、重大分歧次数最少的路径。',
]
summ[0] = summ[0].replace('也expected应当', '也应当')
for b, t in zip(d['blocks'][2:], summ):
    by[b['id']] = p_keep(b['en'], t)
save('12-chapter-summary', '章节小结', by)

# ---- 12-visual-connection-questions ----
d = load('12-visual-connection-questions')
by = head12('12-visual-connection-questions', '12', '图文关联题')
by['fs-idm65411152'] = q_problem(d['blocks'][2]['en'], '图 12.3 猫和狗在哪些分类层级上被视为同一类群的一部分？')
by['fs-idm146678080'] = q_problem(d['blocks'][3]['en'], '图 12.9 图中哪些动物属于包含有毛发动物的分支群？毛发与羊膜卵哪一个先演化出现？')
save('12-visual-connection-questions', '图文关联题', by)

# ---- 12-review-questions ----
d = load('12-review-questions')
by = head12('12-review-questions', '12', '复习题')
q12 = {
 'fs-idm39828560': ('系统发育描述的是什么？', ['突变', 'DNA', '进化历史', '地球上的生物']),
 'fs-idm10491536': ('系统分类学领域的科学家完成什么工作？', ['发现新的化石地点', '组织并分类生物', '命名新物种', '在野外生物学家之间沟通']),
 'fs-idm127617600': ('关于分类学系统，下列哪项说法正确？', ['域比界更多', '界是分类的最高层级', '一个门可出现在多个界中', '种是最具体的分类层级']),
 'fs-idm83508464': ('下列哪项最能描述黑猩猩与人类的关系？', ['黑猩猩由人类进化而来', '人类由黑猩猩进化而来', '黑猩猩与人类由共同祖先进化而来', '黑猩猩与人类属于同一物种']),
 'fs-idm15519024': ('下列哪项最能描述系统发育树上的分支点？', ['一个假说', '新的谱系', '杂交', '一次交配']),
 'fs-idm277351840': ('关于同功（类似）性状，下列哪项说法正确？', ['它们只作为错误出现', '它们与同源性状同义', '它们是在对相似环境压力的反应中产生的', '它们是突变的一种形式']),
 'fs-idm188456544': ('哪类性状对分支系统学很重要？', ['共享衍征', '共享祖征', '同功性状', '简约性状']),
 'fs-idm146048048': ('关于属于同一分支群的生物，以下哪项为真？', ['它们都具有相同的基本特征', '它们由共同祖先进化而来', '它们都在同一棵树上', '它们具有完全相同的系统发育']),
 'fs-idp47691280': ('分支系统学的哪项假设表述有误？', ['生物通过共同祖先的后代而相互关联', '物种形成可产生一个、两个或三个新物种', '性状会从一种状态变为另一种状态', '可以确定性状状态变化的方向']),
 'fs-idm176969248': ('单系群是一个 ________。', ['系统发育树', '共享衍征', '性状状态', '分支群']),
}
for b in d['blocks'][2:]:
    stem, opts = q12[b['id']]
    by[b['id']] = q_problem(b['en'], stem, opts)
save('12-review-questions', '复习题', by)

# ---- 12-critical-thinking-questions ----
d = load('12-critical-thinking-questions')
by = head12('12-critical-thinking-questions', '12', '批判性思维题')
ct12 = {
 'fs-idp103751136': '系统发育树如何指示某一谱系内发生的重大进化事件？',
 'fs-idm42945888': '列出分类学系统的各个层级。',
 'fs-idm277522016': '海豚和鱼具有相似的体型。这一特征更可能是同源性状还是同功性状？',
 'fs-idm178114992': '描述最大简约性。',
 'fs-idp61097904': '生物学家如何确定性状变化的方向（极性）？',
}
for b in d['blocks'][2:]:
    by[b['id']] = q_problem(b['en'], ct12[b['id']])
save('12-critical-thinking-questions', '批判性思维题', by)

# ---- 13-introduction ----
d = load('13-introduction')
by = title_block('13-introduction', '13', '导言')
alt13 = ('本章图片拼贴。从左上角起顺时针依次为：皮肤上的癣；光学显微镜下血涂片中的锥虫（粉红色带状寄生虫）；'
         '树霉的电子显微照片，显示细长菌柄分枝成长串念珠状孢子；一块奶酪；MRSA 细菌的扫描电镜照片，呈附着于表面的球状团簇；'
         '长有白色与褐色真菌的葡萄；原木上生长的淡粉色杯状真菌；螺旋形细菌的扫描电镜照片；以及丛生、裂片状的黄橙色珊瑚菌。')
by['fig-ch13_00_01'] = fig105(d['blocks'][1]['en'],
 '生物极具多样性，从简单的单细胞细菌到复杂的多细胞生物皆有。（图片来源「癣」：修改自美国疾控中心 Lucille K. Georg 博士的作品；'
 '「锥虫」：修改自美国疾控中心 Myron G. Schultz 博士的作品；「树霉」：修改自美国疾控中心 Janice Haney Carr、Robert Simmons 的作品；'
 '「珊瑚菌」：修改自 Cory Zanker 的作品；「细菌」：修改自美国疾控中心 David Cox 博士的作品；「杯状真菌」：修改自「icelight」/Flickr 的作品；'
 '「MRSA」：修改自美国疾控中心 Janice Haney Carr 的作品；「发霉葡萄柚」：修改自 Joseph Smilanick 的作品）', alt13)
by['blk-00001'] = '<h2 class="os-title">本章大纲</h2>'
by['blk-00003'] = toc_ul(d['blocks'][3]['en'], ['原核生物多样性', '真核生物的起源', '原生生物', '真菌'])
by['page_d49bceb4-a769-4202-aaa2-b57682e420f7_titlecreatedbycookbook'] = page_head(d['blocks'][4]['en'], '导言')
by['fs-idm6124544'] = p_keep(d['blocks'][5]['en'],
 '直到二十世纪末，科学家最常依据若干标准——如有无细胞核及其他膜结合细胞器、有无细胞壁、是否为多细胞以及营养方式——'
 '将生物划分为六个界：动物界、植物界、真菌界、原生生物界、古菌界和细菌界。二十世纪末，卡尔·伍斯（Carl Woese）等人的开创性工作'
 '比较了小亚基核糖体 RNA（SSU rRNA）的核苷酸序列，由此产生了一种截然不同的生物归类方式。基于细胞膜结构与 rRNA 的差异，'
 '伍斯及其同事提出，地球上所有生命沿着三个谱系演化，称为「域」。这三个域是细菌域（Bacteria）、古菌域（Archaea）和真核域（Eukarya）。')
save('13-introduction', '导言', by)
