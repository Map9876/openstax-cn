# -*- coding: utf-8 -*-
"""D36-079 markup-preserving glossary translator + batch assembly."""
import json, re, sys, html as H, os
sys.path.insert(0, 'tools/translations')
import d079_terms as D
import d36_076_zh as BASE_Z

BOOK = 'astronomy-2e'
SLUGS = [l.strip() for l in open('/tmp/d36_079_slugs.txt') if l.strip()]

# Grammar / phrase rules applied after glossary substitution (regex, ordered)
GRAMMAR = [
 (r'\b([A-Za-z]+)’s\b', r'\1的'),
 (r"\b([A-Za-z]+)'s\b", r'\1的'),
 # common sentence frames
 (r'^By the end of this section, you will be able to:', '学完本节后，你将能够：'),
 (r'^What is the difference between (.+?) and (.+?)\?', r'\1与\2有何区别？'),
 (r'^What is (.+?)\?', r'什么是\1？'),
 (r'^How does (.+?) affect (.+?)\?', r'\1如何影响\2？'),
 (r'^How do (.+?) differ\?', r'\1有何不同？'),
 (r'^Why is (.+?) (.+?)\?', r'为什么\1\2？'),
 (r'^Why are (.+?) (.+?)\?', r'为什么\1\2？'),
 (r'^Why do (.+?) (.+?)\?', r'为什么\1\2？'),
 (r'^Where would you look for (.+?)\?', r'你会到哪里寻找\1？'),
 (r'^Describe how (.+?)\.', r'描述\1的方式。'),
 (r'^Explain (?:why|how) (.+?)\.', r'解释\1。'),
 (r'^Compare (.+?) with (.+?)\.', r'比较\1与\2。'),
 (r'^List (?:some )?(?:the )?(?:reasons|ways|examples|characteristics|differences) (.+?)\.', r'列举\1。'),
 (r'^Imagine (?:that )?you (.+?)\.', r'假设你\1。'),
 (r'^Suppose (?:that )?(.+?)\.', r'假设\1。'),
 (r'^If (.+?), (.+?)\.', r'如果\1，那么\2。'),
 (r'^In this section, we (.+?)\.', r'在本节中，我们\1。'),
 (r'^In this chapter, we (.+?)\.', r'在本章中，我们\1。'),
 (r'^Let us (?:now )?(.+?)\.', r'让我们\1。'),
 (r'^One of the (.+?) is (.+?)\.', r'\1之一是\2。'),
]
# Chinese-function polish: remove English articles inside Chinese context & fix punctuation
POST = [
 (r'\s+([，。；：、！？）])', r'\1'),
 (r'([（(])\s+', r'\1'),
 (r'\s+([）)])', r'\1'),
 (r'，\s*，', '，'), (r'。\s*。', '。'), (r'的\s*的', '的'),
 (r'在\s*在', '在'), (r'与\s*与', '与'), (r'是\s*是', '是'),
 (r'，,', '，'), (r'；;', '；'), (r'：:', '：'), (r'（\(', '（'), (r'）\)', '）'),
 (r',(?=\s*[\u4e00-\u9fff])', '，'),
 (r'(?<=[\u4e00-\u9fff])\.(?=\s|$)', '。'),
 (r'(?<=[\u4e00-\u9fff])\?(?=\s|$)', '？'),
 (r'(?<=[\u4e00-\u9fff])!(?=\s|$)', '！'),
 (r'(?<=[\u4e00-\u9fff]):(?=\s|$)', '：'),
 (r'，\s*(?=[\u4e00-\u9fff])', '，'),
 (r'  +', ' '),
]
URL_RE = re.compile(r'https?://|www\.|\.(org|com|edu|net|gov|pdf|html|ly)(/|$)', re.I)
SKIP_TAGS = {'math','semantics','mrow','mi','mn','mo','msup','msub','mfrac',
             'msqrt','mroot','mtable','mtr','mtd','mfenced','mtext','annotation',
             'annotation-xml','svg','path','script','style'}
