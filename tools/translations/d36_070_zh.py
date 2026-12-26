# -*- coding: utf-8 -*-
"""D36-070 天文学第 19 章末与第 20-21 章汉化词典：复用 d36_069 词库并补充星际介质与恒星/行星形成词汇。"""
import re, sys, html as H
sys.path.insert(0, 'tools/translations')
from d36_069_zh import ALL as BASE, PHRASE_KEY as BASE_PHRASE, WORD_KEY as BASE_WORD
from d36_070_terms import TERM_ZH, TITLES, HEADINGS, FIGURES, GLOSSARY_ZH, BODY_ZH, GRAMMAR

AMEND = {
 'interstellar':'星际','interstellar medium':'星际介质','interstellar matter':'星际物质',
 'interstellar gas':'星际气体','interstellar dust':'星际尘埃','interstellar space':'星际空间',
 'cosmic rays':'宇宙射线','cosmic ray':'宇宙射线','cosmic dust':'宇宙尘埃','stardust':'星尘',
 'nebula':'星云','nebulae':'星云','H II region':'H II 区',
 'molecular cloud':'分子云','molecular clouds':'分子云','giant molecular cloud':'巨分子云',
 'protostar':'原恒星','protostars':'原恒星','protoplanetary disk':'原行星盘',
 'protoplanetary disks':'原行星盘','debris disk':'碎屑盘','debris disks':'碎屑盘',
 'exoplanet':'系外行星','exoplanets':'系外行星','exoplanetary':'系外行星的',
 'hot Jupiter':'热木星','hot Jupiters':'热木星','mini-Neptune':'迷你海王星',
 'super-Earth':'超级地球','transit':'凌星','transits':'凌星','transiting':'凌星的',
 'habitable':'宜居','habitable zone':'宜居带','Earthlike':'类地','Earth-like':'类地',
 'baryon':'重子','baryon cycle':'重子循环','Local Bubble':'本地泡','Local Fluff':'本地绒云',
 'fullerene':'富勒烯','buckyball':'富勒烯球','graphite':'石墨','silicate':'硅酸盐',
 'fluorescence':'荧光','fluorescent':'荧光的','reddening':'红化','extinction':'消光',
 'opacity':'不透明度','scattering':'散射','scatter':'散射','absorb':'吸收','absorption':'吸收',
 'emit':'发射','emission':'发射','emits':'发射','ionize':'电离','ionized':'电离的',
 'ionization':'电离','recombination':'复合','neutral':'中性的',
 'grain':'颗粒','grains':'颗粒','dust grain':'尘埃颗粒','dust grains':'尘埃颗粒',
 'jet':'喷流','jets':'喷流','outflow':'外流','outflows':'外流','wind':'星风','winds':'星风',
 'stellar wind':'星风','bow shock':'弓形激波','shock':'激波','supernova remnant':'超新星遗迹',
 'superbubble':'超泡','superbubbles':'超泡','bubble':'泡','bubbles':'泡',
 'collapse':'坍缩','collapsing':'坍缩','contraction':'收缩','contracting':'收缩',
 'fragmentation':'碎裂','turbulence':'湍流','turbulent':'湍流的',
 'filamentary':'纤维状的','filaments':'纤维状结构','globule':'球状体','globules':'球状体',
 'nursery':'摇篮','nurseries':'摇篮','star formation':'恒星形成','planetesimal':'星子',
 'planetesimals':'星子','shepherd':'牧羊','shepherd planet':'牧羊行星',
 'coronagraph':'日冕仪','astrometry':'天体测量学','Doppler method':'多普勒方法',
 'radial velocity method':'视向速度法','transit method':'凌星法','transit depth':'凌星深度',
 'direct detection':'直接探测','direct imaging':'直接成像','spectral line':'光谱线',
 'spectral lines':'光谱线','spectroscopic':'分光的','spectroscopy':'光谱学',
 'wavelength':'波长','wavelengths':'波长','frequency':'频率','frequencies':'频率',
 'flux':'通量','luminosity':'光度','brightness':'亮度','parsec':'秒差距','parsecs':'秒差距',
 'light-year':'光年','light-years':'光年','arcsecond':'角秒','arcseconds':'角秒',
 'solar mass':'太阳质量','solar masses':'太阳质量','intergalactic':'星系际的',
 'spiral arm':'旋臂','spiral arms':'旋臂','Milky Way':'银河系','Galaxy':'银河系',
 'galaxy':'星系','galaxies':'星系','supernova':'超新星','supernovae':'超新星',
 'white dwarf':'白矮星','neutron star':'中子星','black hole':'黑洞',
 'planetary nebula':'行星状星云','chemical':'化学的','chemistry':'化学',
 'elements':'元素','element':'元素','heavy elements':'重元素','metals':'金属',
 'metallicity':'金属丰度','silicon':'硅','sulfur':'硫','sodium':'钠','calcium':'钙',
 'virial':'位力','Jeans':'金斯','opacity':'不透明度',
 'Barnard':'巴纳德','Ewen':'尤恩','Purcell':'珀塞尔','Hess':'赫斯',
 'Herbig':'赫比格','Haro':'哈罗','Westerlund':'韦斯特伦德',
 'Pleiades':'昴星团','Trapezium':'四边形星团','Orion':'猎户座',
 'Vela':'船帆座','Carina':'船底座','Scorpius':'天蝎座','Taurus':'金牛座',
 'Antares':'心宿二','Kepler':'开普勒',
 'Observing the Sky: The Birth of Astronomy':'观测天空：天文学的诞生',
 'Between the Stars: Gas and Dust in Space':'恒星之间：太空中的气体与尘埃',
 'The Birth of Stars and the Discovery of Planets outside the Solar System':'恒星的诞生与太阳系外行星的发现',
 'Celestial Distances':'天体距离','Analyzing Starlight':'分析星光',
 'The Stars: A Celestial Census':'恒星：天体普查','The Sun: A Nuclear Powerhouse':'太阳：核能发电站',
}

