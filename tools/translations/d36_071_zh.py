# -*- coding: utf-8 -*-
"""D36-071 天文学第 21 章末、第 22–24 章汉化词典与句法改写。"""
import re, sys, html as H
sys.path.insert(0, 'tools/translations')
from d36_070_zh import ALL as BASE, PHRASE_KEY as BASE_PHRASE, WORD_KEY as BASE_WORD
from d36_071_terms import AMEND, PHRASES, TERM_ZH
from d36_070_terms import GRAMMAR as BASE_GRAMMAR

ALL = dict(BASE)
ALL.update(AMEND)
# 常用虚词与高频动词，避免逐词硬译
ALL.update({
 'so':'所以','in':'在……中','as':'如同','that':'该','this':'这','these':'这些',
 'those':'那些','a':'','an':'','the':'','of':'的','to':'至','and':'与','or':'或',
 'but':'但','for':'对于','with':'与','from':'自','by':'由','at':'在','on':'在',
 'is':'是','are':'是','was':'曾是','were':'曾是','be':'是','been':'是','being':'是',
 'has':'具有','have':'具有','had':'曾具有','can':'能够','could':'可能','will':'将',
 'would':'将会','may':'可能','might':'可能','must':'必须','should':'应当',
 'not':'不','no':'无','only':'仅','very':'非常','more':'更','most':'最',
 'less':'较少','least':'最少','much':'大量','many':'许多','few':'少数',
 'than':'比','then':'随后','when':'当……时','while':'而','where':'其中',
 'which':'其','who':'谁','what':'什么','how':'如何','why':'为什么',
 'into':'进入','onto':'到……上','out':'向外','up':'向上','down':'向下',
 'off':'离开','over':'越过','under':'在……下方','through':'穿过','across':'横跨',
 'between':'在……之间','among':'在……之中','during':'在……期间','before':'在……之前',
 'after':'在……之后','until':'直到','since':'自……以来','about':'关于',
 'above':'在……上方','below':'在……之下','near':'靠近','around':'围绕',
 'also':'也','still':'仍','already':'已经','now':'现在','here':'这里','there':'那里',
 'if':'如果','because':'因为','however':'然而','therefore':'因此','thus':'因此',
 'such':'这样的','same':'相同的','different':'不同的','other':'其他','another':'另一',
 'each':'各','every':'每','all':'全部','both':'两者','one':'一','two':'二',
 'three':'三','four':'四','first':'第一','second':'第二','third':'第三','last':'最后',
 'next':'下一个','new':'新的','old':'年老的','long':'长的','short':'短的',
 'large':'大的','small':'小的','high':'高的','low':'低的','hot':'热的','cold':'冷的',
 'bright':'明亮的','faint':'暗弱的','far':'遥远的','close':'近的','distant':'遥远的',
 'strong':'强的','weak':'弱的','fast':'快的','slow':'慢的','rapid':'迅速的',
 'slowly':'缓慢地','quickly':'迅速地','finally':'最终','eventually':'最终',
 'initially':'最初','originally':'最初','usually':'通常','often':'经常',
 'sometimes':'有时','never':'从不','always':'总是','likely':'可能',
 'possible':'可能的','impossible':'不可能的','enough':'足够','able':'能够',
 'make':'制造','makes':'制造','made':'制造','form':'形成','forms':'形成','formed':'形成',
 'produce':'产生','produces':'产生','produced':'产生','create':'创造','created':'创造',
 'become':'成为','becomes':'成为','became':'成为','turn':'转变为','turns':'转变为',
 'move':'移动','moves':'移动','moving':'移动','grow':'增长','grows':'增长','growing':'增长',
 'expand':'膨胀','expands':'膨胀','expanding':'膨胀','contract':'收缩','contracts':'收缩',
 'collapse':'坍缩','collapses':'坍缩','collapsing':'坍缩','explode':'爆发','explodes':'爆发',
 'explosion':'爆发','explosions':'爆发','eject':'抛出','ejects':'抛出','ejected':'抛出的',
 'release':'释放','releases':'释放','released':'释放','emit':'发射','emits':'发射',
 'absorb':'吸收','absorbs':'吸收','fusion':'聚变','fuse':'聚变','fuses':'聚变',
 'burn':'燃烧','burns':'燃烧','burning':'燃烧','exist':'存在','exists':'存在',
 'remain':'保持','remains':'保持','leave':'离开','leaves':'离开','left':'剩余的',
 'lose':'损失','loses':'损失','lost':'损失','gain':'获得','gains':'获得',
 'increase':'增加','increases':'增加','decrease':'减少','decreases':'减少',
 'show':'表明','shows':'表明','shown':'表明','see':'看到','sees':'看到','seen':'看到',
 'observe':'观测','observes':'观测','observed':'观测到','find':'发现','finds':'发现',
 'found':'发现','discover':'发现','discovered':'发现','measure':'测量','measured':'测量',
 'determine':'确定','determined':'确定','calculate':'计算','calculated':'计算',
 'estimate':'估计','estimated':'估计','predict':'预测','predicts':'预测',
 'explain':'解释','describes':'描述','describe':'描述','discuss':'讨论',
 'compare':'比较','identify':'辨认','recognize':'识别','understand':'理解',
 'know':'知道','knowing':'知道','think':'认为','suggest':'表明','suggests':'表明',
 'imply':'意味着','implies':'意味着','mean':'意味着','means':'意味着',
 'need':'需要','needs':'需要','require':'需要','requires':'需要',
 'use':'使用','uses':'使用','used':'使用','using':'使用',
 'give':'给予','gives':'给予','given':'给定','take':'取','takes':'需要',
 'keep':'保持','keeps':'保持','hold':'保持','holds':'保持','support':'支撑',
 'push':'推动','pull':'牵引','pulls':'牵引','press':'挤压','pressure':'压强',
 'temperature':'温度','density':'密度','mass':'质量','masses':'质量',
 'radius':'半径','diameter':'直径','volume':'体积','size':'大小',
 'energy':'能量','light':'光','heat':'热','power':'功率','force':'力',
 'speed':'速度','velocity':'速度','acceleration':'加速度','time':'时间',
 'times':'倍','years':'年','year':'年','seconds':'秒','second':'秒',
 'distance':'距离','distances':'距离','direction':'方向','directions':'方向',
 'path':'路径','paths':'路径','orbit':'轨道','orbits':'轨道','motion':'运动',
 'life':'生命','lives':'生命','lifetime':'寿命','lifetimes':'寿命','death':'死亡',
 'stage':'阶段','stages':'阶段','phase':'阶段','process':'过程','processes':'过程',
 'model':'模型','models':'模型','theory':'理论','theories':'理论',
 'calculation':'计算','calculations':'计算','observation':'观测','observations':'观测',
 'example':'例子','examples':'例子','answer':'答案','solution':'解',
 'question':'问题','questions':'问题','problem':'问题','problems':'问题',
 'figure':'图','table':'表','chapter':'章','section':'节','page':'页',
 'gas':'气体','gases':'气体','dust':'尘埃','matter':'物质','material':'物质',
 'element':'元素','elements':'元素','atom':'原子','atoms':'原子',
 'nucleus':'原子核','nuclei':'原子核','electron':'电子','electrons':'电子',
 'proton':'质子','protons':'质子','neutron':'中子','neutrons':'中子',
 'photon':'光子','photons':'光子','particle':'粒子','particles':'粒子',
 'star':'恒星','stars':'恒星','sun':'太阳','Sun':'太阳','Earth':'地球',
 'earth':'地球','planet':'行星','planets':'行星','galaxy':'星系','galaxies':'星系',
 'nebula':'星云','nebulae':'星云','universe':'宇宙','space':'太空',
 'sky':'天空','telescope':'望远镜','telescopes':'望远镜',
 'gravity':'引力','gravitational':'引力的','relativity':'相对论',
 'evolution':'演化','evolutionary':'演化的','formation':'形成',
})

