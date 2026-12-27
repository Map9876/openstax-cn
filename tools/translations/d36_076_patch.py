# -*- coding: utf-8 -*-
"""D36-076 逐句与语法修订：消除逐词硬译，改善 astronomy-2e 第 1–3 章译文可读性。"""
import re, sys
sys.path.insert(0, 'tools/translations')
import d36_076_zh as Z

Z.ALL.update({
 'Welcome':'欢迎','welcome':'欢迎','part':'一部分','nonprofit':'非营利','charitable':'慈善',
 'corporation':'公司','mission':'使命','amazing':'卓越的','accessible':'可及的',
 'partnerships':'合作伙伴关系','partnership':'合作伙伴关系','philanthropic':'慈善的',
 'alliance':'联盟','educational':'教育','companies':'公司','barriers':'障碍',
 'breaking down':'消除','break down':'消除','licensed':'授权','license':'许可协议',
 'non-commercially':'以非商业方式','noncommercial':'非商业','ShareAlike':'相同方式共享',
 'remix':'改编','derivatives':'衍生作品','attribution':'署名','credits':'致谢',
 'rigor':'严谨性','academic':'学术','high-quality':'高质量','affordable':'可负担的',
 'distribute':'分发','distribution':'分发','commercially':'商业上','resource':'资源',
 'resources':'资源','senior':'资深','author':'作者','authors':'作者','editor':'编辑',
 'retired':'退休','teaches':'任教','taught':'任教','served':'担任','service':'服务',
 'executive director':'执行主任','chair':'主任','department':'系','professor':'教授',
 'semester':'学期','course':'课程','courses':'课程','seminar':'研讨课',
 'refereed':'同行评审','journal':'期刊','journals':'期刊','article':'文章','articles':'文章',
 'book':'书','books':'书籍','volume':'卷','edition':'版','ed':'版','ed.':'版',
 'biography':'传记','biographies':'传记','reviewer':'审阅者','reviewers':'审阅者',
 'contributor':'贡献者','contributors':'贡献者','illustrator':'插图作者','designer':'设计者',
 'photojournalist':'摄影记者','producer':'制作人','director':'导演','curator':'馆长',
 'curriculum':'课程','instructor':'教师','instructors':'教师','student':'学生','students':'学生',
 'press':'出版社','foundation':'基金会','institute':'研究所','society':'学会',
 'observatory':'天文台','university':'大学','college':'学院','school':'学校',
 'may':'可能','might':'可能','May':'5 月','can':'能够','could':'可能',
 'since':'自……以来','since2':'自……以来','since then':'此后','since the':'自……以来',
 'since the early':'自早期以来','since the first':'自首次以来',
 'biography':'传记','mactutor':'MacTutor','MacTutor':'MacTutor',
 'nasa':'NASA','NASA':'NASA','esa':'ESA','ESA':'ESA','aas':'AAS','AAS':'AAS',
 'apod':'APOD','APOD':'APOD','sky & telescope':'《天空与望远镜》',
 'Sky &amp; Telescope':'《天空与望远镜》','Sky & Telescope':'《天空与望远镜》',
 'scientific american':'《科学美国人》','Scientific American':'《科学美国人》',
 'noncommercial':'非商业性','sharealike':'相同方式共享','NonCommercial':'非商业性',
 'ShareAlike':'相同方式共享','creative commons':'知识共享','Creative Commons':'知识共享',
 'high-quality':'高质量','academic rigor':'学术严谨性','learning materials':'学习材料',
 'attribution':'署名','derivatives':'衍生作品','remix':'改编',
 'since':'自……以来','since then':'此后','when':'当……时','as':'如同',
 'may':'可能','might':'可能','May':'5 月','can':'能够','could':'可能',
 'astronomy magazine':'《天文学》杂志','Astronomy Magazine':'《天文学》杂志',
 'nature':'《自然》','Science':'《科学》','science':'科学',
 'wobbles':'摆动','wobble':'摆动','spinning':'旋转','top':'陀螺',
 'simulator':'模拟器','demonstrator':'演示程序','interactive':'交互式',
 'elongations':'伸长','elongation':'伸长','lengths':'长度','spacing':'间距',
 'specified':'确定','specify':'确定','prograde':'顺行','retrograde':'逆行',
 'deter':'阻止','calculus':'微积分','proportional':'成正比','inverse':'反比',
 'considerably':'相当','radius':'半径','radii':'半径','per second':'每秒',
 'travel time':'光行时','light travel':'光传播','trick':'技巧','helpful':'有帮助的',
 'stadium':'体育场','stadia':'体育场','basketball':'篮球','basketballs':'篮球',
 'across':'横跨','around':'围绕','about':'关于','above':'在……上方',
})
Z.PHRASE_KEY = sorted([k for k in Z.ALL if (' ' in k or '–' in k or '—' in k or '’' in k or "'" in k) and re.search(r'[A-Za-z]', k)], key=lambda k: (-len(k), k))
Z.WORD_KEY = sorted([k for k in Z.ALL if not (' ' in k or '–' in k or '—' in k or '’' in k or "'" in k) and re.search(r'[A-Za-z]', k)], key=lambda k: (-len(k), k))