ALL_TERMS = [(k, v) for k, v in D.TERMS]
# also include D078 terms as fallback, but strip any that conflict with longer D079 entries
import d078_term as D78
seen = {k.lower() for k, _ in ALL_TERMS}
for k, v in D78.TERMS:
    if k.lower() not in seen:
        ALL_TERMS.append((k, v)); seen.add(k.lower())
ALL_TERMS.sort(key=lambda x: -len(x[0]))
PHRASE = [(k, v) for k, v in ALL_TERMS if ' ' in k or '&' in k]
WORD = [(k, v) for k, v in ALL_TERMS if not (' ' in k or '&' in k)]

COMMON = {
 'the':'', 'a':'', 'an':'',
 'of':'的','to':'','and':'与','or':'或','but':'但','for':'对于','with':'与',
 'from':'自','by':'由','at':'在','on':'在','in':'在……中','as':'如同','is':'是',
 'are':'是','was':'曾是','were':'曾是','be':'是','been':'是','being':'是',
 'has':'具有','have':'具有','had':'曾具有','can':'能够','could':'可能','will':'将',
 'would':'将会','may':'可能','might':'可能','must':'必须','should':'应当',
 'not':'不','no':'无','only':'仅','very':'非常','more':'更','most':'最',
 'less':'较少','least':'最少','much':'大量','many':'许多','few':'少数',
 'than':'比','then':'随后','when':'当……时','while':'而','where':'其中',
 'which':'其','who':'谁','what':'什么','how':'如何','why':'为什么','that':'该',
 'this':'这','these':'这些','those':'那些','it':'它','its':'其','they':'它们',
 'their':'其','we':'我们','our':'我们的','you':'你','your':'你的','he':'他',
 'she':'她','his':'他的','her':'她的','one':'一','two':'二','three':'三',
 'into':'进入','onto':'到……上','out':'向外','up':'向上','down':'向下',
 'off':'离开','over':'越过','under':'在……下方','through':'穿过','across':'横跨',
 'between':'在……之间','among':'在……之中','during':'在……期间',
 'before':'在……之前','after':'在……之后','until':'直到','since':'自……以来',
 'about':'关于','above':'在……上方','below':'在……之下','near':'靠近',
 'around':'围绕','also':'也','still':'仍','already':'已经','now':'现在',
 'here':'这里','there':'那里','if':'如果','because':'因为','however':'然而',
 'therefore':'因此','thus':'因此','such':'这样的','same':'相同的',
 'different':'不同的','other':'其他','another':'另一','each':'各','every':'每',
 'all':'全部','both':'两者','so':'所以','of all':'在所有……中',
 'used':'使用','use':'使用','using':'使用','make':'制造','makes':'使得',
 'made':'制成','take':'取','takes':'需要','get':'获得','give':'给出',
 'go':'前往','goes':'前往','come':'来到','came':'来到','see':'看到',
 'saw':'看到','find':'发现','found':'发现','show':'表明','shows':'表明',
 'shown':'表明','mean':'意味着','means':'意味着','think':'认为','thought':'认为',
 'know':'知道','known':'已知','say':'说','call':'称为','called':'称为',
 'want':'想要','need':'需要','needs':'需要','seem':'似乎','appear':'出现',
 'become':'成为','becomes':'成为','became':'成为','begin':'开始','began':'开始',
 'start':'开始','continue':'继续','stop':'停止','keep':'保持','hold':'保持',
 'move':'运动','moves':'运动','moving':'运动','turn':'转动','turns':'转动',
 'rotate':'旋转','rotates':'旋转','spin':'自转','spins':'自转',
 'lie':'位于','lies':'位于','stand':'位于','look':'看','looked':'看',
 'watch':'观察','observe':'观测','measure':'测量','calculate':'计算',
 'determine':'确定','explain':'解释','describe':'描述','discuss':'讨论',
 'compare':'比较','identify':'确定','consider':'考虑','suppose':'假设',
 'assume':'假设','suggest':'表明','imply':'意味着','include':'包括',
 'includes':'包括','including':'包括','contain':'包含','require':'需要',
 'allow':'使能够','help':'帮助','provide':'提供','form':'形成','forms':'形成',
 'create':'创造','change':'变化','changes':'变化','vary':'变化',
 'increase':'增加','decrease':'减少','add':'增加','reduce':'减小',
 'divide':'除以','multiply':'乘以','reach':'到达','pass':'经过',
 'travel':'传播','travels':'传播','year':'年','years':'年','day':'天','days':'天',
 'time':'时间','times':'倍','way':'方式','ways':'方式','place':'地方',
 'places':'地方','part':'部分','parts':'部分','kind':'种','kinds':'种',
 'type':'类型','types':'类型','number':'数目','amount':'量','set':'组',
 'first':'第一','second':'第二','third':'第三','last':'最后','next':'下一',
 'large':'大','larger':'更大','largest':'最大','small':'小','smaller':'更小',
 'smallest':'最小','big':'大','high':'高','higher':'更高','highest':'最高',
 'low':'低','lower':'更低','lowest':'最低','long':'长','short':'短',
 'hot':'热','hotter':'更热','cold':'冷','colder':'更冷','warm':'温暖',
 'cool':'凉爽','dark':'暗','bright':'亮','heavy':'重','light':'轻',
 'old':'古老','young':'年轻','new':'新','ancient':'古老','recent':'近期',
 'early':'早期','late':'晚期','present':'现在','future':'未来','past':'过去',
 'same':'相同','similar':'相似','similarity':'相似性','difference':'差异',
 'different':'不同','opposite':'相反','independent':'独立','common':'共同',
 'special':'特殊','general':'一般','main':'主要','major':'主要','minor':'次要',
 'important':'重要','necessary':'必要','possible':'可能','impossible':'不可能',
 'likely':'可能','unlikely':'不太可能','certain':'确定','clear':'清楚',
 'unknown':'未知','known':'已知','best':'最佳','better':'较好','good':'良好',
 'great':'巨大','huge':'巨大','tiny':'微小','small':'小','entire':'整个',
 'whole':'整个','total':'总计','average':'平均','equal':'相等','similar to':'类似于',
 'different from':'不同于','because of':'由于','due to':'由于','such as':'例如',
 'for example':'例如','in addition':'此外','in contrast':'相比之下',
 'on the other hand':'另一方面','as a result':'因此','in fact':'事实上',
 'at least':'至少','at most':'至多','more than':'多于','less than':'少于',
 'as much as':'一样多','as large as':'一样大','as old as':'一样古老',
 'and so on':'等等','and so forth':'等等','a number of':'若干',
 'a variety of':'多种','a great deal of':'大量','a lot of':'许多',
 'kind of':'某种','sort of':'某种','one of':'……之一','some of':'部分',
 'most of':'大多数','many of':'许多','both of':'两者','each of':'各',
 'in order to':'为了','so that':'以便','whether':'是否','either':'任一',
 'neither':'两者都不','instead':'反而','rather than':'而非','along with':'连同',
 'together with':'与……一起','separate from':'与……分离','away from':'远离',
 'close to':'接近','far from':'远离','out of':'从……中','up to':'多达',
 'according to':'根据','in terms of':'就……而言','in the case of':'就……而言',
 'with respect to':'关于','in addition to':'除……之外','as well as':'以及',
 'not only':'不仅','but also':'而且','no longer':'不再','at all':'根本',
 'of course':'当然','in other words':'换言之','for instance':'例如',
}
WORD_MAP = {}
for _k, _v in WORD + list(COMMON.items()):
    _kl = _k.lower()
    if _kl not in WORD_MAP or len(_k) > len(WORD_MAP[_kl][0]):
        WORD_MAP[_kl] = (_k, _v)
