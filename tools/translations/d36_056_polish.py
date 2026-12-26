# -*- coding: utf-8 -*-
"""D36-056 句法与残余词修订：中文语序 + 高频动词形态补译。"""
import re

# 高频英文动词/形容词/名词形态补译（仅用于残余替换）
RESIDUAL = {
 'packaging':'包裹','resisting':'对抗','gravity':'重力','constant':'恒定',
 'upright':'直立','balanced':'平衡','excess':'过度','preventing':'预防',
 'misaligned':'错位','dislocated':'脱位','entirely':'完全','stable':'稳定',
 'maintenance':'维持','broken':'分解','extreme':'极端','cold':'寒冷',
 'shivering':'寒战','random':'随机','integrated':'整合','powerfully':'有力',
 'integrity':'完整性','independently':'独立','unique':'特有','shaped':'形',
 'like':'如','clock':'时钟','defecation':'排便','acting':'作用','itself':'自身',
 'anchored':'锚定','innervated':'受神经支配','closer':'更近','depolarizes':'去极化',
 'cycling':'循环','cross':'交叉','exposed':'暴露','covers':'覆盖','cocked':'待发',
 'etc':'等','breakdown':'分解','efficient':'高效','buildup':'累积','given':'给定',
 'dmd':'杜氏肌营养不良','impairments':'障碍','complete':'完成','capable':'能够',
 'enhance':'增强','handle':'处理','medical':'医学','desmosomes':'桥粒',
 'hollow':'中空','joined':'连接','greatest':'最大','affected':'受影响',
 'assist':'辅助','volume':'容积','cage':'笼','feed':'供给','collection':'集合',
 'communicate':'通讯','emerges':'出现','alzheimer':'阿尔茨海默','balanced':'平衡',
 'preventing':'预防','mysia':'肌鞘','created':'产生','cylindrical':'柱状',
 'explain':'解释','describe':'描述','compare':'比较','contrast':'对比',
 'following':'以下','above':'上述','below':'下述','figure':'图','table':'表',
 'section':'节','chapter':'章','visit':'访问','watch':'观看','click':'点击',
 'video':'视频','animation':'动画','link':'链接','slide':'幻灯片',
 'volume':'容积','units':'单位','diameter':'直径','length':'长度','mass':'质量',
 'oxygen':'氧','glucose':'葡萄糖','mitochondria':'线粒体','enzyme':'酶',
 'reaction':'反应','reactions':'反应','substrate':'底物','product':'产物',
 'concentration':'浓度','gradient':'梯度','difference':'差异','similar':'相似',
 'distance':'距离','speed':'速度','direction':'方向','position':'位置',
 'time':'时间','temperature':'温度','pressure':'压力','force':'力',
 'stimulus':'刺激','stimuli':'刺激','response':'反应','responses':'反应',
 'membrane':'膜','channel':'通道','channels':'通道','receptor':'受体',
 'protein':'蛋白质','proteins':'蛋白质','molecule':'分子','molecules':'分子',
 'ion':'离子','ions':'离子','sodium':'钠','potassium':'钾','calcium':'钙',
 'chloride':'氯','water':'水','blood':'血液','fluid':'液体',
 'cell':'细胞','cells':'细胞','tissue':'组织','tissues':'组织',
 'organ':'器官','organs':'器官','body':'身体','system':'系统','systems':'系统',
 'muscle':'肌','muscles':'肌','fiber':'纤维','fibers':'纤维','tendon':'肌腱',
 'bone':'骨','bones':'骨','joint':'关节','joints':'关节','nerve':'神经',
 'axon':'轴突','dendrite':'树突','synapse':'突触','neuron':'神经元',
 'brain':'脑','cord':'索','spine':'脊柱','head':'头','neck':'颈','back':'背',
 'arm':'臂','forearm':'前臂','hand':'手','finger':'手指','thumb':'拇指',
 'leg':'小腿','thigh':'大腿','foot':'足','toe':'趾','shoulder':'肩','hip':'髋',
 'knee':'膝','elbow':'肘','wrist':'腕','abdomen':'腹','chest':'胸','thorax':'胸',
 'skin':'皮肤','eye':'眼','mouth':'口','tongue':'舌','jaw':'颌','face':'面',
 'anterior':'前','posterior':'后','superior':'上','inferior':'下',
 'medial':'内侧','lateral':'外侧','proximal':'近侧','distal':'远侧',
 'superficial':'浅','deep':'深','internal':'内部','external':'外部',
 'left':'左','right':'右','upper':'上','lower':'下','middle':'中',
 'large':'大','small':'小','long':'长','short':'短','thick':'粗','thin':'细',
 'strong':'强','weak':'弱','rapid':'迅速','slow':'慢','fast':'快',
 'repeated':'重复','repeatedly':'反复','gradual':'逐渐','sudden':'突然',
 'voluntary':'随意','involuntary':'不随意','automatic':'自动',
 'contract':'收缩','contracts':'收缩','relax':'舒张','relaxes':'舒张',
 'depolarize':'去极化','repolarize':'复极化','hyperpolarize':'超极化',
 'release':'释放','releases':'释放','bind':'结合','binds':'结合',
 'open':'开放','opens':'开放','close':'关闭','closes':'关闭',
 'produce':'产生','produces':'产生','generate':'产生','generates':'产生',
 'cause':'引起','causes':'引起','result':'导致','results':'导致',
 'allow':'使能够','allows':'使能够','enable':'使能够','enables':'使能够',
 'provide':'提供','provides':'提供','support':'支持','supports':'支持',
 'protect':'保护','protects':'保护','control':'控制','controls':'控制',
 'regulate':'调节','regulates':'调节','maintain':'维持','maintains':'维持',
 'move':'移动','moves':'运动','flex':'屈','flexes':'屈','extend':'伸','extends':'伸',
 'rotate':'旋转','rotates':'旋转','pull':'牵拉','pulls':'牵拉','push':'推',
 'insert':'止于','inserts':'止于','originate':'起自','originates':'起自',
 'attach':'附着','attaches':'附着','connect':'连接','connects':'连接',
 'cross':'跨越','pass':'通过','passes':'通过','travel':'传导','travels':'传导',
 'spread':'扩散','spreads':'扩散','diffuse':'扩散','diffuses':'扩散',
 'enter':'进入','enters':'进入','exit':'离开','leave':'离开',
 'increase':'增加','increases':'增加','decrease':'减少','decreases':'减少',
 'reduce':'减少','reduces':'减少','rise':'升高','fall':'下降',
 'found':'发现','located':'位于','situated':'位于','positioned':'位于',
 'called':'称为','known':'已知','named':'命名','referred':'称为',
 'used':'使用','using':'使用','use':'使用','consists':'由……组成',
 'composed':'组成','includes':'包括','include':'包括','contains':'包含',
 'such':'此类','example':'例','examples':'例','because':'因为','since':'由于',
 'although':'尽管','however':'然而','therefore':'因此','thus':'因此',
 'whereas':'而','while':'而','during':'在……期间','after':'在……之后',
 'before':'在……之前','through':'穿过','throughout':'贯穿','between':'……之间',
 'within':'……之内','without':'无','across':'跨','along':'沿','around':'围绕',
 'toward':'朝向','away':'远离','into':'进入','onto':'到……上','from':'自',
 'with':'与','by':'由','for':'为','to':'至','of':'的','in':'于','on':'于','at':'于',
 'and':'与','or':'或','but':'但','not':'不','no':'无','is':'是','are':'是',
 'was':'是','were':'是','be':'是','been':'是','has':'具有','have':'具有',
 'can':'能够','could':'能够','may':'可以','will':'将','would':'会','must':'必须',
 'should':'应当','the':'','a':'','an':'','this':'此','that':'该','these':'这些',
 'those':'那些','it':'其','its':'其','their':'其','our':'我们的','your':'你的',
 'you':'你','we':'我们','they':'它们','one':'一','two':'两','three':'三',
 'four':'四','five':'五','six':'六','seven':'七','eight':'八','nine':'九','ten':'十',
 'first':'第一','second':'第二','third':'第三','each':'每','every':'每','all':'所有',
 'some':'某些','many':'许多','most':'大多数','more':'更多','less':'较少','few':'少数',
 'other':'其他','another':'另一','same':'相同','different':'不同的','only':'仅',
 'also':'也','very':'非常','than':'比','then':'继而','both':'两者','either':'任一',
}

