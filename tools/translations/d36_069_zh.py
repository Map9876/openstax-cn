# -*- coding: utf-8 -*-
"""D36-069 天文学第 16-19 章汉化词典：复用 d36_068 词库并补充恒星物理、测光与距离词汇。"""
import re, sys, html as H
sys.path.insert(0, 'tools/translations')
from d36_068_zh import ALL as BASE, PHRASE_KEY as BASE_PHRASE, WORD_KEY as BASE_WORD
from d36_069_terms import TERM_ZH, TITLES, HEADINGS, FIGURES

# 修正基底中影响天文学语境的译名，并补齐本批高频词
AMEND = {
 'brown':'褐','brown dwarf':'褐矮星','brown dwarfs':'褐矮星','dwarf':'矮星','dwarfs':'矮星',
 'white dwarf':'白矮星','white dwarfs':'白矮星','apparent':'视','apparent brightness':'视亮度',
 'apparent magnitude':'视星等','absolute magnitude':'绝对星等','magnitude':'星等',
 'magnitudes':'星等','color index':'色指数','color indices':'色指数','colour index':'色指数',
 'parallax':'视差','parallaxes':'视差','parsec':'秒差距','parsecs':'秒差距',
 'light-year':'光年','light-years':'光年','celestial':'天体的','celestial sphere':'天球',
 'spectral class':'光谱型','spectral classes':'光谱型','spectral type':'光谱型',
 'spectral types':'光谱型','spectroscopic':'分光','spectroscopy':'光谱学',
 'binary':'双星','binaries':'双星','binary star':'双星','binary stars':'双星',
 'eclipsing':'食','eclipsing binary':'食双星','visual binary':'目视双星',
 'spectroscopic binary':'分光双星','companion':'伴星','companions':'伴星',
 'main sequence':'主序','main-sequence':'主序','H–R diagram':'赫罗图',
 'H-R diagram':'赫罗图','Hertzsprung–Russell':'赫茨普龙—罗素',
 'mass-luminosity relation':'质光关系','period-luminosity relation':'周光关系',
 'period-luminosity':'周光关系','Cepheid':'造父变星','Cepheids':'造父变星',
 'Cepheid variable':'造父变星','Cepheid variables':'造父变星',
 'RR Lyrae':'天琴座 RR 型','variable':'变星','variables':'变星',
 'variable star':'变星','variable stars':'变星','pulsating':'脉动的',
 'pulsating variable':'脉动变星','pulsating variables':'脉动变星',
 'giant':'巨星','giants':'巨星','supergiant':'超巨星','supergiants':'超巨星',
 'subgiant':'亚巨星','luminosity':'光度','luminosities':'光度','luminous':'发光的',
 'brightness':'亮度','brightnesses':'亮度','flux':'通量','intensity':'强度',
 'photometry':'测光','photometric':'测光的','baseline':'基线','triangulation':'三角测量',
 'arcsecond':'角秒','arcseconds':'角秒','arcminute':'角分','parallax angle':'视差角',
 'ecliptic':'黄道','unaided':'肉眼','naked eye':'肉眼',
 'Sirius':'天狼星','Sirius A':'天狼星 A','Sirius B':'天狼星 B',
 'Betelgeuse':'参宿四','Rigel':'参宿七','Vega':'织女星','Spica':'角宿一',
 'Aldebaran':'毕宿五','Polaris':'北极星','Procyon':'南河三','Canopus':'老人星',
 'Capella':'五车二','Altair':'牛郎星','Antares':'心宿二','Algol':'大陵五',
 'Proxima':'比邻星','Alpha Centauri':'半人马座 α','Barnard’s Star':'巴纳德星',
 'Mizar':'开阳','Alcor':'辅','Castor':'北河二','Pollux':'北河三',
 'Cannon':'坎农','Annie Jump Cannon':'安妮·詹普·坎农','Russell':'罗素',
 'Hertzsprung':'赫茨普龙','Leavitt':'勒维特','Henrietta Swan Leavitt':'亨丽埃塔·斯旺·勒维特',
 'Goodricke':'古德里克','John Goodricke':'约翰·古德里克','Huggins':'哈金斯',
 'Hipparchus':'喜帕恰斯','Bessel':'贝塞尔','Henderson':'亨德森','Struve':'斯特鲁维',
 'Hipparcos':'依巴谷','Gaia':'盖亚','Gaia’s':'盖亚的',
 'Draper':'德雷珀','Lick':'利克','Pickering':'皮克林','Kaler':'卡勒',
 'Magellanic':'麦哲伦','Magellanic Clouds':'麦哲伦云',
 'Sagittarius':'人马座','Orion':'猎户座','Canis Major':'大犬座',
 'Perseus':'英仙座','Andromeda':'仙女座','Cassiopeia':'仙后座',
 'Balmer':'巴耳末','Balmer lines':'巴耳末线',
 'Doppler-shifted':'多普勒频移的','reddened':'变红的','blueshifted':'蓝移的',
 'redshift':'红移','blueshift':'蓝移','receding':'退行','approaching':'接近',
 'ionization':'电离','ionized':'电离的','neutral':'中性的',
 ' metallicity':'金属丰度','metallicity':'金属丰度','sodium':'钠','calcium':'钙',
 'potassium':'钾','titanium':'钛','rubidium':'铷','magnesium':'镁','methane':'甲烷',
 'ammonia':'氨','oxide':'氧化物','hydrostatic':'流体静力的',
 'arcsecond':'角秒','seesaw':'跷跷板','triangulation':'三角测量',
 'men':'人们','woman':'女性','women':'女性','girl':'女孩','man':'男子',
 'inhabitants':'居民','neighborhood':'街区','census':'普查',
 'classifying':'分类','classification':'分类','classifier':'分类者',
 'lives':'生命','life':'生命','foundation':'基金会','college':'学院',
 'university':'大学','graduating':'毕业','graduate':'毕业',
 'foundation':'基础','analyzing':'分析','surveying':'测量',
 'period-luminosity':'周光关系','supergiants':'超巨星','supergiant':'超巨星',
 'light-second':'光秒','light-seconds':'光秒','light-year':'光年',
 'globular':'球状的','cluster':'星团','clusters':'星团',
 'naming':'命名','designated':'命名','designation':'编号',
 'dim':'暗淡的','dimmer':'更暗的','faint':'微弱的','fainter':'更微弱的',
 'faintest':'最微弱的','brightest':'最亮的','coolest':'最冷的','hottest':'最热的',
 'peaks':'峰值','peaking':'达到峰值','dip':'下降','fades':'变暗',
 'trigonometric':'三角的','perpendicular':'垂直的','baseline':'基线',
 'parallax':'视差','parsecs':'秒差距','parsec':'秒差距',
 'H–R':'赫罗','H-R':'赫罗','Hertzsprung-Russell':'赫茨普龙—罗素',
 'lower-left':'左下方','upper-right':'右上方','diagonally':'沿对角线',
 'extremes':'极值','luminosity classes':'光度级',
 'T Tauri':'金牛座 T 型','brown dwarfs':'褐矮星',
 'ultra-cool':'极冷','low-mass':'低质量','high-mass':'大质量',
 'oxygen':'氧','carbon':'碳','nitrogen':'氮','iron':'铁','helium':'氦',
 'hydrogen':'氢','deuterium':'氘','lithium':'锂','beryllium':'铍',
 'interpretation':'解释','correlation':'相关性','relation':'关系',
 'relationships':'关系','relationship':'关系','derive':'推导','derived':'推导',
 'express':'表示','expression':'表达式','denote':'表示','notation':'记法',
 'symbol':'符号','symbolic':'符号的','formula':'公式','formulas':'公式',
 'equation':'方程','equations':'方程','ratio':'比值','proportional':'成正比',
 'sqrt':'平方根','exponent':'指数','logarithm':'对数','magnitude equation':'星等方程',
 'apparent':'视','intrinsic':'内禀','absolute':'绝对',
 'calibrate':'校准','calibration':'校准','accuracy':'精度','precise':'精确',
 'vantage':'观测点','angle':'角度','angles':'角度','triangle':'三角形',
 'triangulation':'三角测量','triangulating':'三角测量','surveyors':'测量员','survey':'巡天',
 'inaccessible':'无法到达的','resolution':'分辨率','resolved':'分辨开',
 'unresolved':'未分辨开','exaggerated':'夸大的','extended':'延展的',
 'extension':'延伸','size':'大小','sizes':'大小','diameters':'直径',
 'radius':'半径','radii':'半径','volume':'体积','density':'密度',
 'densities':'密度','denser':'更致密','densest':'最致密',
 'mass-luminosity':'质光','main-sequence':'主序',
 'companion':'伴星','companions':'伴星','quadruple':'四合星','triple':'三合星',
 'eclipses':'食','eclipse':'食','eclipsed':'被食的','edge-on':'侧视',
 'faces':'面向','covering':'遮蔽','blocked':'遮挡','blocking':'遮挡',
 'brightnesses':'亮度','light curve':'光变曲线','light curves':'光变曲线',
 'period':'周期','periods':'周期','variable':'变星','variables':'变星',
 'regular':'规则的','irregular':'不规则的','semiregular':'半规则的',
 'pulsation':'脉动','pulsations':'脉动','pulsates':'脉动','pulsating':'脉动',
 'expanding':'膨胀','contracting':'收缩','expands':'膨胀','contracts':'收缩',
 'alternately':'交替','rhythm':'节律','cycle':'周期','cycles':'周期',
 'periodic':'周期的','periodically':'周期性地',
 'x-ray':'X 射线','x-rays':'X 射线','ultraviolet':'紫外','infrared':'红外',
 'radio':'射电','gamma-ray':'γ 射线','visible':'可见的','wavelength':'波长',
 'wavelengths':'波长','frequency':'频率','photon':'光子','photons':'光子',
 'energy':'能量','power':'功率','watt':'瓦','watts':'瓦','joule':'焦耳',
 'joules':'焦耳','meter':'米','meters':'米','kilometer':'千米','kilometers':'千米',
 'centimeter':'厘米','millimeter':'毫米','micrometer':'微米','mile':'英里',
 'miles':'英里','inch':'英寸','inches':'英寸','foot':'英尺','feet':'英尺',
 'pound':'磅','kilogram':'千克','grams':'克','ton':'吨','tons':'吨',
 'second':'秒','seconds':'秒','minute':'分','minutes':'分','hour':'小时',
 'hours':'小时','day':'天','days':'天','year':'年','years':'年',
 'century':'世纪','centuries':'世纪','billion':'十亿','billions':'数十亿',
 'million':'百万','millions':'数百万','trillion':'万亿','thousand':'千',
 'thousands':'数千','hundred':'百','hundreds':'数百',
 'factor':'因子','percent':'百分比','fraction':'比例','portion':'部分',
 'square':'平方','cubic':'立方','squared':'平方','root':'根',
 'suppose':'假设','assume':'假设','consider':'考虑','imagine':'设想',
 'recall':'回想','remember':'记住','notice':'注意','note':'注意',
 'therefore':'因此','thus':'因此','hence':'因此','consequently':'因此',
 'however':'然而','nevertheless':'尽管如此','although':'尽管','though':'尽管',
 'whereas':'而','while':'而','because':'因为','since':'由于','as':'正如',
 'if':'如果','unless':'除非','whether':'是否','either':'要么','neither':'两者都不',
 'both':'两者','each':'各','every':'每个','all':'全部','some':'一些',
 'any':'任何','none':'无','other':'其他','others':'其他','another':'另一个',
 'same':'相同','similar':'相似','different':'不同','various':'各种',
 'several':'数个','many':'许多','much':'大量','few':'少数','little':'少量',
 'more':'更多','most':'大多数','less':'较少','least':'最少','enough':'足够',
 'very':'非常','extremely':'极其','highly':'高度','quite':'相当','rather':'相当',
 'nearly':'几乎','almost':'几乎','approximately':'约','roughly':'大致',
 'exactly':'恰好','precisely':'精确地','simply':'仅仅','merely':'仅仅',
 'only':'仅','just':'仅','also':'也','too':'也','even':'甚至','still':'仍然',
 'always':'总是','never':'从不','often':'经常','usually':'通常','generally':'通常',
 'sometimes':'有时','occasionally':'偶尔','rarely':'很少',
 'first':'第一','second':'第二','third':'第三','fourth':'第四','next':'下一个',
 'last':'最后','final':'最终','initial':'最初','original':'最初的',
 'begin':'开始','start':'开始','end':'结束','continue':'继续','cease':'停止',
 'increase':'增加','decrease':'减少','reduce':'减小','grow':'增长','shrink':'缩小',
 'rise':'上升','fall':'下降','sink':'下沉','expand':'膨胀','contract':'收缩',
 'move':'运动','moving':'运动','motion':'运动','rotate':'自转','rotating':'旋转',
 'rotation':'自转','revolve':'公转','revolving':'公转','revolution':'公转',
 'orbit':'轨道','orbits':'轨道','orbiting':'绕转','orbital':'轨道的',
 'travel':'行进','travels':'行进','pass':'经过','passes':'经过','cross':'穿过',
 'through':'穿过','across':'横跨','around':'围绕','between':'在……之间',
 'among':'在……之中','within':'在……之内','beyond':'超出','outside':'在……之外',
 'toward':'朝向','towards':'朝向','away':'远离','from':'自','into':'进入',
 'onto':'到……上','upon':'在……上','above':'在……之上','below':'在……之下',
 'near':'接近','nearby':'附近的','close':'接近','closer':'更近','closest':'最近',
 'far':'遥远','farther':'更远','farthest':'最远','distant':'遥远的',
 'front':'前方','back':'后方','side':'侧面','top':'顶部','bottom':'底部',
 'left':'左','right':'右','center':'中心','central':'中心的','middle':'中部',
 'up':'向上','down':'向下','out':'向外','in':'在……中','upward':'向上',
 'downward':'向下','outward':'向外','inward':'向内',
 'measure':'测量','measures':'测量','measured':'测得','measuring':'测量',
 'measurement':'测量','measurements':'测量','determine':'确定','determined':'确定',
 'calculation':'计算','calculate':'计算','calculating':'计算','computed':'计算',
 'estimate':'估计','estimated':'估计','estimating':'估计','predict':'预测',
 'prediction':'预测','predicted':'预测','infer':'推断','conclude':'得出结论',
 'show':'显示','shows':'显示','shown':'显示','indicate':'表明','indicates':'表明',
 'indicating':'表明','suggest':'提示','suggests':'提示','reveal':'揭示',
 'reveals':'揭示','found':'发现','discover':'发现','discovered':'发现',
 'discovery':'发现','observe':'观测','observed':'观测','observation':'观测',
 'observations':'观测','observatory':'天文台','telescope':'望远镜',
 'telescopes':'望远镜','instrument':'仪器','instruments':'仪器',
 'detector':'探测器','detectors':'探测器','satellite':'卫星','satellites':'卫星',
 'spacecraft':'航天器','mission':'任务','missions':'任务',
 'compare':'比较','comparison':'比较','compared':'相比','contrast':'对比',
 'contrasted':'对比','distinguish':'区分','difference':'差异','differences':'差异',
 'similarity':'相似性','characteristic':'特征','characteristics':'特征',
 'feature':'特征','features':'特征','property':'性质','properties':'性质',
 'describe':'描述','description':'描述','explain':'解释','explanation':'解释',
 'understand':'理解','understanding':'理解','learn':'了解','learn about':'了解','study':'研究',
 'studies':'研究','research':'研究','investigation':'研究','analysis':'分析',
 'identify':'辨认','defined':'定义','definition':'定义','mean':'意味着',
 'means':'意味着','meaning':'含义','refer':'指','refers':'指','called':'称为',
 'known':'已知','known as':'称为','called the':'称为',
 'work':'工作','works':'起作用','working':'工作','play':'扮演','plays':'扮演',
 'role':'角色','part':'部分','use':'使用','used':'使用','using':'使用',
 'provide':'提供','provides':'提供','provided':'提供','give':'给出','gives':'给出',
 'take':'取','takes':'取','taken':'取','get':'获得','obtain':'获得',
 'produce':'产生','produces':'产生','produced':'产生','producing':'产生',
 'create':'创造','created':'创造','form':'形成','formed':'形成','forming':'形成',
 'cause':'引起','caused':'引起','result':'结果','results':'导致','lead':'导致',
 'leads':'导致','due':'由于','because':'因为','effect':'效应','effects':'效应',
 'source':'来源','sources':'来源','type':'类型','types':'类型','kind':'种类',
 'kinds':'种类','way':'方式','ways':'方式','method':'方法','methods':'方法',
 'technique':'技术','techniques':'技术','approach':'方法','process':'过程',
 'processes':'过程','step':'步骤','steps':'步骤','example':'例子','examples':'例子',
 'figure':'图','figures':'图','table':'表','tables':'表','graph':'图',
 'plot':'图','plots':'绘图','plotted':'绘出','curve':'曲线','curves':'曲线',
 'axis':'轴','axes':'轴','vertical':'垂直的','horizontal':'水平的',
 'diagram':'示意图','diagrams':'示意图','image':'图像','images':'图像',
 'photograph':'照片','photographs':'照片','picture':'图片','pictures':'图片',
 'chart':'图表','scale':'标度','units':'单位','unit':'单位',
 'article':'文章','articles':'文章','book':'书','books':'书籍',
 'website':'网站','websites':'网站','video':'视频','videos':'视频',
 'question':'问题','questions':'问题','answer':'答案','answers':'答案',
 'answer':'回答','exercise':'练习','exercises':'练习','problem':'问题',
 'problems':'问题','activity':'活动','activities':'活动','project':'项目',
 'credit':'图片来源','modification':'修改','modified':'改编',
 'united states':'美国','american':'美国的','european':'欧洲的',
 'english':'英语','arabic':'阿拉伯语','greek':'希腊的','gods':'众神',
 'zeus':'宙斯','athena':'雅典娜','poseidon':'波塞冬','medusa':'美杜莎',
 'perseus':'珀耳修斯','andromeda':'仙女座','cassiopeia':'仙后座',
 'king':'国王','queen':'王后','hero':'英雄','demon':'恶魔','monster':'怪物',
 'gorgon':'戈耳工','maiden':'少女','mother':'母亲','father':'父亲',
 'fortune':'财富','wealth':'财富','widow':'遗孀','widower':'鳏夫',
 'philanthropy':'慈善','memorial':'纪念','award':'奖','awards':'奖项',
 'prize':'奖','prizes':'奖项','medal':'奖章','nobel':'诺贝尔',
 'royal':'皇家','society':'学会','academy':'科学院','institute':'研究所',
 'university':'大学','college':'学院','harvard':'哈佛','wellesley':'韦尔斯利',
 'berkeley':'伯克利','princeton':'普林斯顿','stanford':'斯坦福',
 'credit':'图片来源','org':'org','com':'com','edu':'edu','gov':'gov',
 'html':'html','http':'http','https':'https','pdf':'PDF','youtube':'YouTube',
 'gaia':'盖亚','hipparcos':'依巴谷','wise':'WISE','sloan':'斯隆',
 'digital':'数字','teide':'泰德','lick':'利克','keck':'凯克','eso':'欧空局',
 'noao':'美国国家光学天文台','nasa':'NASA','stsci':'空间望远镜科学研究所',
 'ad':'公元','bc':'公元前','st':'圣','jr':'小','iii':'三世',
 'cum laude':'优等','honors':'荣誉',
}