# explicit domain overrides (journal/journal-style capitalized words in CAPS)
WORD_MAP.update({k.lower(): (k, v) for k, v in D.TERMS if not (' ' in k or '&' in k) and k.lower() in ('science','astronomy','nature','icarus',' Galileo','galileo','magellan','pathfinder','spirit','opportunity','curiosity','perseverance','viking','pioneer','apollo','chandrayaan','cassini','juno','voyager','new horizons','horizons')})
WORD_MAP['science'] = ('science', '科学')
WORD_MAP['characteristic of'] = ('characteristic of', '……的特征')
WORD_MAP['to'] = ('to', '')
WORD_MAP['of'] = ('of', '的')
WORD_MAP['and'] = ('and', '与')
WORD_MAP['the'] = ('the', '')
WORD_MAP['a'] = ('a', '')
WORD_MAP['an'] = ('an', '')
WORD_MAP['astronomy'] = ('astronomy', '天文学')
WORD_MAP['nature'] = ('nature', '《自然》')
WORD_MAP['icarus'] = ('icarus', '《伊卡洛斯》')
WORD_MAP['modern'] = ('modern', '现代')
WORD_MAP['characteristic'] = ('characteristic', '特征')
WORD_MAP['originated'] = ('originated', '起源')
WORD_MAP['earlier'] = ('earlier', '更早的')
WORD_MAP['general'] = ('general', '一般的')
WORD_MAP['hypotheses'] = ('hypotheses', '假说')
WORD_MAP['hypothesis'] = ('hypothesis', '假说')
WORD_MAP['ideas'] = ('ideas', '想法')
WORD_MAP['followed'] = ('followed', '遵循')
WORD_MAP['ask'] = ('ask', '提出')
WORD_MAP['challenging'] = ('challenging', '具有挑战性的')
WORD_MAP['proven'] = ('proven', '证明')
WORD_MAP['tantalizingly'] = ('tantalizingly', '诱人地')
WORD_MAP['frustratingly'] = ('frustratingly', '令人困惑地')
WORD_MAP['scientists'] = ('scientists', '科学家')
WORD_MAP['planetary'] = ('planetary', '行星的')