PHRASE_KEY = sorted([k for k in ALL if ' ' in k or '–' in k or '—' in k or '’' in k], key=lambda k: (-len(k), k))
WORD_KEY = sorted([k for k in ALL if ' ' not in k and '–' not in k and '—' not in k and '’' not in k], key=lambda k: (-len(k), k))

def _bound(s, i, j):
    left = s[i-1] if i > 0 else ' '
    right = s[j] if j < len(s) else ' '
    return not (left.isalnum() or right.isalnum())

def match_tokens(s):
    out, i, n = [], 0, len(s)
    while i < n:
        c = s[i]
        if c.isalnum() or c in "’'-":
            best = None
            for key in PHRASE_KEY:
                L = len(key)
                if L <= n-i and s[i:i+L].lower() == key.lower() and _bound(s, i, i+L):
                    best = key; break
            if best:
                out.append(ALL[best]); i += len(best); continue
            for key in WORD_KEY:
                L = len(key)
                if L <= n-i and s[i:i+L].lower() == key.lower() and _bound(s, i, i+L):
                    best = key; break
            if best:
                out.append(ALL[best]); i += len(best); continue
            j = i+1
            while j < n and (s[j].isalnum() or s[j] in "’'-"): j += 1
            w = s[i:j]
            out.append(ALL.get(w.lower(), ALL.get(w, w)))
            i = j
            continue
        out.append(c); i += 1
    return ''.join(out)