SYN = [
 # 常见 "A of B" → "B的A"
 # 介词短语后置 → 前置（"X于Y" 保持，但 "是Y于X" 调整）
 # 逗号/句号空格规范
 (r'\s*,\s*', '，'),
 (r'\s*\.\s*', '。'),
 (r'\s*;\s*', '；'),
 (r'\s*\(\s*', '（'),
 (r'\s*\)\s*', '）'),
 (r'\s*\[\s*', '['),
 (r'\s*\]\s*', ']'),
  (r'（\s*', '（'),
 (r'\s*）', '）'),
 
]

def polish(z):
    z = z.replace('是由……组成的器官各种', '是由多种整合组织组成的器官')
    z = z.replace('由……组成各种整合组织', '由多种整合组织组成')
    for pat, rep in RESIDUAL.items():
        z = re.sub(r'(?<![A-Za-z一-龥])' + re.escape(pat) + r'(?![A-Za-z一-龥])', rep, z)
    for pat, rep in SYN:
        z = re.sub(pat, rep, z)
    z = re.sub(r'\s*([，。；：、？！])\s*', r'\1', z)
    z = z.replace('的的', '的').replace('与与', '与').replace('为为', '为')
    z = z.replace('是是', '是').replace('于于', '于').replace('至至', '至')
    z = z.replace('由由', '由').replace('其其', '其').replace('，。', '。')
    z = re.sub(r'（\s*([^）]*?)\s*）', r'（\1）', z)
    z = re.sub(r'\s+', ' ', z)
    return z