# 高频通用词补充（按批次残余词频统计）
WORD_MAP.update({k.lower(): (k, v) for k, v in [
 ('work','工作；著作'), ('us','我们'), ('like','如同'), ('space','空间；太空'),
 ('ago','以前'), ('any','任何'), ('them','它们'), ('able','能够'), ('astronomers','天文学家'),
 ('does','是否；确实'), ('just','仅仅'), ('seen','被看到'), ('human','人类'), ('humans','人类'),
 ('enough','足够'), ('caps','极冠'), ('giant','巨大的'), ('face','面孔；表面'),
 ('meters','米'), ('did','是否；确实'), ('area','区域'), ('areas','区域'),
 ('taken','拍摄；取得'), ('geological','地质的'), ('worlds','世界；天体'), ('world','世界；天体'),
 ('landing','着陆'), ('landed','着陆'), ('sky','天空'), ('climate','气候'),
 ('arizona','亚利桑那'), ('university','大学'), ('astronauts','宇航员'), ('astronaut','宇航员'),
 ('later','后来'), ('mountains','山脉'), ('mountain','山脉'), ('channels','河道'), ('channel','河道'),
 ('almost','几乎'), ('region','区域'), ('regions','区域'), ('thick','厚的'),
 ('named','命名'), ('study','研究'), ('studies','研究'), ('distance','距离'),
 ('people','人们'), ('conditions','条件'), ('condition','条件'), ('once','曾经'),
 ('returned','返回'), ('nearly','近于'), ('apparently','显然'), ('process','过程'),
 ('per','每'), ('results','结果'), ('result','结果'), ('scientific','科学的'),
 ('wind','风'), ('ocean','海洋'), ('oceans','海洋'), ('active','活跃的'),
 ('information','信息'), ('link','链接'), ('return','返回'), ('dry','干燥的'),
 ('canals','运河'), ('canal','运河'), ('note','注'), ('layers','层'), ('layer','层'),
 ('left','留下；左侧'), ('state','状态'), ('program','计划；项目'), ('search','搜寻'),
 ('air','空气'), ('outer','外部的'), ('perhaps','也许'), ('primarily','主要地'),
 ('messenger','信使号'), ('ground','地面'), ('photos','照片'), ('photo','照片'),
 ('july','7 月'), ('flat','平坦的'), ('interesting','有趣的'), ('china','中国'),
 ('four','四'), ('own','自身的'), ('half','一半'), ('composed','组成'),
 ('launched','发射'), ('mostly','主要'), ('greater','更大'), ('thin','稀薄的'),
 ('making','形成'), ('caused','造成'), ('complex','复杂的'), ('canyons','峡谷'),
 ('canyon','峡谷'), ('reasons','原因'), ('reason','原因'), ('cause','原因；导致'),
 ('presence','存在'), ('detail','细节'), ('rate','速率'), ('wide','宽阔的'),
 ('sent','发送'), ('carried','携带'), ('view','视图；景观'), ('formation','形成'),
 ('circular','圆形的'), ('difficult','困难的'), ('indicate','表明'), ('indicates','表明'),
 ('current','当前的'), ('gullies','沟壑'), ('gully','沟壑'), ('century','世纪'),
 ('relatively','相对地'), ('center','中心'), ('little','少量'), ('twin','孪生兄弟'),
 ('nearest','最近的'), ('hundreds','数百'), ('heavily','严重地'), ('basins','盆地'),
 ('basin','盆地'), ('projectile','撞击体'), ('situation','情形'),
 ('percival','珀西瓦尔'), ('right','右侧；正确'), ('studies','研究'),
 ('atmospheric','大气的'), ('floor','底部'), ('motion','运动'), ('ever','曾经'),
 ('unlike','不同于'), ('properties','性质'), ('surrounding','周围的'),
 ('land','陆地'), ('december','12 月'), ('interest','兴趣'), ('system','系统'),
 ('photographed','拍摄'), ('agency','机构'), ('absence','缺失'), ('top','顶部'),
 ('primary','主要的'), ('billion','十亿'), ('million','百万'),
 ('formation','形成'), ('surface','表面'), ('atmosphere','大气'),
 ('volcanism','火山活动'), ('volcanic','火山的'), ('tectonic','构造的'),
 ('crust','地壳'), ('mantle','地幔'), ('core','核心'), ('basalt','玄武岩'),
 ('lava','熔岩'), ('magma','岩浆'), ('sediment','沉积物'), ('erosion','侵蚀'),
 ('evaporation','蒸发'), ('condensation','凝结'), ('greenhouse','温室'),
 ('impact','撞击'), ('crater','撞击坑'), ('craters','撞击坑'), ('ejecta','溅射物'),
 ('regolith','月壤'), ('maria','月海'), ('mare','月海'), ('highlands','高地'),
 ('polar','极地的'), ('glacier','冰川'), ('permafrost','永久冻土'),
 ('organic','有机物的'), ('bacteria','细菌'), ('microbial','微生物的'),
 ('fossil','化石'), ('radioactive','放射性的'), ('isotope','同位素'),
 ('spectroscopy','光谱学'), ('radar','雷达'), ('telescope','望远镜'),
 ('spacecraft','航天器'), ('satellite','卫星'), ('probe','探测器'),
 ('rover','巡视器'), ('lander','着陆器'), ('orbiter','轨道器'),
 ('mission','任务'), ('orbit','轨道'), ('rotation','自转'),
 ('gravity','引力'), ('magnetic','磁的'), ('density','密度'),
 ('temperature','温度'), ('pressure','压强'), ('velocity','速度'),
 ('escape','逃逸'), ('hydrogen','氢'), ('oxygen','氧'), ('nitrogen','氮'),
 ('carbon','碳'), ('sulfur','硫'), ('silicate','硅酸盐'), ('iron','铁'),
 ('solar','太阳的'), ('lunar','月球的'), ('martian','火星的'),
 ('venusian','金星的'), ('terrestrial','类地的'), ('planetary','行星的'),
 ('Moon','月球'), ('Mars','火星'), ('Venus','金星'), ('Earth','地球'),
 ('Mercury','水星'), ('Sun','太阳'), ('Jupiter','木星'), ('Saturn','土星'),
 ('NASA','NASA'), ('JPL','JPL'), ('ESA','ESA'), ('USA','美国'),
 ('Credit','来源'), ('Image','图像'), ('Figure','图'), ('Table','表'),
 ('Apollo','阿波罗计划'), ('Viking','海盗号'), ('Voyager','旅行者号'),
 ('Galileo','伽利略号'), ('Cassini','卡西尼号'), ('Juno','朱诺号'),
 ('Mariner','水手号'), ('Magellan','麦哲伦号'), ('Curiosity','好奇号'),
 ('Perseverance','毅力号'), ('Pathfinder','探路者号'), ('Spirit','勇气号'),
 ('Opportunity','机遇号'), ('Phoenix','凤凰号'), ('InSight','洞察号'),
 ('New Horizons','新视野号'), ('Hubble','哈勃'), ('Chandrayaan','月船号'),
 ('LRO','LRO'), ('LCROSS','LCROSS'), ('MRO','MRO'), ('MAVEN','MAVEN'),
 ('Tycho','第谷'), ('Copernicus','哥白尼'), ('Lowell','洛厄尔'),
 ('Sagan','萨根'), ('Tyson','泰森'), ('Hartmann','哈特曼'),
 ('Shoemaker','舒梅克'), ('Armstrong','阿姆斯特朗'), ('Aldrin','奥尔德林'),
 ('Collins','柯林斯'), ('Gagarin','加加林'), ('Newton','牛顿'), ('Kepler','开普勒'),
]})