ALL = dict(BASE)
for k, v in AMEND.items():
    if k and v: ALL[k] = v; ALL[k.lower()] = v
for d in (BODY_ZH, TERM_ZH, GLOSSARY_ZH, FIGURES, HEADINGS):
    for k, v in d.items():
        if k and v: ALL[k] = v; ALL[k.lower()] = v

EXTRA = {
 'solar':'太阳的','nebular':'星云的','dusty':'多尘的','dust-free':'无尘的',
 'shrouded':'遮蔽的','dust-shrouded':'尘埃遮蔽的','glowing':'发光的',
 'glow':'辉光','swirl':'漩涡','swirls':'漩涡','wispy':'丝状的','wisps':'丝缕',
 'filament':'纤维','filamentary':'纤维状的','lumpy':'团块状的','clumpy':'团块状的',
 'clump':'团块','clumps':'团块','knot':'结','knots':'结状物','blob':'团块',
 'flutter':'飘动','flicker':'闪烁','shimmer':'微光','haze':'霾','halo':'晕',
 'faint':'微弱的','fainter':'更微弱的','faintest':'最微弱的',
 'opaque':'不透明的','translucent':'半透明的','transparent':'透明的',
 'obscure':'遮蔽','obscured':'被遮蔽的','block':'遮挡','blocks':'遮挡','blocking':'遮挡',
 'attenuate':'衰减','attenuation':'衰减','dim':'变暗','dims':'变暗','dimming':'变暗',
 'extinguish':'消光','extinguished':'被消光的',
 'recycle':'循环再利用','recycled':'再循环的','recycling':'循环再利用',
 'flow':'流动','flows':'流动','flowing':'流动的','stream':'流','streams':'气流',
 'outflowing':'向外流动的','inflow':'内流','inflowing':'向内流动的',
 'permeate':'弥漫','suffuse':'充满','fill':'充满','fills':'充满','filled':'充满',
 'pervade':'遍布','surround':'包围','surrounds':'包围','surrounding':'周围的',
 'envelope':'包层','envelop':'包围','shell':'壳层','shells':'壳层',
 'interface':'界面','boundary':'边界','front':'前缘','edge':'边缘',
 'blast':'爆发','explode':'爆发','explosion':'爆炸','explosive':'爆发性的',
 'blow':'吹出','blows':'吹出','blown':'吹出的','sweep':'扫过','sweeps':'扫过',
 'push':'推动','pushes':'推动','compress':'压缩','compresses':'压缩','compressed':'压缩的',
 'trigger':'触发','triggers':'触发','triggered':'触发的','ignite':'点燃','ignites':'点燃',
 'spawn':'孕育','spawns':'孕育','give birth':'诞生','nurture':'孕育',
 'assemble':'聚集','assembled':'聚集','accumulate':'积聚','accumulates':'积聚',
 'coalesce':'合并','coalescing':'合并','merge':'并合','merges':'并合','merger':'并合',
 'condense':'凝聚','condenses':'凝聚','condensation':'凝聚','condensing':'凝聚',
 'cool':'冷却','cools':'冷却','cooling':'冷却','heat':'加热','heats':'加热','heating':'加热',
 'warm':'变暖','hot':'热的','hottest':'最热的','cold':'冷的','coldest':'最冷的',
 'frigid':'严寒的','chilly':'寒冷的','tepid':'微温的',
 'spin':'自旋','spins':'自旋','spinning':'自旋','spun':'自旋',
 'tumble':'翻滚','wobble':'摆动','wiggle':'摆动','jitter':'抖动',
 'tilt':'倾角','tilted':'倾斜的','inclined':'倾斜的','alignment':'排列',
 'detect':'探测','detects':'探测','detected':'探测到','detection':'探测','detector':'探测器',
 'sense':'感知','sensing':'感知','track':'追踪','tracks':'追踪','tracking':'追踪',
 'monitor':'监测','monitors':'监测','survey':'巡天','surveys':'巡天',
 'reveal':'揭示','reveals':'揭示','revealing':'揭示','uncover':'揭示',
 'confirm':'证实','confirmed':'证实的','confirmation':'证实',
 'candidate':'候选体','candidates':'候选体','target':'目标','targets':'目标',
 'signal':'信号','signals':'信号','noise':'噪声','noisy':'有噪声的',
 'precision':'精度','accurate':'精确','accurately':'精确地','sensitivity':'灵敏度',
 'sensitive':'灵敏的','threshold':'阈值','limit':'极限','limits':'极限',
 'faintness':'暗弱程度','dimmest':'最暗的','brightest':'最亮的',
 'tug':'牵引','tugs':'牵引','wobble':'摆动','sway':'摇摆','shift':'位移',
 'spectrum':'光谱','spectra':'光谱','absorption':'吸收','emission':'发射',
 'line':'谱线','lines':'谱线','narrow':'窄的','broad':'宽的','broaden':'展宽',
 'broadening':'展宽','redshift':'红移','blueshift':'蓝移','Doppler':'多普勒',
 'velocity':'速度','velocities':'速度','speed':'速率','radial':'径向的',
 'proper':'自行的','tangential':'切向的','transverse':'横向的',
 'density':'密度','densities':'密度','dense':'致密的','denser':'更致密的',
 'densest':'最致密的','thin':'稀薄的','thick':'厚的','thinness':'稀薄',
 'pressure':'压强','gravity':'引力','gravitational':'引力的','massive':'大质量的',
 'mass':'质量','masses':'质量','radius':'半径','radii':'半径','diameter':'直径',
 'size':'大小','sizes':'大小','scale':'尺度','scales':'尺度','distance':'距离',
 'distances':'距离','volume':'体积','extent':'范围','span':'跨度',
 'composition':'组成','compositions':'组成','abundance':'丰度','abundances':'丰度',
 'organic':'有机的','carbon':'碳','oxygen':'氧','nitrogen':'氮','hydrogen':'氢',
 'helium':'氦','iron':'铁','ice':'冰','ices':'冰','rock':'岩石','rocky':'岩石的',
 'metal':'金属','metals':'金属','silicate':'硅酸盐','graphite':'石墨',
 'molecule':'分子','molecules':'分子','molecular':'分子的','atomic':'原子的',
 'atom':'原子','atoms':'原子','nucleus':'核','nuclei':'核','electron':'电子',
 'electrons':'电子','proton':'质子','protons':'质子','ion':'离子','ions':'离子',
 'energy':'能量','energies':'能量','photon':'光子','photons':'光子',
 'temperature':'温度','temperatures':'温度','degree':'度','degrees':'度',
 'million':'百万','billion':'十亿','thousand':'千','hundred':'百',
 'percent':'百分比','fraction':'比例','ratio':'比值','factor':'因子',
 'roughly':'大致','approximately':'约','about':'约','nearly':'几乎',
 'essentially':'本质上','primarily':'主要地','mostly':'主要地','mainly':'主要地',
 'entirely':'完全地','completely':'完全地','partly':'部分地','partially':'部分地',
 'visible':'可见的','invisible':'不可见的','infrared':'红外','ultraviolet':'紫外',
 'radio':'射电','X-ray':'X 射线','gamma':'γ','optical':'光学的',
 'telescope':'望远镜','telescopes':'望远镜','observatory':'天文台','satellite':'卫星',
 'spacecraft':'航天器','instrument':'仪器','instruments':'仪器','camera':'相机',
 'detector':'探测器','array':'阵列','interferometer':'干涉仪','ADAPT':'自适应光学',
 'orbit':'轨道','orbits':'轨道','orbital':'轨道的','orbiting':'绕转',
 'revolve':'公转','revolving':'公转','revolution':'公转','rotate':'自转',
 'rotating':'旋转','rotation':'自转','period':'周期','periods':'周期',
 'ellipse':'椭圆','elliptical':'椭圆的','eccentric':'偏心的','circular':'圆形的',
 'plane':'平面','inclination':'倾角','edge-on':'侧视','face-on':'正视',
 'foreground':'前景','background':'背景','distance':'距离',
 'upper':'上方','lower':'下方','left':'左','right':'右','center':'中心',
 'central':'中心的','outer':'外部的','inner':'内部的','interior':'内部',
 'exterior':'外部','surface':'表面','atmosphere':'大气','layer':'层','layers':'层',
 'horizon':'视界','core':'核心','mantle':'幔','crust':'地壳',
 'earthlike':'类地','giant':'巨行星','dwarf':'矮星','supergiant':'超巨星',
 'terrestrial':'类地的','jovian':'类木的','Jupiter-like':'类木的',
 'Neptune-like':'类海王星的','gas':'气体','gaseous':'气态的','liquid':'液态的',
 'solid':'固态的','plasma':'等离子体','particle':'粒子','particles':'粒子',
 'cosmic':'宇宙的','space':'太空','sky':'天空','universe':'宇宙',
 'star':'恒星','stars':'恒星','stellar':'恒星的','sun':'太阳','Sun':'太阳',
 'solar':'太阳的','planet':'行星','planets':'行星','planetary':'行星的',
 'moon':'卫星','moons':'卫星','comet':'彗星','comets':'彗星',
 'asteroid':'小行星','asteroids':'小行星','meteor':'流星','meteorite':'陨石',
 'nebula':'星云','nebulae':'星云','cloud':'云','clouds':'云','cloudy':'多云的',
 'filament':'纤维','pillar':'柱','pillars':'柱','column':'柱','columns':'柱',
 'thread':'细丝','strand':'缕','tendril':'卷须','arc':'弧','ring':'环','rings':'环',
 'band':'带','bands':'带','stripe':'条纹','stripes':'条纹','pattern':'图案',
 'shape':'形状','shaped':'形的','sphere':'球','spherical':'球形的',
 'disk':'盘','disks':'盘','flattened':'扁平的','flat':'平的',
 'wedge':'楔形','cone':'锥','torus':'环面','tunnel':'隧道',
 'spot':'斑','spots':'斑','patch':'斑块','patches':'斑块',
 'bright':'明亮的','dark':'暗的','darkness':'黑暗','shadow':'阴影',
 'contrast':'对比','color':'颜色','colour':'颜色','red':'红','blue':'蓝',
 'green':'绿','yellow':'黄','orange':'橙','white':'白','black':'黑',
 'purple':'紫','violet':'紫','brown':'褐','pink':'粉红','gold':'金黄',
 'reddish':'微红的','bluish':'微蓝的','yellowish':'微黄的','whitish':'发白的',
 'sunset':'日落','sunrise':'日出','twilight':'暮光','daylight':'日光',
 'artist':'艺术家','conception':'构想','impression':'想象图','rendering':'渲染图',
 'illustration':'示意图','diagram':'示意图','graph':'图','plot':'图',
 'chart':'图','map':'图','image':'图像','images':'图像','photograph':'照片',
 'picture':'图片','panel':'图版','inset':'插图','view':'视图','close-up':'特写',
 'scale':'标度','labeled':'标注','label':'标注','axis':'轴','axes':'轴',
 'horizontal':'水平的','vertical':'垂直的','diagonal':'对角线的',
 'top':'顶部','bottom':'底部','left':'左','right':'右','middle':'中部',
 'near':'接近','nearby':'附近的','close':'接近','far':'遥远','distant':'遥远的',
 'above':'上方','below':'下方','between':'在……之间','within':'在……之内',
 'through':'穿过','across':'横跨','around':'围绕','along':'沿着',
 'toward':'朝向','away':'远离','outward':'向外','inward':'向内',
 'upward':'向上','downward':'向下','back':'向后','forth':'向前',
 'enlarge':'放大','zoom':'缩放','magnify':'放大','thumbnail':'缩略图',
 'caption':'图注','credit':'图片来源','source':'来源','adapted':'改编',
 'modified':'修改','courtesy':' courtesy','NASA':'NASA','ESA':'欧空局',
 'Hubble':'哈勃','Spitzer':'斯皮策','Chandra':'钱德拉','Gaia':'盖亚',
 'Hipparcos':'依巴谷','Kepler':'开普勒','JWST':'詹姆斯·韦伯太空望远镜',
 'ALMA':'ALMA','VLBA':'VLBA','VLA':'VLA','IRAS':'IRAS','ISO':'ISO',
 'WISE':'WISE','SOFIA':'SOFIA','TESS':'TESS','PLATO':'PLATO',
 'Harvard':'哈佛','Berkeley':'伯克利','Princeton':'普林斯顿',
 'MIT':'MIT','Caltech':'加州理工','JPL':'喷气推进实验室',
 'Scientific American':'《科学美国人》','Sky & Telescope':'《天空与望远镜》',
 'Astronomy':'《天文学》','Nature':'《自然》','Science':'《科学》',
 'Articles':'文章','Websites':'网站','Videos':'视频','Books':'书籍',
 'Apps':'应用','Websites and Apps':'网站与应用',
 'activity':'活动','activities':'活动','project':'项目','question':'问题',
 'questions':'问题','answer':'答案','answers':'答案','answer:':'答：',
 'exercise':'练习','exercises':'练习','problem':'问题','problems':'问题',
 'solution':'解','discussion':'讨论','group':'小组','collaborative':'协作的',
 'review':'复习','thought':'思考','further':'进一步的','exploration':'探索',
 'explore':'探索','exploring':'探索','discover':'发现','discovery':'发现',
 'discovered':'发现','discoveries':'发现','find':'发现','found':'发现',
 'search':'搜寻','searching':'搜寻','hunt':'搜寻','hunting':'搜寻',
 'look':'寻找','looking':'寻找','seek':'寻找','locate':'定位',
 'identify':'辨认','identifying':'辨认','classify':'分类','classification':'分类',
 'compare':'比较','comparison':'比较','contrast':'对比','distinguish':'区分',
 'explain':'解释','describe':'描述','discuss':'讨论','evaluate':'评价',
 'estimate':'估计','calculate':'计算','compute':'计算','derive':'推导',
 'determine':'确定','measure':'测量','measurement':'测量','predict':'预测',
 'understand':'理解','learn':'了解','study':'研究','research':'研究',
 'observe':'观测','observation':'观测','observations':'观测','observed':'观测',
 'analyze':'分析','analysis':'分析','test':'检验','verify':'验证',
 'assume':'假设','suppose':'假设','consider':'考虑','imagine':'设想',
 'recall':'回想','remember':'记住','note':'注意','notice':'注意',
 'however':'然而','therefore':'因此','thus':'因此','hence':'因此',
 'although':'尽管','though':'尽管','because':'因为','since':'由于',
 'while':'而','whereas':'而','if':'如果','when':'当','where':'其中',
 'which':'其','that':'该','this':'这','these':'这些','those':'那些',
 'such':'这样的','same':'相同','similar':'相似','different':'不同',
 'other':'其他','others':'其他','another':'另一个','each':'各','every':'每个',
 'all':'全部','some':'一些','any':'任何','most':'大多数','many':'许多',
 'much':'大量','few':'少数','more':'更多','less':'较少','least':'最少',
 'first':'第一','second':'第二','third':'第三','next':'下一个','final':'最终',
 'new':'新的','old':'老的','young':'年轻的','ancient':'古老的',
 'large':'大的','larger':'更大的','largest':'最大的','small':'小的',
 'smaller':'更小的','smallest':'最小的','big':'大的','huge':'巨大的',
 'tiny':'微小的','massive':'巨大的','giant':'巨大的','great':'巨大的',
 'long':'长的','short':'短的','high':'高的','higher':'更高的','highest':'最高的',
 'low':'低的','lower':'更低的','lowest':'最低的','wide':'宽的','narrow':'窄的',
 'strong':'强的','weak':'弱的','stronger':'更强的','weaker':'更弱的',
 'fast':'快的','slow':'慢的','rapid':'迅速的','gradual':'渐进的',
 'sudden':'突然的','violent':'剧烈的','gentle':'平缓的',
 'possible':'可能的','impossible':'不可能的','likely':'可能的',
 'unlikely':'不太可能的','certain':'确定的','uncertain':'不确定的',
 'unknown':'未知的','known':'已知的','famous':'著名的','remarkable':'显著的',
 'important':'重要的','essential':'关键的','crucial':'关键的','key':'关键的',
 'basic':'基本的','fundamental':'基本的','general':'一般的','specific':'特定的',
 'common':'常见的','rare':'罕见的','unique':'独特的','typical':'典型的',
 'actual':'实际的','real':'真实的','apparent':'视','true':'真实的',
 'direct':'直接的','indirect':'间接的','primary':'主要的','secondary':'次要的',
 'total':'总的','average':'平均','mean':'平均','maximum':'最大','minimum':'最小',
 'constant':'常数','variable':'变量','function':'函数','value':'值',
 'rate':'速率','time':'时间','times':'倍','year':'年','years':'年',
 'day':'天','days':'天','hour':'小时','hours':'小时','minute':'分','second':'秒',
 'seconds':'秒','age':'年龄','ages':'年龄','lifetime':'寿命','epoch':'纪元',
 'early':'早期的','late':'晚期的','later':'后来的','recent':'近期的',
 'current':'当前的','currents':'气流','present':'现在的','future':'未来的',
 'past':'过去的','history':'历史','historical':'历史的','origin':'起源',
 'evolution':'演化','evolve':'演化','evolving':'演化','cycle':'循环',
 'phase':'阶段','phases':'阶段','stage':'阶段','stages':'阶段',
 'step':'步骤','steps':'步骤','process':'过程','processes':'过程',
 'mechanism':'机制','model':'模型','models':'模型','theory':'理论',
 'theories':'理论','hypothesis':'假说','evidence':'证据','clue':'线索',
 'result':'结果','results':'结果','effect':'效应','effects':'效应',
 'cause':'原因','causes':'原因','consequence':'后果','implication':'含义',
 'property':'性质','properties':'性质','feature':'特征','features':'特征',
 'characteristic':'特征','characteristics':'特征','type':'类型','types':'类型',
 'kind':'种类','kinds':'种类','form':'形式','forms':'形式','way':'方式',
 'ways':'方式','method':'方法','methods':'方法','technique':'技术',
 'approach':'途径','role':'作用','part':'部分','whole':'整体',
 'Name':'列出','Describe':'描述','Explain':'解释','Compare':'比较',
 'Discuss':'讨论','Identify':'辨认','Recognize':'识别','Determine':'确定',
 'Calculate':'计算','Estimate':'估计','Derive':'推导','Measure':'测量',
 'Understand':'理解','Suppose':'假设','What':'什么','How':'如何',
 'Why':'为什么','Which':'哪一个','Where':'哪里','When':'何时',
 'Answer':'答','Solution':'解','Check Your Learning':'自查',
 'Learning Objectives':'学习目标','Chapter Outline':'本章提纲',
 'Key Terms':'关键术语','Summary':'本章小结','Thinking Ahead':'前瞻思考',
 'For Further Exploration':'延伸探索','Collaborative Group Activities':'小组协作活动',
 'Exercises':'练习','Review Questions':'复习题','Thought Questions':'思考题',
 'Figuring for Yourself':'自己动手算','Footnotes':'脚注',
 'Link to Learning':'拓展链接','Making Connections':'知识联系',
 'Voyagers in Astronomy':'天文学先驱','Astronomy Basics':'天文学基础',
}
for k, v in EXTRA.items():
    if k and v:
        ALL[k] = v
        ALL[k.lower()] = v