# 修复基底中误译的高频虚词与重复项
for bad in ['oronal', 'sports', ' Schwabe', ' fate', 'cm', 'sp']:
    BASE.pop(bad, None)
ALL = dict(BASE)
ALL['so'] = '所以'
ALL['in'] = '在……中'
ALL['Radius'] = '半径'
ALL['times'] = '倍'
ALL['as'] = '如同'
ALL['that'] = '该'
ALL['a'] = ''
ALL['an'] = ''
ALL['the'] = ''
for k, v in AMEND.items():
    if k and v:
        ALL[k] = v
        ALL[k.lower()] = v
for k, v in TERM_ZH.items():
    ALL[k] = v
    ALL[k.lower()] = v
for k, v in FIGURES.items():
    ALL[k] = v

PRE = [
 ('By the end of this section, you will be able to:', '学完本节后，你将能够：'),
 ('After studying this chapter, you will be able to:', '学完本章后，你将能够：'),
 ('Learning Objectives', '学习目标'), ('Chapter Outline', '本章提纲'),
 ('Link to Learning', '拓展链接'), ('Key Terms', '关键术语'),
 ('Summary', '本章小结'), ('For Further Exploration', '延伸探索'),
 ('Collaborative Group Activities', '小组协作活动'), ('Exercises', '练习'),
 ('Review Questions', '复习题'), ('Thought Questions', '思考题'),
 ('Figuring for Yourself', '自己动手算'), ('Thinking Ahead', '前瞻思考'),
 ('Voyagers in Astronomy', '天文学先驱'), ('Making Connections', '知识联系'),
 ('Astronomy Basics', '天文学基础'), ('Example 17.1', '例 17.1'),
 ('Example 18.1', '例 18.1'), ('Example 19.1', '例 19.1'),
 ('Example 19.2', '例 19.2'), ('Check Your Learning', '自查'),
 ('Footnotes', '脚注'), ('Articles', '文章'), ('Websites', '网站'),
 ('Videos', '视频'), ('Books', '书籍'),
]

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
            while j < n and (s[j].isalnum() or s[j] in "’'-"):
                j += 1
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
                 ('，,','，'),('。。','。'),('，。','。'),('。，','。')]:
        z = z.replace(a, b)
    z = re.sub(r'([\u4e00-\u9fff])\s+([\u4e00-\u9fff])', r'\1\2', z)
    z = re.sub(r'([A-Za-z0-9])\s+([\u4e00-\u9fff])', r'\1\2', z)
    z = re.sub(r'([\u4e00-\u9fff])\s+([A-Za-z0-9])', r'\1\2', z)
    z = re.sub(r'\s{2,}', ' ', z).strip()
    return z