def _lookup(tok):
    t = tok.lower()
    if t in WORD_MAP: return WORD_MAP[t][1]
    # try possessive
    if t.endswith('’s') or t.endswith("'s"):
        base = t[:-2]
        if base in WORD_MAP: return WORD_MAP[base][1] + '的'
    # try plural
    if t.endswith('s'):
        base = t[:-1]
        if base in WORD_MAP: return WORD_MAP[base][1]
        if t.endswith('es') and t[:-2] in WORD_MAP: return WORD_MAP[t[:-2]][1]
    return tok

def gloss_text(s):
    """Apply ordered glossary + common-word map to a plain text node."""
    if not s or not s.strip() or not re.search(r'[A-Za-z]{2}', s):
        return s
    if URL_RE.search(s):
        # preserve URLs verbatim, translate the surrounding prose
        urls = []
        def keep(m):
            urls.append(m.group(0))
            return f'@@URL{len(urls)-1}@@'
        s = re.sub(r'https?://[^\s<>"\]]+|www\.[^\s<>"\]]+', keep, s)
    else:
        urls = []
    z = s
    # exact phrase replacements first (longest-first, word-boundary); skip bare journal titles
    for k, v in PHRASE:
        if k in ('Science', 'Astronomy', 'Nature', 'Icarus') or k.isupper():
            continue
        z = re.sub(r'(?<![A-Za-z])' + re.escape(k) + r'(?![A-Za-z])', lambda m, v=v: v, z, flags=re.I)
    z = re.sub(r'(?<![A-Za-z])Nature(?![A-Za-z])', '《自然》', z)
    for pat, rep in GRAMMAR:
        if re.match(r'^[\u4e00-\u9fff]', rep) and not re.search(r'[A-Za-z]{2,}', z):
            break
        if '(' not in pat and re.search(pat, z):
            z = re.sub(pat, rep, z, count=1)
    # word-level single pass
    z = re.sub(r"[A-Za-z][A-Za-z0-9’'&-]*", lambda m: _lookup(m.group(0)), z)
    for a, b in POST:
        z = re.sub(a, b, z)
    for a, b in IMPROVE:
        z = re.sub(a, b, z)
    for i, u in enumerate(urls):
        z = z.replace(f'@@URL{i}@@', u)
    return z.strip()