def polish(z):
    z = re.sub(r'([\u4e00-\u9fff])\s+的\s*([\u4e00-\u9fff])', r'\1的\2', z)
    z = re.sub(r'\s*([，。；：、？！])\s*', r'\1', z)
    z = re.sub(r'([，。；：、？！])\1+', r'\1', z)
    for a, b in [('的的','的'),('与与','与'),('为为','为'),('是是','是'),('于于','于'),
                 ('至至','至'),('由由','由'),('其其','其'),('为是','是'),('是于','是'),
                 ('的为','的'),('在在','在'),('与是','是'),('与为','为'),('由是','由'),
                 ('于为','为'),('在……','在'),('……的','的'),('……之中','中'),
                 ('……之间','之间'),('……之内','内'),('……之上','上方'),
                 ('……之下','下方'),('……之外','外'),('，.','。'),(',.','。'),
                 ('，,','，'),('。。','。'),('，。','。'),('。，','。'),
                 ('的与','与'),('是的','是'),('了了','了'),('在自','自'),
                 ('至至','至'),('由自','自'),('与在','在'),('为在','在')]:
        z = z.replace(a, b)
    z = re.sub(r'([\u4e00-\u9fff])\s+([\u4e00-\u9fff])', r'\1\2', z)
    z = re.sub(r'([A-Za-z0-9])\s+([\u4e00-\u9fff])', r'\1\2', z)
    z = re.sub(r'([\u4e00-\u9fff])\s+([A-Za-z0-9])', r'\1\2', z)
    z = re.sub(r'\s{2,}', ' ', z).strip()
    return z

VERB = {
 'explain':'解释','describe':'描述','understand':'理解','compare':'比较',
 'determine':'确定','calculate':'计算','measure':'测量','derive':'推导',
 'estimate':'估计','identify':'辨认','discuss':'讨论','evaluate':'评价',
 'list':'列出','state':'陈述','show':'表明','demonstrate':'说明',
 'distinguish':'区分','recognize':'识别','apply':'应用','name':'列举',
}