POST = [
 (r'^解释什么([\u4e00-\u9fff]+)是', r'解释\1是什么'),
 (r'^描述([\u4e00-\u9fff]+)的([\u4e00-\u9fff]+)', r'描述\1\2'),
 (r'解释([\u4e00-\u9fff]+)为什么([\u4e00-\u9fff]+)', r'解释为什么\1\2'),
 (r'差异在之间', '……之间的差异'),
 (r'在之间', '在……之间'),
 (r'解释如何天文学家', '解释天文学家如何'),
 (r'理解如何天文学家', '理解天文学家如何'),
 (r'描述如何天文学家', '描述天文学家如何'),
 (r'解释为什么某些恒星', '解释为什么某些恒星'),
 (r'如何远', '有多远'),
 (r'如何大', '有多大'),
 (r'如何多', '有多少'),
 (r'如何长', '有多长'),
 (r'如何热', '有多热'),
 (r'是可见于中', '在……中可见'),
 (r'是可见于', '可见于'),
 (r'是位于', '位于'),
 (r'是由', '由'),
 (r'的与', '与'),
 (r'于在', '在'),
 (r'于与', '与'),
 (r'如何快', '有多快'),
 (r'看见该', '看到'),
 (r'至制造', '为使'),
 (r'至计算', '以计算'),
 (r'至确定', '以确定'),
 (r'至测量', '以测量'),
 (r'……的与', '与'),
]