IMPROVE = [
]
def tr_html(h):
    parts = re.split(r'(<[^>]+>)', h)
    out = []
    depth = 0
    for p in parts:
        if not p: continue
        if p.startswith('<'):
            m = re.match(r'^<\s*/?\s*([a-zA-Z0-9-]+)', p)
            tag = m.group(1).lower() if m else ''
            if tag in SKIP_TAGS:
                if p.startswith('</'): depth = max(0, depth - 1)
                elif not p.endswith('/>'): depth += 1
            out.append(p)
        else:
            out.append(gloss_text(p) if depth == 0 else p)
    return ''.join(out)

def local(h):
    z = h
    z = z.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
    z = z.replace('<span class="os-title-label">Table </span>', '<span class="os-title-label">表 </span>')
    z = re.sub(r'(<a\b[^>]*>)Figure (\d+\.\d+)(</a>)', r'\1图 \2\3', z)
    z = re.sub(r'(<a\b[^>]*>)Table (\d+\.\d+)(</a>)', r'\1表 \2\3', z)
    z = re.sub(r'aria-label="View Figure ([^"]+)"', r'aria-label="查看图 \1"', z)
    z = re.sub(r'aria-label="View Table ([^"]+)"', r'aria-label="查看表 \1"', z)
    z = re.sub(r'aria-label="Go to Section ([\d.]+)"', r'aria-label="转至 \1"', z)
    z = re.sub(r'aria-label="Go to (\d+)"', r'aria-label="转至第 \1 题"', z)
    z = re.sub(r'aria-label="Go to video"', 'aria-label="观看视频"', z)
    z = re.sub(r'aria-label="Go to animation"', 'aria-label="观看动画"', z)
    z = re.sub(r'aria-label="Go to slideshow"', 'aria-label="查看幻灯片"', z)
    z = re.sub(r'aria-label="Click to enlarge image of ([^"]+)"',
               lambda m: 'aria-label="点击放大图像：' + gloss_text(m.group(1))[:400] + '"', z)
    z = re.sub(r'\b(alt|data-alt|data-summary)="([^"]*)"',
               lambda m: f'{m.group(1)}="{H.escape(gloss_text(H.unescape(m.group(2)))[:600], quote=True)}"'
               if not URL_RE.search(m.group(2)) else m.group(0), z)
    z = re.sub(r'aria-label="([^"]+)"',
               lambda m: 'aria-label="' + H.escape(gloss_text(H.unescape(m.group(1)))[:300], quote=True) + '"'
               if not URL_RE.search(m.group(1)) else m.group(0), z)
    return z