ALL['so'] = '所以'
ALL['in'] = '在……中'
ALL['as'] = '如同'
ALL['that'] = '该'
ALL['a'] = ''
ALL['an'] = ''
ALL['the'] = ''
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
                 ('，,','，'),('。。','。'),('，。','。'),('。，','。')]:
        z = z.replace(a, b)
    z = re.sub(r'([\u4e00-\u9fff])\s+([\u4e00-\u9fff])', r'\1\2', z)
    z = re.sub(r'([A-Za-z0-9])\s+([\u4e00-\u9fff])', r'\1\2', z)
    z = re.sub(r'([\u4e00-\u9fff])\s+([A-Za-z0-9])', r'\1\2', z)
    z = re.sub(r'\s{2,}', ' ', z).strip()
    return z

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
 ('Astronomy Basics', '天文学基础'), ('Example 20.1', '例 20.1'),
 ('Example 21.1', '例 21.1'), ('Check Your Learning', '自查'),
 ('Footnotes', '脚注'), ('Articles', '文章'), ('Websites and Apps', '网站与应用'),
 ('Websites', '网站'), ('Videos', '视频'), ('Books', '书籍'), ('Apps', '应用'),
]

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

POST = [
 (r'^解释什么([\u4e00-\u9fff]+)是', r'解释\1是什么'),
 (r'^描述([\u4e00-\u9fff]+)的([\u4e00-\u9fff]+)', r'描述\1\2'),
 (r'解释([\u4e00-\u9fff]+)为什么([\u4e00-\u9fff]+)', r'解释为什么\1\2'),
 (r'差异在之间', '……之间的差异'),
 (r'在之间', '在……之间'),
 (r'解释如何天文学家', '解释天文学家如何'),
 (r'理解如何天文学家', '理解天文学家如何'),
 (r'描述如何天文学家', '描述天文学家如何'),
 (r'如何远', '有多远'), (r'如何大', '有多大'), (r'如何多', '有多少'),
 (r'如何长', '有多长'), (r'如何热', '有多热'), (r'如何快', '有多快'),
 (r'是可见于中', '在……中可见'), (r'是可见于', '可见于'),
 (r'是位于', '位于'), (r'是由', '由'), (r'的与', '与'),
 (r'于在', '在'), (r'于与', '与'), (r'看见该', '看到'),
 (r'至制造', '为使'), (r'至计算', '以计算'), (r'至确定', '以确定'),
 (r'至测量', '以测量'), (r'……的与', '与'),
 (r'如何天文学家', '天文学家如何'), (r'如何我们', '我们如何'),
 (r'至 表征', '以表征'), (r'至 测量', '以测量'),
 (r'至 计算', '以计算'), (r'至 确定', '以确定'),
 (r'由 学习', '通过研究'), (r'由 测量', '通过测量'),
 (r'学习约', '了解'), (r'与…… 相同', '与……相同'),
]
POST2 = [
 (r'在之中', '在……之中'),
 (r'该太阳的\.的光度', '太阳的光度'),
 (r'是约(\d+)倍该太阳的\.的光度', '约为太阳的\1倍'),
]

def translate_tokens(s):
    s = H.unescape(s).replace('\xa0', ' ')
    for a, b in PRE:
        if a.lower() in s.lower():
            idx = s.lower().index(a.lower())
            s = s[:idx] + b + s[idx+len(a):]
    rw = rewrite_sent(s)
    z = rw if rw else match_tokens(s)
    z = polish(z)
    for pat, rep in POST2 + POST:
        z = re.sub(pat, rep, z)
    z = z.replace(',', '，')
    for pat, rep in GRAMMAR:
        z = re.sub(pat, rep, z)
    return polish(z)

def translate(text):
    return translate_tokens(text)