def rewrite_sent(s):
    t = s.strip()
    m = re.match(r'^(Explain|Describe|Understand|Compare|Determine|Calculate|Measure|Derive|Estimate|Identify|Discuss|Evaluate|List|State|Show|Demonstrate|Distinguish|Recognize|Apply|Name)\s+(.+)$', t, re.I)
    if m and '?' not in t and '。' not in t:
        verb = VERB.get(m.group(1).lower(), '')
        return verb + (rewrite_sent(m.group(2)) or match_tokens(m.group(2)))
    for pat, rep in [
        (r'^(?:the\s+)?difference between (.+?) and (.+)$', r'\1与\2之间的差异'),
        (r'^(?:the\s+)?importance of (.+)$', r'\1的重要性'),
        (r'^(?:the\s+)?concept of (.+)$', r'\1的概念'),
        (r'^(?:the\s+)?methods used to (.+)$', r'用于\1的方法'),
        (r'^(?:the\s+)?range of (.+)$', r'\1的范围'),
        (r'^(?:the\s+)?units of (.+)$', r'\1的单位'),
        (r'^(?:the\s+)?cause of (.+)$', r'\1的原因'),
        (r'^(?:the\s+)?origin of (.+)$', r'\1的起源'),
        (r'^(?:the\s+)?properties of (.+)$', r'\1的性质'),
        (r'^(?:the\s+)?characteristics of (.+)$', r'\1的特征'),
        (r'^(?:the\s+)?(?:total\s+)?amount of (.+)$', r'\1的总量'),
        (r'^(?:the\s+)?number of (.+)$', r'\1的数目'),
        (r'^(?:the\s+)?distance to (.+)$', r'与\1的距离'),
        (r'^(?:the\s+)?brightness of (.+)$', r'\1的亮度'),
        (r'^(?:the\s+)?luminosity of (.+)$', r'\1的光度'),
        (r'^(?:the\s+)?radius of (.+)$', r'\1的半径'),
        (r'^(?:the\s+)?diameter of (.+)$', r'\1的直径'),
        (r'^(?:the\s+)?mass of (.+)$', r'\1的质量'),
        (r'^(?:the\s+)?surface temperature of (.+)$', r'\1的表面温度'),
        (r'^(?:the\s+)?(?:color|colour) of (.+)$', r'\1的颜色'),
        (r'^(?:the\s+)?spectrum of (.+)$', r'\1的光谱'),
        (r'^(?:the\s+)?spectra of (.+)$', r'\1的光谱'),
        (r'^(?:the\s+)?orbits? of (.+)$', r'\1的轨道'),
        (r'^(?:the\s+)?motions? of (.+)$', r'\1的运动'),
        (r'^(?:the\s+)?energy of (.+)$', r'\1的能量'),
        (r'^(?:the\s+)?temperature of (.+)$', r'\1的温度'),
        (r'^(?:the\s+)?evolution of (.+)$', r'\1的演化'),
        (r'^(?:the\s+)?formation of (.+)$', r'\1的形成'),
    ]:
        mm = re.match(pat, t, re.I)
        if mm:
            parts = [translate(x.strip()) for x in mm.groups()]
            return re.sub(r'\\(\d)', lambda g: parts[int(g.group(1))-1], rep)
    return None

POST = [
 (r'^解释什么([\u4e00-\u9fff]+)是', r'解释\1是什么'),
 (r'解释([\u4e00-\u9fff]+)为什么([\u4e00-\u9fff]+)', r'解释为什么\1\2'),
 (r'差异在之间', '……之间的差异'),
 (r'解释如何天文学家', '解释天文学家如何'),
 (r'理解如何天文学家', '理解天文学家如何'),
 (r'描述如何天文学家', '描述天文学家如何'),
 (r'如何远', '有多远'), (r'如何大', '有多大'), (r'如何多', '有多少'),
 (r'如何长', '有多长'), (r'如何热', '有多热'), (r'如何快', '有多快'),
 (r'是可见于中', '在……中可见'), (r'是可见于', '可见于'),
 (r'是位于', '位于'), (r'是由', '由'),
 (r'于在', '在'), (r'于与', '与'), (r'看见该', '看到'),
 (r'至制造', '以制造'), (r'至计算', '以计算'), (r'至确定', '以确定'),
 (r'至测量', '以测量'), (r'如何天文学家', '天文学家如何'),
 (r'如何我们', '我们如何'), (r'至 表征', '以表征'),
 (r'由 学习', '通过研究'), (r'由 测量', '通过测量'),
 (r'学习约', '了解'), (r'与…… 相同', '与……相同'),
]