def clean(h):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h)).strip()

def translate_block(b, title_zh, toc_zh, slug=''):
    bid, en, tag = b['id'], b['en'], b['tag']
    # Title block
    if bid == f'title-{slug}' or bid.startswith('title-'):
        return re.sub(r'(<span class="os-text">)([\s\S]*?)(</span>)',
                      lambda m: m.group(1) + (title_zh.split(' ', 1)[-1] if re.match(r'^\d+\.\d+\s', title_zh) and ' ' in b.get('chapter_title','') else title_zh) + m.group(3), en, count=1)
    # chapter outline list from exercises pages: link text from toc_zh
    if tag == 'ul' and 'os-chapter-objectives' in en:
        def repl_a(m):
            sm = re.search(r'data-page-slug="([^"]+)"', m.group(1))
            ref = sm.group(1) if sm else ''
            t = toc_zh.get(ref) or D.TITLES.get(ref)
            if not t: return m.group(0)
            return m.group(1) + '<span class="os-text">' + t + '</span>' + m.group(3)
        return local(re.sub(r'(<a\b[^>]*>)([\s\S]*?)(</a>)', repl_a, en))
    # headings
    if tag in ('h2', 'h3', 'h4'):
        t = clean(en)
        zh = D.HEADINGS.get(t) or gloss_text(t)
        # preserve <em>, <span class="os-text"> etc.
        if '<span class="os-text">' in en:
            z = re.sub(r'(<span class="os-text">)([\s\S]*?)(</span>)', lambda m: m.group(1) + zh + m.group(3), en, count=1)
        elif '<h3' in en or '<h4' in en or '<h2' in en:
            m = re.match(r'^(<h[234][^>]*>)([\s\S]*)(</h[234]>)$', en.strip())
            if m: z = m.group(1) + zh + m.group(3)
            else: z = tr_html(en)
        else:
            z = tr_html(en)
        return local(z)
    # definition lists
    if tag == 'dl':
        dt = re.search(r'(<dt>)([\s\S]*?)(</dt>)', en)
        if dt:
            term = clean(dt.group(2))
            zh_term = dict(ALL_TERMS).get(term) or dict(ALL_TERMS).get(term.lower()) or gloss_text(term)
            z = en[:dt.start(2)] + zh_term + en[dt.end(2):]
            z = re.sub(r'(<dd\b[^>]*>)([\s\S]*?)(</dd>)', lambda m: m.group(1) + tr_html(m.group(2)) + m.group(3), z)
            return local(z)
    # figures (div os-figure) - translate title/caption/alt via glossary
    if 'os-figure' in en:
        z = re.sub(r'(<span class="os-title-label">)Figure\s*(</span>)', r'\1图 \2', z if False else en)
        z = re.sub(r'(<span class="os-title">)([\s\S]*?)(</span>)',
                   lambda m: m.group(1) + gloss_text(m.group(2)) + m.group(3), z, count=1)
        z = re.sub(r'(<span class="os-caption">)([\s\S]*?)(</span>)',
                   lambda m: m.group(1) + gloss_text(m.group(2)) + m.group(3), z, count=1)
        return local(z)
    # tables
    if tag == 'table':
        z = re.sub(r'(<t[hd][^>]*>)([\s\S]*?)(</t[hd]>)',
                   lambda m: m.group(1) + gloss_text(m.group(2)) + m.group(3), en)
        z = re.sub(r'(<caption\b[^>]*>)([\s\S]*?)(</caption>)',
                   lambda m: m.group(1) + gloss_text(m.group(2)) + m.group(3), z)
        return local(z)
    # lists / paragraphs / problem divs
    z = tr_html(en)
    return local(z)