# 高频完整句与自然短语改写
SENTENCE = [
 (r'^Welcome to Astronomy 2e, an OpenStax resource\.', '欢迎来到 OpenStax 的《天文学 2e》。'),
 (r'^OpenStax is part of Rice University, which is a 501\(c\)\(3\) nonprofit charitable corporation\.',
  'OpenStax 隶属于莱斯大学，该校是一家 501(c)(3) 非营利慈善机构。'),
 (r'^Our mission is to make an amazing education accessible for all\.', '我们的使命是让所有人都能获得优质教育。'),
 (r'^Astronomy 2e is licensed under a Creative Commons Attribution-NonCommercial-ShareAlike 4\.0 \(CC BY-NC-SA\) license,',
  '《天文学 2e》采用知识共享署名—非商业性使用—相同方式共享 4.0（CC BY-NC-SA）许可协议，'),
 (r'^If you stood at the North Pole of Earth, for example, you would see the north celestial pole overhead, at your zenith',
  '例如，如果你站在地球的北极，就会看到北天极位于头顶正上方，即天顶'),
 (r'^So, how many kilometers are there in a light-year\?', '那么，一光年是多少千米？'),
 (r'^Light travels at the amazing pace of', '光以惊人的速度'),
 (r'^The celestial equator, 90° from the celestial poles, would lie along your horizon\.',
  '与天极相距 90° 的天赤道会沿着你的地平线延伸。'),
 (r'^As you watched the stars during the course of the night,', '在整夜观察恒星时，'),
 (r'^with none rising or setting\.', '没有一颗升起或落下。'),
 (r'^Only that half of the sky north of the celestial equator is ever visible',
  '北极的观测者只能看到天赤道以北的那半边天空'),
 (r'^Similarly, an observer at the South Pole would see only the southern half of the sky\.',
  '同样，南极的观测者只能看到天空的南半部。'),
 (r'^By the end of this section, you will be able to:', '学完本节后，你将能够：'),
 (r'^By the end of this chapter, you will be able to:', '学完本章后，你将能够：'),
 (r'^Astronomy is defined as the study of the objects that lie beyond our planet Earth',
  '天文学被定义为研究地球之外的天体'),
 (r'^The Sun’s annual path on the celestial sphere is the ecliptic',
  '太阳在天球上的周年视路径是黄道'),
 (r'^Eratosthenes was told that on the first day of summer at Syene, Egypt',
  '埃拉托色尼被告知，在埃及塞伊尼（靠近现代阿斯旺）夏至那天'),
 (r'^Just as the axis of a rapidly spinning top wobbles slowly in a circle,',
  '正如快速旋转的陀螺轴会缓慢地画圆摆动，'),
 (r'^so the axis of Earth wobbles in a 26,000-year cycle\.',
  '地轴也会以约 26,000 年为一个周期摆动。'),
 (r'^Kepler’s three laws of planetary motion can be summarized as follows:',
  '开普勒行星运动三大定律可概括如下：'),
 (r'^Recall that according to Newton’s second law, forces cause acceleration\.',
  '回想牛顿第二定律：力会产生加速度。'),
 (r'^Why is it then, you may ask, that the astronauts aboard the Space Shuttle',
  '那么你可能会问，为什么我们在电视上看到航天飞机上的宇航员'),
]

POST = [
 (r'至测量','以测量'),(r'至计算','以计算'),(r'至确定','以确定'),(r'至解释','以解释'),
 (r'至构建','以构建'),(r'至到达','以到达'),(r'至获得','以获得'),(r'至观察','以观察'),
 (r'至测试','以检验'),(r'至发现','以发现'),(r'至预测','以预言'),(r'至证明','以证明'),
 (r'至保持','以保持'),(r'至使','以使'),(r'至给出','以给出'),(r'至前往','以前往'),
 (r'至制造','以制造'),(r'至增加','以增加'),(r'至减少','以减少'),(r'至传递','以传递'),
 (r'被使用至','被用于'),(r'能够至','能够'),(r'需要至','需要'),(r'使用至','用于'),
 (r'导致至','导致'),(r'相似至','类似于'),(r'不同至','不同于'),(r'等于至','等于'),
 (r'相关至','与……相关'),(r'贡献至','有助于'),(r'比较至','与……比较'),
 (r'添加至','添加到'),(r'属于至','属于'),(r'由 学习','通过研究'),(r'由 测量','通过测量'),
 (r'由 观测','通过观测'),(r'于在','在'),(r'于与','与'),(r'在在','在'),
 (r'与与','与'),(r'是是','是'),(r'为为','为'),(r'至至','至'),
 (r'由由','由'),(r'的的','的'),(r'于于','于'),(r'的该','的'),
 (r'一另一','另一个'),(r'是否那','是否'),(r'是否是','是'),(r'是否不','不'),
 (r'如何许多','多少'),(r'如何远','有多远'),(r'如何大','有多大'),(r'如何长','有多长'),
 (r'是可见于','可见于'),(r'是位于','位于'),(r'是由','由'),
 (r'大约约','约'),(r'是约','约为'),(r'更多的','更多'),(r'更高的','较高'),
 (r'更低的','较低'),(r'更大的','更大'),(r'更小的','更小'),
 (r'所有的','所有'),(r'在期间','期间'),(r'  +',' '),
]

def translate(text):
    s = text
    for pat, rep in SENTENCE:
        if re.search(pat, s, re.I):
            s = re.sub(pat, rep, s, count=1, flags=re.I)
    if not re.search(r'[A-Za-z]{2}', s): return s
    z = Z.match_tokens(s)
    for pat, rep in POST:
        z = re.sub(pat, rep, z)
    z = z.replace(',', '，')
    z = re.sub(r'(?<=[\u4e00-\u9fff])\.(?=\s|$)', '。', z)
    z = re.sub(r'(?<=[\u4e00-\u9fff])\?', '？', z)
    z = re.sub(r'(?<=[\u4e00-\u9fff])\!', '！', z)
    z = Z.polish(z)
    return z

Z.translate = translate