SENTENCE = [
 (r'不能最后永远', '不可能永远存在'),
 (r'停止至照耀', '停止发光'),
 (r'但如何它们改变在期间', '但它们在'),
 (r'与什么这些改变意味着为…… 未来的地球', '这些变化对地球的未来又意味着什么'),
 (r'……之一最佳方式至获得', '获得……的最佳方式之一'),
 (r'的小组的恒星', '一群恒星'),
 (r'是由绘制', '是通过绘制'),
 (r'向上至时间', '直至'),
 (r'我们将看到什么发生下一个', '我们将看到接下来会发生什么'),
 (r'第一开始至聚变', '首次开始将'),
 (r'聚变氢聚变为氦', '氢聚变为氦'),
 (r'的量时间恒星度过在中', '恒星在'),
 (r'主序阶段取决于其质量', '主序阶段停留的时间取决于其质量'),
 (r'质量更大恒星', '质量更大的恒星'),
 (r'质量较小恒星', '质量较小的恒星'),
 (r'如同恒星年龄', '随着恒星年龄增长'),
 (r'的核心红巨星是收缩', '红巨星的核心在收缩'),
 (r'但外层是膨胀由于', '但外层因'),
 (r'在中壳层外部核心', '在核心外部的壳层中'),
 (r'如同它膨胀与冷却', '随着膨胀与冷却'),
 (r'幸运，《自然》 具有提供我们与间接的银河系至检验', '幸运的是，大自然为我们提供了一种间接方法来检验'),
 (r'具有已经', '已经'),
 (r'是仍收缩朝向', '仍在向'),
 (r'是不尚未热的足够至推导全部的它们的能量自…… 聚变的氢', '还没有热到足以靠氢聚变提供全部能量'),
 (r'是见于不同的位置在中', '位于赫罗图上不同的位置'),
 (r'估计有多长的它们具有生活', '估计它们已经存在了多久'),
 (r'在中前一个节', '在上一节'),
 (r'更年轻的比', '比……更年轻'),
 (r'甚至更年轻的', '更年轻'),
 (r'与理论的计算在中组合', '与理论计算相结合'),
 (r'本节中，我们将表明我们如何', '本节中，我们将说明如何'),
 (r'如同它们发生', '当这些变化发生时'),
 (r'迅速地足够对于我们至观测', '快到足以让我们观测到'),
 (r'无恒星完成', '没有哪颗恒星能完成'),
 (r'在其生命末期或其演化至', '或其演化至'),
 (r'这哈勃太空望远镜图像表明', '这张哈勃太空望远镜图像显示'),
 (r'称为', '称为'),
 (r'远离太阳', '距太阳'),
 (r'我们看到中心的恒星该具有抛出的质量优先在中二相反方向', '我们看到中心恒星沿两个相反方向优先抛出物质'),
 (r'物体是关于', '该天体约'),
 (r'长的', '长'),
 (r'图像是颜色编码', '图像采用颜色编码'),
 (r'红对应至发射谱线的硫', '红色对应硫的发射谱线'),
 (r'绿至氮', '绿色对应氮'),
 (r'蓝至氢', '蓝色对应氢'),
 (r'与蓝/紫至氧', '蓝紫色对应氧'),
 (r'改编自美国国家航空航天局，欧洲空间局与哈勃遗产团队', '改编自 NASA、ESA 与哈勃遗产团队'),
 (r'在期间后来的阶段的恒星的演化', '在恒星演化的后期阶段'),
 (r'哪一个返回至星际介质至形成新的恒星', '这些物质返回星际介质，进而形成新的恒星'),
 (r'是约', '约为'),
 (r'约([0-9.]+)光年远离', '距……约\1光年'),
 (r'何时', '当'),
 (r'是第一开始', '首次开始'),
 (r'位在上', '位于'),
 (r'在于', '在于'),
 (r'具有提供', '提供了'),
 (r'具有预测', '预测了'),
 (r'具有表明', '表明了'),
 (r'具有显示', '显示了'),
 (r'是可能的该', '很可能'),
 (r'是清楚的该', '显然'),
 (r'是已知的该', '已知'),
 (r'意味着该无', '意味着没有'),
 (r'是产生在起始宇宙', '是在宇宙初期产生的'),
 (r'尚未何时我们寻找围绕我们在地球', '然而，当我们在地球上环顾四周时'),
 (r'我们看到大量的其他元素此外氢与氦', '我们看到的氢和氦之外还有许多其他元素'),
 (r'这些元素必须已经制造', '这些元素必定是在'),
 (r'与仅位置热的足够至制造它们是在之内恒星', '而唯一热到足以制造它们的地方是恒星内部'),
 (r'基本的发现的二十世纪-century 《天文学》', '20 世纪天文学的基本发现'),
 (r'是该恒星是来源的大多数化学的richness', '即恒星是绝大多数化学元素的来源'),
 (r'该表征我们的世界与我们的生命', '这些元素构成了我们的世界和生命'),
 (r'如同我们', '正如我们'),
 (r'如同在', '如在'),
 (r'如何', '如何'),
 (r'至解释', '以解释'),
 (r'至确定', '以确定'),
 (r'至测量', '以测量'),
 (r'至计算', '以计算'),
 (r'至估计', '以估计'),
 (r'至制造', '以制造'),
 (r'至形成', '以形成'),
 (r'至产生', '以产生'),
 (r'至提供', '以提供'),
 (r'至维持', '以维持'),
 (r'至支持', '以支持'),
 (r'至抵抗', '以抵抗'),
 (r'至达到', '以达到'),
 (r'至成为', '以成为'),
 (r'至演化', '以演化'),
 (r'至观测', '以观测'),
 (r'至探测', '以探测'),
 (r'至理解', '以理解'),
 (r'与……一起', '与……一起'),
 (r'在……中', '在……中'),
 (r'由……组成', '由……组成'),
 (r'是位于', '位于'),
 (r'是由', '由'),
 (r'是对于', '对于'),
 (r'是在', '在'),
 (r'是为', '为'),
 (r'是的', '是'),
 (r'的了', '了'),
 (r'一个的', '一个'),
 (r'的之中', '之中'),
 (r'在期间', '期间'),
 (r'期间它们', '在其'),
 (r'所有的', '所有'),
 (r'更多的', '更多'),
 (r'更低的', '较低'),
 (r'更高的', '较高'),
 (r'更大的', '更大'),
 (r'更小的', '更小'),
 (r'的该', '的'),
 (r'与与', '与'),
 (r'在在', '在'),
 (r'为为', '为'),
 (r'是是', '是'),
 (r'至至', '至'),
 (r'由由', '由'),
 (r'的的', '的'),
 (r'，。', '。'),
 (r'。，', '。'),
 (r'。。', '。'),
 (r'，,', '，'),
 (r'  +', ' '),
]

def translate_tokens(s):
    s = H.unescape(s).replace('\xa0', ' ')
    for a, b in PHRASES:
        idx = s.lower().find(a.lower())
        if idx >= 0 and (idx == 0 or not s[idx-1].isalnum()) and (idx+len(a) >= len(s) or not s[idx+len(a)].isalnum()):
            s = s[:idx] + b + s[idx+len(a):]
    rw = rewrite_sent(s)
    z = rw if rw else match_tokens(s)
    z = polish(z)
    for pat, rep in POST:
        z = re.sub(pat, rep, z)
    z = z.replace(',', '，')
    for pat, rep in SENTENCE:
        z = re.sub(pat, rep, z)
    z = z.replace('……', '')
    z = re.sub(r'(?<=[\u4e00-\u9fff])\.(?=\s|$)', '。', z)
    z = re.sub(r'(?<=[\u4e00-\u9fff])\?', '？', z)
    z = re.sub(r'(?<=[\u4e00-\u9fff])\!', '！', z)
    z = re.sub(r'(?<=[\u4e00-\u9fff]):(?=\s|$)', '：', z)
    for pat, rep in BASE_GRAMMAR:
        z = re.sub(pat, rep, z)
    return polish(z)

def translate(text):
    return translate_tokens(text)