VERB = {
 'explain':'解释','describe':'描述','understand':'理解','compare':'比较',
 'determine':'确定','calculate':'计算','measure':'测量','derive':'推导',
 'estimate':'估计','identify':'确定','discuss':'讨论','evaluate':'评价',
 'list':'列出','state':'陈述','show':'表明','demonstrate':'说明',
 'distinguish':'区分','recognize':'识别','apply':'应用',
}

def rewrite_sent(s):
    t = s.strip()
    m = re.match(r'^(Explain|Describe|Understand|Compare|Determine|Calculate|Measure|Derive|Estimate|Identify|Discuss|Evaluate|List|State|Show|Demonstrate|Distinguish|Recognize|Apply)\s+(.+)$', t, re.I)
    if m and '?' not in t and '。' not in t:
        verb = VERB.get(m.group(1).lower(), Z.translate(m.group(1))) if False else VERB.get(m.group(1).lower(), '')
        return verb + (rewrite_sent(m.group(2)) or match_tokens(m.group(2)))
    # 英文名词短语 → 中文「……的……」
    for pat, rep in [
        (r'^(?:the\s+)?difference between (.+?) and (.+)$', r'\1与\2之间的差异'),
        (r'^(?:the\s+)?importance of (.+)$', r'\1的重要性'),
        (r'^(?:the\s+)?concept of (.+)$', r'\1的概念'),
        (r'^(?:the\s+)?methods used to (.+)$', r'用于\1的方法'),
        (r'^(?:the\s+)?(?:relative\s+)?temperatures of (.+?) based on their (.+)$', r'根据\2比较\1的相对温度'),
        (r'^(?:the\s+)?range of (.+)$', r'\1的范围'),
        (r'^(?:the\s+)?units of (.+)$', r'\1的单位'),
        (r'^(?:the\s+)?cause of (.+)$', r'\1的原因'),
        (r'^(?:the\s+)?origin of (.+)$', r'\1的起源'),
        (r'^(?:the\s+)?properties of (.+)$', r'\1的性质'),
        (r'^(?:the\s+)?characteristics of (.+)$', r'\1的特征'),
        (r'^(?:the\s+)?(?:total\s+)?amount of (.+)$', r'\1的总量'),
        (r'^(?:the\s+)?number of (.+)$', r'\1的数目'),
        (r'^(?:the\s+)?distance to (.+)$', r'与\1的距离'),
        (r'^(?:the\s+)?distances to (.+)$', r'与\1的距离'),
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
        (r'^(?:the\s+)?waves? of (.+)$', r'\1的波'),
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

POST2 = [
 (r'如何天文学家','天文学家如何'),
 (r'如何我们','我们如何'),
 (r'至 表征','以表征'),
 (r'至 测量','以测量'),
 (r'至 计算','以计算'),
 (r'至 确定','以确定'),
 (r'由 学习','通过研究'),
 (r'由 测量','通过测量'),
 (r'约 恒星的','恒星'),
 (r'学习约','了解'),
 (r'指定亮度与 星等','用星等表示亮度'),
 (r'与…… 相同','与……相同'),
 (r'在之中','在……之中'),
 (r'该太阳的\.的光度','太阳的光度'),
 (r'是约(\d+)倍该太阳的\.的光度','约为太阳的\1倍'),
]

def translate_tokens(s):
    s = H.unescape(s).replace('\xa0', ' ')
    for a, b in PRE:
        if a.lower() in s.lower():
            idx = s.lower().index(a.lower())
            s = s[:idx] + b + s[idx+len(a):]
    rw = rewrite_sent(s)
    if rw:
        z = rw
    else:
        z = match_tokens(s)
    z = polish(z)
    for pat, rep in POST2:
        z = re.sub(pat, rep, z)
    for pat, rep in POST:
        z = re.sub(pat, rep, z)
    z = z.replace(',', '，')
    return polish(z)

def translate(text):
    return translate_tokens(text)

# 本批增量补词（低频实词、专名与派生词）
EXTRA = {
 'colors':'颜色','colour':'颜色','colours':'颜色','lyrae':'天琴座','galaxies':'星系',
 'gliese':'格利泽','milky':'银河','corner':'角落','task':'任务','surveys':'巡天',
 'practice':'练习','norris':'诺里斯','youngsters':'年轻人','selected':'选定的',
 'sort':'种类','letters':'字母','tradition':'传统','footnotes':'脚注',
 'dimensions':'维度','determination':'测定','beings':'生物','viewed':'观测',
 'catalogs':'星表','pen':'笔','friedrich':'弗里德里希','orionis':'猎户座 ι',
 'cephei':'仙王座','stations':'站','first-magnitude':'一等星','assigned':'指定',
 'dominate':'主导','won':'赢得','jump':'跃变','country':'国家','lists':'列出',
 'broadening':'展宽','newton’s':'牛顿的','member':'成员','precision':'精度',
 'tools':'工具','weigh':'称量','teams':'团队','cygni':'天鹅座','specify':'指定',
 'brightest-appearing':'看起来最亮的','sixth-magnitude':'六等星','blue-white':'蓝白色',
 'aura':'光晕','traffic':'交通','somehow':'以某种方式','agreement':'一致',
 'margaret':'玛格丽特','coldest':'最冷的','classify':'分类','alphabet':'字母表',
 'loading':'加载','director':'主任','remote':'遥远','computers':'计算员',
 'luckily':'幸运的是','broader':'更宽','pioneering':'开创性的','canis':'大犬座',
 'dog':'犬','wealthy':'富有的','fortune':'财富','trip':'旅行',
 'three-dimensional':'三维','circled':'圈出','distinguished':'区分',
 'indicated':'表明','apply':'应用','simplified':'简化','separately':'分别',
 'goodricke’s':'古德里克的','constellations':'星座','evil':'邪恶的',
 'ancients':'古人','ejnar':'埃纳尔','memory':'记忆','henrietta':'亨丽埃塔',
 'deaf':'失聪的','interrupted':'中断','scene':'场景','council':'委员会',
 'meeting':'会议','hall':'大厅','pin':'大头针','barely':'几乎不',
 'calculator':'计算器','indexes':'指数','heritage':'遗产','redder':'更红',
 'succeeded':'继任','mnemonic':'助记','fine':'精细','guy':'人',
 'possibly':'可能','subclasses':'次型','vocabulary':'词汇','assistant':'助手',
 'photographic':'摄影的','educated':'受过教育','hired':'聘用','legacy':'遗产',
 'visually':'目视','official':'正式','skill':'技能','elected':'当选',
 'assigning':'指派','exhibited':'展示','higher-pressure':'较高压强',
 'databases':'数据库','sophisticated':'精密','projected':'投影','anna':'安娜',
 'dollars':'美元','decided':'决定','world’s':'世界的','atop':'在……顶端',
 'refractor':'折射望远镜','pleased':'高兴','agencies':'机构','difficulties':'困难',
 'faced':'面临','alumnus':'校友','introducing':'介绍','cum':'以','laude':'优等',
 'cumbersome':'笨重','focuses':'聚焦','basri':'巴斯里','self-sustaining':'自维持',
 'star-like':'类星','numbered':'编号','sam':'萨姆','asks':'询问',
 'low-luminosity':'低光度','jpl-caltech':'喷气推进实验室—加州理工',
 'neighbor':'邻星','arrow':'箭头','subgroup':'子群','riccioli':'里乔利',
 'illustrations':'插图','viewer':'观众','box':'方框','combinations':'组合',
 'rieke':'里克','reasonably':'合理地','hear':'听见','algol’s':'大陵五的',
 'unseen':'不可见','characters':'角色','fathered':'生出','caught':'捕获',
 'mere':'仅仅','god':'神','beauty':'美','consulted':'请教','chained':'锁住',
 'marduk':'马尔杜克','struggle':'搏斗','darkness':'黑暗','speculated':'推测',
 'influential':'有影响力','mathematics':'数学','inspired':'启发',
 'popularizer':'普及者','harlow':'哈洛','shapley':'沙普利','bluish-white':'蓝白色',
 'schematic':'示意','excluding':'不含','asleep':'睡着','eluded':'难倒',
 'nicknamed':'昵称','reply':'回复','fund':'资助','constructing':'建造',
 'ngc':'NGC','nation':'国家','l-type':'L 型','definitions':'定义',
 'crossed':'跨越','antenna':'天线','voyager':'旅行者号','reasonable':'合理',
 'scottish':'苏格兰','confusing':'令人困惑','bayer':'拜耳','denoted':'记作',
 'messier':'梅西耶','flamsteed':'弗拉姆斯蒂德','ascension':'赤经','swan':'天鹅',
 'bewildering':'令人眼花缭乱','revolutionized':'彻底改变','halo':'晕',
 'wattage':'瓦数','varying':'变化的','suburbs':'郊区','los':'洛杉矶',
 'angeles':'安吉利斯','scouler':'斯库勒','specification':'规格','error':'误差',
 'road':'道路','lengthen':'加长','save':'节省','consideration':'考虑',
 'geographic':'地理','optimize':'优化','manage':'管理','economically':'经济上',
 'fossil':'化石','economy':'经济','delegation':'代表团','mining':'采矿',
 'putting':'放置','swimming-pool-sized':'游泳池大小',
}
for k, v in EXTRA.items():
    if k and v:
        ALL[k] = v
        ALL[k.lower()] = v
AMEND_FINAL = {'bought':'购买','ride':'搭车','Sam’s':'萨姆的','Adam’s':'亚当的','Sam':'萨姆','Adam':'亚当','holder':'保持者','text':'正文','NASA':'NASA','the Sun':'太阳','Sun':'太阳','Thought Questions':'思考题','Unheard Voices':'未闻之声'}
ALL.update({'Name':'列出','name':'命名','Describe':'描述','three':'三','types':'类型','systems':'系统'})
for k,v in AMEND_FINAL.items(): ALL[k]=v
PHRASE_KEY = sorted([k for k in ALL if ' ' in k or '–' in k or '—' in k or '’' in k], key=lambda k: (-len(k), k))
WORD_KEY = sorted([k for k in ALL if ' ' not in k and '–' not in k and '—' not in k and '’' not in k], key=lambda k: (-len(k), k))