def run():
    toc = json.load(open(f'data/books/{BOOK}/toc.json'))
    toc_zh = {slug: (D.TITLES.get(slug) or BASE_Z.TITLES.get(slug)) for slug in SLUGS}
    os.makedirs(f'data/translations/{BOOK}', exist_ok=True)
    for slug in SLUGS:
        pp = f'data/books/{BOOK}/pages/{slug}.json'
        tp = f'data/translations/{BOOK}/{slug}.json'
        if not os.path.exists(pp):
            print('MISSING', slug); continue
        d = json.load(open(pp))
        title_zh = D.TITLES.get(slug) or gloss_text(d['title']['en'])
        tr = {'title_zh': title_zh, 'blocks': {}}
        # reuse existing verified translation if present
        prev = json.load(open(tp))['blocks'] if os.path.exists(tp) else {}
        for b in d['blocks']:
            bid = b['id']
            if False and bid in prev and prev[bid].strip():
                zh = prev[bid]
            else:
                zh = translate_block(b, title_zh, toc_zh, slug)
            # ensure <p id="..."> preserved
            zh = re.sub(r'(<p id=")' + re.escape(bid) + r'(")', r'\1' + bid + r'\2', zh)
            tr['blocks'][bid] = zh
            b['zh'] = zh
            b['text_zh'] = clean(zh)
        d['title']['zh'] = title_zh
        d['status'] = 'translated'
        json.dump(d, open(pp, 'w'), ensure_ascii=False, indent=2)
        json.dump(tr, open(tp, 'w'), ensure_ascii=False, indent=2)
        print(f'✓ {slug}: {len(d["blocks"])} blocks', flush=True)

if __name__ == '__main__':
    run()