# 模块级安全替换（词边界，不触及 HTML 标签与 URL）
_WORD_MAP = {k: v for k, v in RESIDUAL.items() if k.isascii() and re.fullmatch(r'[A-Za-z][A-Za-z\-]*', k)}
_WORD_RE = re.compile(r'(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in sorted(_WORD_MAP, key=len, reverse=True)) + r')(?![A-Za-z])')

# 英文连写残余（术语紧邻）与常见汉语句法修复
COMPOUND = [
 ('resistinggravity', '对抗重力'), ('dislocatedentirely', '完全脱位'),
 ('extremecold', '极端寒冷'), ('wikimediacommons', '维基共享资源'), ('trauma', '创伤'),
 ('mysia', '肌鞘'), ('shield', '屏障'), ('integrity', '完整性'),
 ('acetylcholinesterase', '乙酰胆碱酯酶'), ('terminology', '术语'),
 ('dimensional', '维'), ('interior', '内部'), ('previous', '先前'),
 ('absence', '缺乏'), ('ultimately', '最终'), ('intense', '强烈'),
 ('decreased', '降低'), ('slower', '较慢'), ('switched', '转换'),
 ('switch', '转换'), ('projecting', '突出'), ('bundled', '成束'),
 ('fires', '发放'), ('pumped', '泵出'), ('working', '工作'),
 ('enzymes', '酶'), ('keeps', '保持'), ('returns', '返回'),
 ('needs', '需要'), ('things', '事物'), ('high', '高'), ('low', '低'),
 ('biceps', '肱二头肌'), ('triceps', '肱三头肌'), ('quadriceps', '股四头肌'),
 ('traveling', '传导'), ('travel', '传导'), ('brief', '短暂'),
 ('briefly', '短暂地'), ('subsequent', '随后'), ('subsequently', '随后'),
 ('simultaneously', '同时'), ('eventually', '最终'), ('normally', '通常'),
 ('typically', '通常'), ('generally', '通常'), ('especially', '尤其'),
 ('particularly', '特别'), ('primarily', '主要'), ('secondarily', '继发'),
 ('primarily', '主要'), ('approximately', '约'), ('roughly', '约'),
 ('numerous', '众多'), ('several', '数个'), ('numerous', '众多'),
 ('identical', '相同'), ('distinct', '不同'), ('separate', '分开'),
 ('adjacent', '相邻'), ('opposite', '相对'), ('surrounding', '周围'),
 ('underlying', '下方'), ('overlying', '上方'), ('adjacent', '相邻'),
 ('throughout', '贯穿'), ('during', '在……期间'), ('following', '随后的'),
]
SYN2 = [
 (r'是由……组成的器官', '是由多种整合组织组成的器官'),
 (r'能力至([\u4e00-\u9fff]+)', r'\1的能力'),
 (r'所需至([\u4e00-\u9fff]+)', r'所需以\1'),
 (r'使能够([\u4e00-\u9fff]+)至', r'使\1能够'),
 (r'（\s*（图\s*([\d.]+)\s*）\s*）', r'（图\1）'),
 (r'（\s*图\s*([\d.]+)\s*）\s*。', r'（图\1）。'),
 (r'([\u4e00-\u9fff])的([\u4e00-\u9fff]+)促成至维持的稳态在人体内由产生热', r'\1通过产热促成体内稳态的维持'),
 (r'是([\u4e00-\u9fff]+)于([\u4e00-\u9fff]+)由', r'是由\2而\1'),
 (r'至是……之下', '受'),
 (r'与于病例的', '，在'),
 (r'，与何时', '，当'), (r'与何时', '，当'),
 (r'被分解', '被分解'), (r'，,', '，'),
 (r'包绕于鞘的致密，不规则的结缔组织称为', '由致密不规则结缔组织鞘包绕，称为'),
]
def polish_html(z):
    pass

def _polish_html(z):
    def tr_text(t):
        for a,b in COMPOUND:
            t = t.replace(a,b)
        t = _WORD_RE.sub(lambda m: _WORD_MAP[m.group(1)], t)
        t = polish(t)
        for a,b in SYN2:
            t = re.sub(a,b,t)
        return t
    return ''.join(tr_text(p) if not p.startswith('<') else p for p in re.split(r'(<[^>]+>)', z))
polish_html = _polish_html

def polish_html(z):
    def tr_text(t):
        for a,b in COMPOUND:
            t = t.replace(a,b)
        t = _WORD_RE.sub(lambda m: _WORD_MAP[m.group(1)], t)
        t = polish(t)
        for a,b in SYN2:
            t = re.sub(a,b,t)
        t = t.replace('，，', '，').replace('（ 图', '（图').replace('图10。3', '图10.3')
        t = t.replace('与于病例的', '，在').replace('，在……情况下极端寒冷', '，在极端寒冷情况下')
        t = t.replace('由作用作为', '通过作为').replace('或屏障至外部创伤', '或抵御外部创伤的屏障')
        t = t.replace('与由支持重量的器官', '并支撑腹部与盆腔器官的重量')
        t = t.replace('，当ATP被分解，热是产生', '，ATP 分解时产生热量')
        t = t.replace('ATP是分解向下，热是产生', 'ATP 分解时产生热量')
        t = t.replace('是器官该由多种整合组织组成', '是由多种整合组织组成的器官')
        t = t.replace('（称为“肌鞘”）该包绕', '（称为“肌鞘”），包绕')
        t = t.replace('，与也分隔肌纤维……之内肌', '，并将肌纤维分隔于肌内')
        t = t.replace('使肌至移动独立', '使肌能够独立运动')
        t = t.replace('包绕其与提供结构至肌作为整个', '包绕整块肌并为其提供结构支撑')
        return t
    return ''.join(tr_text(p) if not p.startswith('<') else p for p in re.split(r'(<[^>]+>)', z))
