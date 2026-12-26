# -*- coding: utf-8 -*-
"""D36-055 中文化引擎：词库 + 句式模板 + HTML 结构保留。"""
import re, html as htmllib
from d36_055_terms import TERM_ZH, TITLES, HEADINGS, FIG_TITLES
from d36_053_terms import TERM_ZH as BASE_TERM, HEADINGS as BASE_HEAD, FIG_TITLES as BASE_FIG
from d36_053_gloss import BASIC

ALL = dict(BASIC)
ALL.update(BASE_TERM)
ALL.update(TERM_ZH)
ALL.update(BASE_HEAD)
ALL.update(HEADINGS)
ALL.update(BASE_FIG)
ALL.update(FIG_TITLES)

# 高频解剖学词汇与功能词（覆盖词库未收录的普通词）
WORDS = {
 'the':'', 'a':'', 'an':'', 'of':'的', 'and':'与', 'or':'或', 'to':'至', 'in':'于',
 'on':'于', 'at':'于', 'for':'为', 'by':'由', 'from':'自', 'as':'作为', 'is':'是',
 'are':'是', 'was':'是', 'were':'是', 'be':'是', 'been':'是', 'being':'是',
 'that':'该', 'which':'其', 'this':'此', 'these':'这些', 'those':'那些',
 'it':'其', 'its':'其', 'their':'其', 'his':'其', 'her':'其', 'our':'我们的',
 'your':'你的', 'you':'你', 'we':'我们', 'they':'它们', 'one':'一', 'two':'两',
 'three':'三', 'four':'四', 'five':'五', 'six':'六', 'seven':'七', 'eight':'八',
 'nine':'九', 'ten':'十', 'first':'第一', 'second':'第二', 'third':'第三',
 'both':'两者', 'each':'每', 'every':'每', 'all':'所有', 'some':'某些',
 'many':'许多', 'most':'大多数', 'more':'更多', 'much':'大量', 'less':'较少',
 'few':'少数', 'other':'其他', 'another':'另一', 'such':'此类', 'same':'相同',
 'different':'不同的', 'only':'仅', 'also':'也', 'too':'也', 'very':'非常',
 'than':'比', 'then':'继而', 'thus':'因此', 'therefore':'因此', 'however':'然而',
 'but':'但', 'although':'尽管', 'though':'尽管', 'while':'而', 'whereas':'而',
 'because':'因为', 'since':'由于', 'if':'若', 'whether':'是否', 'when':'当……时',
 'where':'在……处', 'how':'如何', 'why':'为何', 'what':'什么',
 'can':'能够', 'could':'能够', 'may':'可以', 'might':'可能', 'must':'必须',
 'should':'应当', 'will':'将', 'would':'会', 'not':'不', 'no':'无', 'nor':'也不',
 'through':'穿过', 'throughout':'贯穿', 'across':'跨', 'between':'……之间',
 'among':'……之中', 'within':'……之内', 'without':'无', 'inside':'……内部',
 'outside':'……外部', 'above':'……上方', 'below':'……下方', 'over':'越过',
 'under':'……之下', 'around':'围绕', 'about':'约', 'approximately':'约',
 'near':'靠近', 'toward':'朝向', 'towards':'朝向', 'along':'沿', 'back':'背部',
 'up':'向上', 'down':'向下', 'out':'向外', 'off':'脱离', 'again':'再次',
 'even':'甚至', 'still':'仍然', 'just':'仅', 'ever':'曾', 'never':'从不',
 'often':'常', 'usually':'通常', 'typically':'通常', 'generally':'通常',
 'commonly':'通常', 'frequently':'频繁地', 'rarely':'很少', 'always':'始终',
 'already':'已经', 'once':'一旦', 'now':'现在', 'here':'此处', 'there':'存在',
 'either':'任一', 'neither':'两者均不', 'plus':'加', 'minus':'减', 'per':'每',
 'via':'经', 'including':'包括', 'include':'包括', 'includes':'包括',
 'for example':'例如', 'for instance':'例如', 'such as':'例如',
 'in addition':'此外', 'in addition to':'除……外', 'as a result':'因此',
 'as a result of':'由于', 'in fact':'事实上', 'in general':'一般而言',
 'in contrast':'相比之下', 'on the other hand':'另一方面', 'as well as':'以及',
 'in order to':'为了', 'in terms of':'按', 'in the case of':'在……情况下',
 'at the same time':'同时', 'a number of':'若干', 'a variety of':'多种',
 'part of':'……的一部分', 'a part of':'……的一部分', 'a kind of':'一种',
 'a type of':'一种', 'set of':'一组', 'series of':'一系列', 'one of the':'……之一',
 'make up':'构成', 'makes up':'构成', 'consist of':'由……组成',
 'consists of':'由……组成', 'composed of':'由……组成', 'is composed of':'由……组成',
 'are composed of':'由……组成', 'made up of':'由……组成',
 'result in':'导致', 'results in':'导致', 'due to':'由于', 'because of':'由于',
 'lead to':'导致', 'leads to':'导致', 'refer to':'指', 'refers to':'指',
 'referred to as':'称为', 'known as':'称为', 'called':'称为',
 'is called':'称为', 'are called':'称为', 'is known as':'称为', 'are known as':'称为',
 'is referred to as':'称为', 'are referred to as':'称为',
 'is able to':'能够', 'are able to':'能够', 'can be':'可被', 'will be':'将是',
 'may be':'可能是', 'used to':'用于', 'used for':'用于', 'is used':'被用于',
 'are used':'被用于', 'located in':'位于', 'found in':'见于',
 'is located':'位于', 'are located':'位于', 'responsible for':'负责',
 'important for':'对……重要', 'essential to':'对……必不可少',
 'essential for':'对……必不可少', 'necessary for':'为……所必需',
 'plays an important role in':'在……中发挥重要作用',
 'play a role in':'在……中发挥作用', 'plays a role in':'在……中发挥作用',
 'in the body':'在人体内', 'of the body':'人体的', 'the human body':'人体',
 'human body':'人体', 'throughout the body':'遍布全身',
 # 解剖学高频普通词
 'located':'位于', 'located at':'位于', 'located on':'位于', 'located between':'位于……之间',
 'forms':'形成', 'formed':'形成', 'forming':'形成', 'form':'形成',
 'serves':'充当', 'serve':'充当', 'serves to':'用于', 'serve to':'用于',
 'allows':'使', 'allow':'使', 'allows for':'允许', 'provide':'提供', 'provides':'提供',
 'provides for':'为……提供通道', 'articulates':'关节连接', 'articulate':'关节连接',
 'articulates with':'与……构成关节', 'articulating':'构成关节的',
 'attaches':'附着', 'attach':'附着', 'attached':'附着的', 'attachment':'附着',
 'connects':'连接', 'connect':'连接', 'connecting':'连接', 'unites':'联合', 'unite':'联合',
 'supports':'支持', 'support':'支持', 'supporting':'支持', 'protects':'保护', 'protect':'保护',
 'surrounds':'围绕', 'surround':'围绕', 'encloses':'包绕', 'enclose':'包绕',
 'contains':'含有', 'contain':'含有', 'containing':'含有', 'includes':'包括',
 'consists':'由……组成', 'associated with':'与……相关', 'associated':'相关的',
 'divided':'分为', 'divides':'分为', 'divide':'分为', 'separated':'分隔', 'separates':'分隔',
 'passes':'通过', 'pass':'通过', 'passage':'通道', 'opening':'开口', 'openings':'开口',
 'portion':'部分', 'part':'部分', 'parts':'部分', 'region':'区域', 'regions':'区域',
 'side':'侧', 'sides':'侧', 'surface':'表面', 'surfaces':'表面',
 'margin':'缘', 'border':'缘', 'edge':'边缘', 'end':'端', 'ends':'端',
 'base':'底', 'head':'头', 'body':'体', 'shaft':'体', 'neck':'颈',
 'process':'突', 'processes':'突', 'angle':'角', 'arch':'弓', 'line':'线',
 'ridge':'嵴', 'crest':'嵴', 'tubercle':'结节', 'tuberosity':'粗隆',
 'notch':'切迹', 'groove':'沟', 'sulcus':'沟', 'fossa':'窝', 'fossae':'窝',
 'foramen':'孔', 'foramina':'孔', 'canal':'管', 'meatus':'道', 'sinus':'窦',
 'cavity':'腔', 'canal':'管', 'space':'间隙', 'cleft':'裂隙', 'fissure':'裂',
 'plate':'板', 'lamina':'板', 'wall':'壁', 'walls':'壁', 'floor':'底', 'roof':'顶',
 'bone':'骨', 'bones':'骨', 'bony':'骨性的', 'cartilage':'软骨',
 'ligament':'韧带', 'ligaments':'韧带', 'tendon':'肌腱', 'muscle':'肌', 'muscles':'肌',
 'joint':'关节', 'joints':'关节', 'articular':'关节的', 'articular surface':'关节面',
 'skeleton':'骨骼', 'skeletal':'骨骼的', 'axial':'中轴', 'appendicular':'附肢的',
 'vertebral':'椎的', 'vertebra':'椎骨', 'vertebrae':'椎骨', 'spinal':'脊柱的',
 'cranial':'颅的', 'skull':'颅骨', 'facial':'面部的', 'mandibular':'下颌的',
 'maxillary':'上颌的', 'pelvic':'骨盆的', 'pubic':'耻骨的', 'iliac':'髂骨的',
 'sacral':'骶骨的', 'thoracic':'胸的', 'cervical':'颈的', 'lumbar':'腰的',
 'rib':'肋', 'ribs':'肋', 'costal':'肋的', 'sternal':'胸骨的', 'sternum':'胸骨',
 'paired':'成对的', 'unpaired':'不成对的', 'single':'单一', 'multiple':'多个',
 'adjacent':'相邻的', 'opposite':'相对的', 'corresponding':'相应的',
 'anterior':'前', 'posterior':'后', 'superior':'上', 'inferior':'下',
 'medial':'内侧', 'lateral':'外侧', 'proximal':'近侧', 'distal':'远侧',
 'superficial':'浅', 'deep':'深', 'anteriorly':'向前', 'posteriorly':'向后',
 'superiorly':'向上', 'inferiorly':'向下', 'medially':'向内', 'laterally':'向外',
 'proximally':'向近侧', 'distally':'向远侧', 'upward':'向上', 'downward':'向下',
 'forward':'向前', 'backward':'向后', 'midline':'中线', 'median':'正中',
 'vertical':'垂直', 'horizontal':'水平', 'transverse':'横', 'oblique':'斜',
 'sagittal':'矢状', 'coronal':'冠状', 'frontal':'额状', 'rotational':'旋转的',
 'large':'大', 'larger':'较大', 'largest':'最大', 'small':'小', 'smaller':'较小',
 'smallest':'最小', 'long':'长', 'short':'短', 'wide':'宽', 'narrow':'狭窄',
 'thick':'厚', 'thin':'薄', 'strong':'强', 'strongest':'最强', 'weak':'弱',
 'rounded':'圆形的', 'smooth':'光滑的', 'rough':'粗糙的', 'curved':'弯曲的',
 'flat':'扁平的', 'irregular':'不规则的', 'shallow':'浅的', 'deep':'深的',
 'upper':'上', 'lower':'下', 'middle':'中', 'left':'左', 'right':'右',
 'inner':'内', 'outer':'外', 'internal':'内部', 'external':'外部',
 'major':'主要', 'minor':'次要', 'main':'主要', 'primary':'主要', 'secondary':'继发',
 'important':'重要', 'essential':'必需', 'key':'关键', 'common':'常见', 'special':'特殊',
 'typical':'典型', 'normal':'正常', 'abnormal':'异常', 'congenital':'先天性的',
 'adult':'成年', 'embryonic':'胚胎的', 'embryo':'胚胎', 'fetal':'胎儿的', 'newborn':'新生儿',
 'young':'年轻', 'male':'男性', 'female':'女性', 'child':'儿童', 'infant':'婴儿',
 'growth':'生长', 'development':'发育', 'ossification':'骨化', 'fracture':'骨折',
 'movement':'运动', 'movements':'运动', 'motion':'运动', 'motions':'运动',
 'flexion':'屈', 'extension':'伸', 'rotation':'旋转', 'abduction':'外展', 'adduction':'内收',
 'circumduction':'环转', 'pronation':'旋前', 'supination':'旋后',
 'dorsiflexion':'背屈', 'plantar flexion':'跖屈', 'inversion':'内翻', 'eversion':'外翻',
 'protraction':'前伸', 'retraction':'后缩', 'elevation':'上提', 'depression':'下降',
 'opposition':'对掌', 'reposition':'复位', 'excursion':'侧移',
 'synovial':'滑膜的', 'fibrous':'纤维的', 'cartilaginous':'软骨的',
 'hyaline':'透明的', 'hyaline cartilage':'透明软骨', 'fibrocartilage':'纤维软骨',
 'elastic cartilage':'弹性软骨', 'dense connective tissue':'致密结缔组织',
 'collagen':'胶原', 'collagen fibers':'胶原纤维', 'elastic fibers':'弹性纤维',
 'membrane':'膜', 'capsule':'囊', 'bursa':'滑囊', 'bursae':'滑囊',
 'fluid':'液体', 'synovial fluid':'滑液', 'blood':'血液', 'vessel':'血管',
 'vessels':'血管', 'nerve':'神经', 'nerves':'神经', 
 'weight':'重量', 'bearing':'承重', 'weight-bearing':'承重', 'force':'力',
 'stress':'应力', 'strain':'应变', 'tension':'张力', 'pressure':'压力',
 'protection':'保护', 'support':'支持', 'stability':'稳定性', 'flexibility':'灵活性',
 'range':'范围', 'range of motion':'关节活动度', 'degree':'程度', 'degrees':'度',
 'type':'类型', 'types':'类型', 'classification':'分类', 'classified':'分类',
 'classify':'分类', 'based on':'基于', 'according to':'根据', 'depending on':'取决于',
 'function':'功能', 'functions':'功能', 'structure':'结构', 'structures':'结构',
 'feature':'特征', 'features':'特征', 'characteristic':'特征', 'characteristics':'特征',
 'example':'例', 'examples':'例', 'such':'此类', 'including':'包括',
 'during':'在……期间', 'after':'在……之后', 'before':'在……之前', 'birth':'出生',
 'life':'生命', 'adulthood':'成年期', 'childhood':'童年', 'aging':'衰老',
 'growth':'生长', 'repair':'修复', 'healing':'愈合', 'injury':'损伤', 'damage':'损伤',
 'disease':'疾病', 'disorder':'失调', 'pain':'疼痛', 'inflammation':'炎症',
 'wear':'磨损', 'tear':'撕裂', 'degeneration':'退变', 'osteoarthritis':'骨关节炎',
 'osteoporosis':'骨质疏松症', 'scoliosis':'脊柱侧凸', 'kyphosis':'脊柱后凸',
 'lordosis':'脊柱前凸', 'clubfoot':'马蹄内翻足', 'bursitis':'滑囊炎',
 'click':'点击', 'watch':'观看', 'view':'查看', 'see':'参见', 'visit':'访问',
 'link':'链接', 'video':'视频', 'website':'网站', 'figure':'图', 'table':'表',
 'credit':'图片来源', 'source':'来源', 'image':'图像', 'photo':'照片',
 'photograph':'照片', 'diagram':'示意图', 'illustration':'插图',
 'label':'标注', 'labeled':'标有', 'identifies':'标示', 'identify':'识别',
 'shows':'显示', 'show':'显示', 'shown':'所示', 'depicts':'描绘',
 'demonstrates':'演示', 'demonstrate':'演示', 'indicates':'表明', 'indicate':'表明',
 'presents':'呈现', 'present':'呈现', 'compares':'比较', 'compare':'比较',
 'question':'问题', 'questions':'问题', 'answer':'答案', 'answers':'答案',
 'following':'以下', 'which':'哪项', 'select':'选择', 'choose':'选择',
 'true':'正确', 'false':'错误', 'best':'最佳', 'most likely':'最可能',
 'describe':'描述', 'discuss':'讨论', 'explain':'解释', 'define':'定义',
 'list':'列出', 'name':'命名', 'identify':'识别', 'compare':'比较',
 'distinguish':'区分', 'summarize':'概述', 'outline':'概述', 'evaluate':'评价',
 'why':'为何', 'how':'如何', 'what':'什么', 'where':'何处', 'when':'何时',
 'test':'检验', 'research':'研究', 'study':'研究', 'studies':'研究',
 'exercise':'运动', 'physical':'身体的', 'activity':'活动', 'load':'负荷',
 'articular':'关节的', 'articular capsule':'关节囊', 'articular cartilage':'关节软骨',
 'joint cavity':'关节腔', 'synovial membrane':'滑膜', 'synovial fluid':'滑液',
 'ligament':'韧带', 'ligaments':'韧带', 'tendon':'肌腱', 'tendons':'肌腱',
 'fibrous':'纤维的', 'collagenous':'胶原的', 'reticular':'网状的',
 'pectoral':'胸的', 'pelvic':'骨盆的', 'scapular':'肩胛骨的', 'clavicular':'锁骨的',
 'humeral':'肱骨的', 'radial':'桡骨的', 'ulnar':'尺骨的', 'carpal':'腕的',
 'metacarpal':'掌的', 'tarsal':'跗的', 'metatarsal':'跖的', 'femoral':'股骨的',
 'tibial':'胫骨的', 'fibular':'腓骨的', 'patellar':'髌的', 'sacral':'骶的',
 'iliac':'髂的', 'ischial':'坐骨的', 'cranial':'颅的', 'nasal':'鼻的',
 'orbital':'眶的', 'temporal':'颞的', 'frontal':'额的', 'occipital':'枕的',
 'sphenoid':'蝶骨的', 'ethmoid':'筛骨的', 'zygomatic':'颧骨的', 'palatine':'腭的',
 'lacrimal':'泪的', 'vomer':'犁骨的', 'mandibular':'下颌的', 'maxillary':'上颌的',
 'hyoid':'舌骨的', 'manubrium':'胸骨柄', 'xiphoid':'剑突',
 'anteriorly':'向前', 'posteriorly':'向后', 'superiorly':'向上', 'inferiorly':'向下',
 'medially':'向内侧', 'laterally':'向外侧', 'proximally':'向近侧', 'distally':'向远侧',
 'bilaterally':'双侧', 'unilaterally':'单侧', 'symmetrically':'对称地',
 'slightly':'略微', 'significantly':'显著地', 'directly':'直接地', 'primarily':'主要地',
 'especially':'尤其', 'particularly':'特别', 'mainly':'主要', 'often':'常',
 'usually':'通常', 'generally':'通常', 'typically':'通常',
 'both':'两者', 'either':'任一', 'neither':'两者均不', 'each':'每', 'every':'每',
 'another':'另一', 'others':'其他', 'other':'其他', 'same':'相同',
 'still':'仍然', 'also':'也', 'too':'也', 'only':'仅', 'just':'仅',
 'more':'更多', 'most':'大多数', 'less':'较少', 'least':'最少', 'much':'大量',
 'many':'许多', 'few':'少数', 'several':'数个', 'numerous':'众多', 'various':'各种',
 'through':'穿过', 'across':'跨', 'over':'越过', 'under':'……之下',
 'between':'……之间', 'among':'……之中', 'along':'沿', 'around':'围绕',
 'into':'进入', 'onto':'到……上', 'upon':'在……上', 'within':'……之内',
 'without':'无', 'with':'与', 'from':'自', 'by':'由', 'to':'至', 'for':'为',
 'of':'的', 'in':'于', 'on':'于', 'at':'于', 'as':'作为', 'and':'与', 'or':'或',
 'is':'是', 'are':'是', 'be':'是', 'been':'是', 'was':'是', 'were':'是',
 'has':'具有', 'have':'具有', 'had':'具有', 'having':'具有',
 'can':'能够', 'may':'可以', 'will':'将', 'should':'应当', 'must':'必须', 'could':'能够',
 'not':'不', 'no':'无', 'but':'但', 'if':'若', 'when':'当……时', 'while':'而',
 'because':'因为', 'since':'由于', 'although':'尽管', 'however':'然而', 'thus':'因此',
}
ALL.update(WORDS)

# 词组优先，长词优先
KEY = sorted(ALL.keys(), key=len, reverse=True)
# 修正冲突
for k in ('the','a','an','of','and','or','to','in','on','at','for','by','from','as','is','are','with','into','onto','function','functions','base','bases','be','basic','basically','plasma','still','only','just','also','long','short','most','more','less','large','small','bone','bones','joint','joints','process','processes','body','head','neck','arch','line','ridge','fossa','foramen','plate','wall','floor','space','region','side','surface','margin','border','end','portion','support','movement','movements','muscle','muscles','ligament','ligaments','cartilage','skeleton','skull','vertebra','vertebrae','rib','ribs','upper','lower','middle','left','right','anterior','posterior','superior','inferior','medial','lateral','proximal','distal','superficial','deep','internal','external','inner','outer','paired','unpaired','adjacent','single','multiple'):
    ALL[k] = WORDS.get(k, ALL.get(k, TERM_ZH.get(k, ALL.get(k, k))))

def match_tokens(s):
    out, i, n = [], 0, len(s)
    while i < n:
        c = s[i]
        if c.isalnum() or c in "’'-":
            best = None
            for key in KEY:
                L = len(key)
                if L <= n - i and s[i:i+L].lower() == key:
                    if i + L == n or not (s[i+L].isalnum() or s[i+L] in "’'-"):
                        if best is None or L > len(best):
                            best = key
            if best:
                out.append(ALL[best])
                i += len(best)
                continue
            j = i + 1
            while j < n and (s[j].isalnum() or s[j] in "’'-"):
                j += 1
            w = s[i:j]
            out.append(ALL.get(w.lower(), ALL.get(w, w)))
            i = j
            continue
        out.append(c)
        i += 1
    return out

def cleanup(z):
    z = re.sub(r'\s+', '', z)
    for a, b in [('的之','的'),('之的','的'),('的的','的'),('与与','与'),('为为','为'),
                 ('是是','是'),('于于','于'),('由由','由'),('至至','至'),('了了','了'),
                 ('，,','，'),('。。','。'),('称为为','称为'),('为称为','称为'),
                 ('为为','为'),('由由','由'),('其其','其'),('与为','为'),('的为','的'),
                 ('在在','在'),('至至','至'),('于为','为'),('为与','与'),('是于','是'),
                 ('的是','是'),('的与','与')]:
        z = z.replace(a, b)
    return z

def translate_tokens(s):
    return cleanup(''.join(match_tokens(phrase_replace(s))))

def zh_inline(s):
    s = re.sub(r'^Figure (\d+(?:\.\d+)?)$', r'图 \1', s)
    s = re.sub(r'^Table (\d+(?:\.\d+)?)$', r'表 \1', s)
    return TERM_ZH.get(s, TERM_ZH.get(s.lower(), s))

SENTENCES = [
 (r'^Which of the following is not (.+?)\?$', r'以下哪项不是\1？'),
 (r'^Which of the following is (.+?)\?$', r'以下哪项是\1？'),
 (r'^Which of the following (.+?)\?$', r'以下哪项\1？'),
 (r'^Which of these (.+?)\?$', r'以下哪项\1？'),
 (r'^Which (.+?)\?$', r'哪项\1？'),
 (r'^What is the (.+?)\?$', r'\1是什么？'),
 (r'^What are the (.+?)\?$', r'\1有哪些？'),
 (r'^What is (.+?)\?$', r'\1是什么？'),
 (r'^What are (.+?)\?$', r'\1有哪些？'),
 (r'^Why is (.+?)\?$', r'为什么\1？'),
 (r'^Why does (.+?)\?$', r'为什么\1？'),
 (r'^How does (.+?)\?$', r'\1如何？'),
 (r'^How is (.+?)\?$', r'\1如何？'),
 (r'^Where is (.+?)\?$', r'\1位于何处？'),
 (r'^Compare and contrast (.+?) and (.+?)\.$', r'比较\1与\2的异同。'),
 (r'^Compare (.+?) with (.+?)\.$', r'比较\1与\2。'),
 (r'^Distinguish between (.+?) and (.+?)\.$', r'区分\1与\2。'),
 (r'^Explain why (.+?)\.$', r'解释为何\1。'),
 (r'^Explain how (.+?)\.$', r'解释\1如何发生。'),
 (r'^Explain (.+?)\.$', r'解释\1。'),
 (r'^Describe how (.+?)\.$', r'描述\1如何发生。'),
 (r'^Describe the (.+?) of (.+?)\.$', r'描述\2的\1。'),
 (r'^Describe (.+?)\.$', r'描述\1。'),
 (r'^Discuss the role of (.+?) in (.+?)\.$', r'讨论\1在\2中的作用。'),
 (r'^Discuss (.+?)\.$', r'讨论\1。'),
 (r'^Define (.+?)\.$', r'定义\1。'),
 (r'^Identify (.+?)\.$', r'指出\1。'),
 (r'^List (.+?)\.$', r'列出\1。'),
 (r'^Outline (.+?)\.$', r'概述\1。'),
 (r'^Summarize (.+?)\.$', r'概述\1。'),
]

def translate(text):
    s = htmllib.unescape(text).replace('\xa0', ' ')
    if '<math' in s:
        return s
    t = s.strip()
    if t.startswith('Figure ') or t.startswith('Table ') or t in TERM_ZH or t.lower() in TERM_ZH:
        return zh_inline(t)
    for pat, rep in SENTENCES:
        m = re.match(pat, t, flags=re.I)
        if m:
            caps = [translate_tokens(g) if g else '' for g in m.groups()]
            idx = 0
            def sub(mm):
                nonlocal idx
                v = caps[idx] if idx < len(caps) else ''
                idx += 1
                return v
            return cleanup(re.sub(r'\\\d', sub, rep))
    return translate_tokens(s)

EXTRA = {
# 高频词补全
'hip':'髋', 'knee':'膝', 'shoulder':'肩', 'connective':'结缔', 'elbow':'肘',
'disc':'椎间盘', 'found':'见于', 'lesser':'小', 'intervertebral':'椎间', 'spine':'脊柱',
'ramus':'支', 'condyles':'髁', 'girdle':'带', 'interosseous':'骨间', 'united':'联合',
'glenoid':'关节盂', 'epiphyseal':'骨骺的', 'spinous':'棘', 'mesenchyme':'间充质',
'hinge':'铰链', 'curvature':'弯曲', 'cage':'廓', 'malleolus':'踝', 'running':'跑步',
'septum':'中隔', 'functionally':'功能上', 'bending':'弯曲', 'ball-and-socket':'球窝',
'cruciate':'交叉', 'mobility':'活动度', 'jaw':'颌', 'due':'由于', 'expanded':'扩展',
'phalanx':'指骨', 'radioulnar':'桡尺', 'collateral':'副', 'projection':'突起',
'fusion':'融合', 'epicondyle':'上髁', 'pivot':'车轴', 'conchae':'鼻甲', 'joins':'连接',
'runs':'延伸', 'palate':'腭', 'sciatic':'坐骨', 'uniaxial':'单轴', 'multiaxial':'多轴',
'anchored':'锚定', 'curve':'弯曲', 'cuneiform':'楔骨', 'sinuses':'窦', 'concha':'鼻甲',
'week':'周', 'saddle':'鞍状', 'articulations':'关节', 'roughened':'粗糙的',
'phalanges':'指（趾）骨', 'intrinsic':'内在', 'petrous':'岩', 'sutures':'缝',
'extended':'伸展', 'condyloid':'髁状', 'immobile':'不能活动的', 'socket':'窝',
'projecting':'突出', 'supported':'受支撑', 'glenohumeral':'盂肱', 'paranasal':'鼻旁',
'spans':'跨越', 'elongated':'细长的', 'maxilla':'上颌骨', 'fractures':'骨折',
'projects':'突出', 'sacroiliac':'骶髂', 'arches':'弓', 'bud':'芽', 'lip':'唇',
'curves':'弯曲', 'endochondral':'软骨内', 'arthritis':'关节炎', 'cartilages':'软骨',
'styloid':'茎突', 'underlying':'下方的', 'plates':'板', 'so':'因此', 'exit':'出口',
'dense':'致密', 'females':'女性', 'known':'已知', 'age':'年龄', 'flexed':'屈曲的',
'connected':'连接', 'trochanter':'转子', 'biaxial':'双轴', 'side-to-side':'侧向',
'jaws':'颌', 'prominent':'显著', 'temporomandibular':'颞下颌', 'tunnel':'隧道',
'blow':'击打', 'u-shaped':'U 形', 'numbered':'编号的', 'acromioclavicular':'肩锁',
'radiocarpal':'桡腕', 'lubricating':'润滑', 'supplies':'供应', 'junction':'连接处',
'named':'命名', 'bump':'隆起', 'sella':'鞍', 'turcica':'蝶鞍', 'strength':'强度',
'finger':'手指', 'surgical':'外科', 'anchors':'锚定', 'fused':'融合的',
'curvatures':'弯曲', 'supraspinous':'棘上', 'fourth':'第四', 'coracoid':'喙',
'olecranon':'鹰嘴', 'forensic':'法医', 'ear':'耳', 'carotid':'颈动脉', 'artery':'动脉',
'coronoid':'冠突', 'concave':'凹的', 'toe':'趾', 'moveable':'可活动的', 'nose':'鼻',
'nuchal':'项', 'twisting':'扭转', 'margins':'缘', 'padding':'衬垫', 'wider':'较宽',
'fifth':'第五', 'metacarpophalangeal':'掌指', 'sacrospinous':'骶棘',
'sacrotuberous':'骶结节', 'buds':'芽', 'diaphysis':'骨干', 'atlantoaxial':'寰枢',
'plantar':'跖', 'resists':'抵抗', 'walking':'行走', 'sensory':'感觉', 'landmarks':'标志',
'protuberance':'隆凸', 'sitting':'坐', 'greatest':'最大', 'expansion':'扩展',
'classifications':'分类', 'intramembranous':'膜内', 'trochlear':'滑车',
'carpometacarpal':'腕掌', 'ischiopubic':'坐耻', 'brim':'界线', 'replacement':'替代',
'like':'如', 'mastoid':'乳突', 'felt':'触及', 'oval-shaped':'卵圆形', 'slight':'轻微',
'males':'男性', 'wings':'翼', 'pterygoid':'翼突', 'air-filled':'含气',
'animation':'动画', 'tooth':'牙', 'swelling':'肿胀', 'faces':'面', 'pulposus':'髓核',
'auricular':'耳状', 'sternoclavicular':'胸锁', 'spanning':'跨越', 'mobile':'可动的',
'forces':'力', 'acromial':'肩峰', 'deltoid':'三角肌', 'subpubic':'耻骨下',
'inlet':'入口', 'quadriceps':'股四头肌', 'tibiofibular':'胫腓', 'rotate':'旋转',
'intracapsular':'囊内', 'gliding':'滑动', 'rotator':'旋转肌', 'cuff':'袖',
'labrum':'唇', 'talocrural':'距小腿', 'divisions':'分部', 'supraorbital':'眶上',
'referred':'称为', 'optic':'视', 'chin':'颏', 'gradually':'逐渐', 'anulus':'纤维环',
'initially':'最初', 'defined':'定义', 'comes':'来自', 'radiograph':'X 线片',
'interphalangeal':'指（趾）间', 'outlet':'出口', 'rubbing':'摩擦', 'femoris':'股骨',
'heel':'足跟', 'ground':'地面', 'rheumatoid':'类风湿', 'infratemporal':'颞下',
'acoustic':'听', 'wing':'翼', 'magnum':'大孔', 'ovale':'卵圆孔', 'lambdoid':'人字',
'positions':'位置', 'attachments':'附着', 'retained':'保留', 'upright':'直立',
'weakness':'无力', 'fibrosus':'纤维', 'passing':'经过', 'facing':'朝向', 'pad':'垫',
'firmly':'牢固地', 'craniosynostosis':'颅缝早闭', 'borders':'缘', 'flexor':'屈肌',
'retinaculum':'支持带', 'anterior-posterior':'前后', 'sprain':'扭伤', 'tutorial':'教程',
'ball':'球', 'lengthening':'延长', 'epiphysis':'骨骺', 'straightening':'伸直',
'extrinsic':'外在', 'treatments':'治疗', 'intertarsal':'跗骨间', 'injured':'损伤的',
'boundaries':'边界', 'eyeball':'眼球', 'arises':'起自', 'ridges':'嵴',
'crista':'鸡冠', 'galli':'鸡冠', 'fractured':'骨折的', 'corner':'角', 'year':'年',
'mental':'颏', 'spines':'棘', 'facets':'关节面', 'relation':'关系',
'herniated':'突出', 'starting':'起始', 'narrowed':'狭窄的', 'ossify':'骨化',
'indirect':'间接', 'outstretched':'伸展的', 'tubercles':'结节', 'epicondyles':'上髁',
'intercondylar':'髁间', 'rami':'支', 'sesamoid':'籽骨', 'crosses':'交叉',
'q-angle':'Q 角', 'metatarsophalangeal':'跖趾', 'rotates':'旋转',
'synchondroses':'软骨结合', 'annular':'环状', 'interzone':'间区', 'locate':'定位',
'forehead':'额', 'looking':'观察', 'bounded':'界定的', 'depth':'深度',
'prominence':'隆起', 'diagonally':'斜向', 'closing':'闭合', 'lacerum':'破裂',
'thickened':'增厚', 'hypophyseal':'垂体', 'rotundum':'圆孔', 'spinosum':'棘孔',
'cribriform':'筛状', 'falls':'下落', 'oral':'口腔', 'prior':'先于', 'tongue':'舌',
'septal':'中隔', 'flexible':'柔韧', 'passageway':'通道', 'jugular':'颈静脉',
'sacrococcygeal':'骶尾', 'coccygeal':'尾骨', 'pronounced':'明显', 'unknown':'未知',
'weakened':'减弱', 'adjacent':'相邻的', 'by':'由', 'between':'……之间',
'ligament':'韧带', 'ligaments':'韧带', 'joint':'关节', 'joints':'关节',
'bone':'骨', 'bones':'骨', 'cartilage':'软骨', 'tendon':'肌腱', 'muscle':'肌',
'muscles':'肌', 'process':'突', 'processes':'突', 'body':'体', 'head':'头',
'neck':'颈', 'arch':'弓', 'line':'线', 'ridge':'嵴', 'crest':'嵴', 'notch':'切迹',
'groove':'沟', 'fossa':'窝', 'foramen':'孔', 'canal':'管', 'cavity':'腔',
'plate':'板', 'wall':'壁', 'floor':'底', 'roof':'顶', 'space':'间隙',
'region':'区域', 'side':'侧', 'surface':'表面', 'margin':'缘', 'border':'缘',
'end':'端', 'portion':'部分', 'skeleton':'骨骼', 'skull':'颅骨', 'vertebra':'椎骨',
'vertebrae':'椎骨', 'rib':'肋', 'ribs':'肋', 'sternum':'胸骨',
'upper':'上', 'lower':'下', 'middle':'中', 'left':'左', 'right':'右',
'anterior':'前', 'posterior':'后', 'superior':'上', 'inferior':'下',
'medial':'内侧', 'lateral':'外侧', 'proximal':'近侧', 'distal':'远侧',
'inner':'内', 'outer':'外', 'internal':'内部', 'external':'外部',
'paired':'成对的', 'unpaired':'不成对的', 'single':'单一', 'large':'大',
'small':'小', 'long':'长', 'short':'短', 'thick':'厚', 'thin':'薄',
'wide':'宽', 'narrow':'狭窄', 'strong':'强', 'rounded':'圆形', 'smooth':'光滑',
'rough':'粗糙', 'curved':'弯曲', 'flat':'扁平', 'shallow':'浅', 'deep':'深',
'major':'主要', 'minor':'次要', 'main':'主要', 'primary':'主要', 'secondary':'继发',
'important':'重要', 'essential':'必需', 'key':'关键', 'common':'常见',
'typical':'典型', 'normal':'正常', 'abnormal':'异常', 'adult':'成年',
'embryonic':'胚胎的', 'embryo':'胚胎', 'fetal':'胎儿的', 'newborn':'新生儿',
'male':'男性', 'female':'女性', 'growth':'生长', 'development':'发育',
'ossification':'骨化', 'fracture':'骨折', 'movement':'运动', 'movements':'运动',
'motion':'运动', 'motions':'运动', 'support':'支持', 'protection':'保护',
'stability':'稳定性', 'flexibility':'灵活性', 'weight':'重量', 'bearing':'承重',
'function':'功能', 'functions':'功能', 'structure':'结构', 'structures':'结构',
'feature':'特征', 'features':'特征', 'type':'类型', 'types':'类型',
'classification':'分类', 'classified':'分类', 'example':'例', 'examples':'例',
'located':'位于', 'articulates':'构成关节', 'articulating':'构成关节的',
'allows':'使', 'allow':'使', 'provides':'提供', 'provide':'提供', 'serves':'充当',
'serve':'充当', 'forms':'形成', 'formed':'形成', 'forming':'形成', 'form':'形成',
'contains':'含有', 'contain':'含有', 'surrounds':'围绕', 'encloses':'包绕',
'attaches':'附着', 'connects':'连接', 'unites':'联合', 'supports':'支持',
'protects':'保护', 'passes':'通过', 'passage':'通道', 'opening':'开口',
'openings':'开口', 'divides':'分为', 'separates':'分隔', 'associated':'相关',
'vertical':'垂直', 'horizontal':'水平', 'transverse':'横', 'oblique':'斜',
'sagittal':'矢状', 'coronal':'冠状', 'frontal':'额状', 'midline':'中线',
'median':'正中', 'anteriorly':'向前', 'posteriorly':'向后', 'superiorly':'向上',
'inferiorly':'向下', 'medially':'向内', 'laterally':'向外', 'proximally':'向近侧',
'distally':'向远侧', 'upward':'向上', 'downward':'向下', 'forward':'向前',
'backward':'向后', 'axial':'中轴', 'appendicular':'附肢的', 'vertebral':'椎的',
'cranial':'颅的', 'facial':'面部的', 'mandibular':'下颌的', 'maxillary':'上颌的',
'pelvic':'骨盆的', 'pubic':'耻骨的', 'iliac':'髂骨的', 'sacral':'骶骨的',
'thoracic':'胸的', 'cervical':'颈的', 'lumbar':'腰的', 'costal':'肋的',
'sternal':'胸骨的', 'bony':'骨性的', 'articular':'关节的', 'synovial':'滑膜的',
'fibrous':'纤维的', 'cartilaginous':'软骨的', 'hyaline':'透明的',
'joint cavity':'关节腔', 'synovial fluid':'滑液', 'synovial membrane':'滑膜',
'articular capsule':'关节囊', 'articular cartilage':'关节软骨',
'dense connective tissue':'致密结缔组织', 'fibrous connective tissue':'纤维结缔组织',
'hyaline cartilage':'透明软骨', 'fibrocartilage':'纤维软骨',
'range of motion':'关节活动度', 'endochondral ossification':'软骨内成骨',
'intramembranous ossification':'膜内成骨', 'quadriceps femoris':'股四头肌',
'crista galli':'鸡冠', 'sella turcica':'蝶鞍', 'nucleus pulposus':'髓核',
'anulus fibrosus':'纤维环', 'rotator cuff':'肩袖', 'glenoid cavity':'关节盂',
'hard palate':'硬腭', 'nasal septum':'鼻中隔', 'thoracic cage':'胸廓',
'pectoral girdle':'肩带', 'pelvic girdle':'骨盆带', 'hip bone':'髋骨',
'hip joint':'髋关节', 'knee joint':'膝关节', 'shoulder joint':'肩关节',
'elbow joint':'肘关节', 'ankle joint':'踝关节', 'vertebral column':'脊柱',
'brain case':'脑颅', 'facial bones':'面颅骨', 'true ribs':'真肋',
'false ribs':'假肋', 'floating ribs':'浮肋', 'intervertebral disc':'椎间盘',
'flexion':'屈', 'extension':'伸', 'rotation':'旋转', 'abduction':'外展',
'adduction':'内收', 'circumduction':'环转', 'pronation':'旋前', 'supination':'旋后',
'dorsiflexion':'背屈', 'plantar flexion':'跖屈', 'inversion':'内翻', 'eversion':'外翻',
'protraction':'前伸', 'retraction':'后缩', 'elevation':'上提', 'depression':'下降',
'opposition':'对掌', 'reposition':'复位', 'excursion':'侧移',
'figure':'图', 'table':'表', 'credit':'图片来源', 'watch':'观看', 'view':'查看',
'see':'参见', 'visit':'访问', 'video':'视频', 'link':'链接', 'animation':'动画',
'question':'问题', 'questions':'问题', 'answer':'答案', 'answers':'答案',
'following':'以下', 'which':'哪项', 'describe':'描述', 'discuss':'讨论',
'explain':'解释', 'define':'定义', 'list':'列出', 'identify':'识别', 'compare':'比较',
'distinguish':'区分', 'summarize':'概述', 'outline':'概述', 'evaluate':'评价',
}
ALL.update(EXTRA)
for k, v in EXTRA.items():
    ALL[k.lower()] = v
ALL.update(WORDS)
for k in ('the','a','an','of','and','or','to','in','on','at','for','by','from','as','is','are','with','into','onto','function','functions','base','bases','be','basic','basically','plasma','still','only','just','also','long','short','most','more','less','large','small','bone','bones','joint','joints','process','processes','body','head','neck','arch','line','ridge','fossa','foramen','plate','wall','floor','space','region','side','surface','margin','border','end','portion','support','movement','movements','upper','lower','middle','left','right','anterior','posterior','superior','inferior','medial','lateral','proximal','distal','superficial','deep','internal','external','inner','outer','paired','unpaired','adjacent','single','multiple','column','base','articular','root','canal','meatus','sinus','cavity','fissure','suture','symphysis','condyle','trochanter','tubercle','tuberosity','crest','spine','tip','pad','lip','wing','body','face','course','point','line','band','strap','ring','cap','dome','shelf','bridge','roof','floor','margin','border','edge','zone','area','tract','bundle','layer','tissue','fiber','fibers','cell','cells','vessel','vessels','nerve','nerves','gland','organ','system','part','parts','piece','segment','section','division','subdivision','group','pair','set','series','number','amount','level','rate','degree','angle','axis','plane','direction','position','location','site','place','area','extent','limit','boundary','range'):
    if k in WORDS:
        ALL[k] = WORDS[k]
KEY = sorted(ALL.keys(), key=len, reverse=True)

EXTRA2 = {
'tip':'尖', 'chest':'胸部', 'projections':'突起', 'uniting':'联合', 'ligamentum':'韧带',
'enlargement':'增大', 'enlarged':'增大的', 'subscapular':'肩胛下的', 'c-shaped':'C 形',
'index':'示指', 'arcuate':'弓状', 'pectineal':'耻骨梳', 'intertrochanteric':'转子间',
'medial-lateral':'内外侧', 'seventh':'第七', 'smoothly':'平滑地', 'places':'部位',
'temporary':'暂时性', 'subacromial':'肩峰下', 'tmj':'TMJ', 'tibiofemoral':'胫股',
'sliding':'滑动', 'talofibular':'距腓', 'turns':'转向', 'anteromedial':'前内侧',
'eyebrows':'眉', 'project':'突出', 'resembles':'类似', 'blows':'打击', 'basilar':'颅底',
'landmark':'标志', 'accumulation':'积聚', 'alveolar':'牙槽', 'irregularly':'不规则地',
'tears':'撕裂', 'triangular-shaped':'三角形', 'condylar':'髁的', 'anchor':'锚定',
'round':'圆形', 'carrying':'携带', 'gradual':'逐渐', 'tilt':'倾斜', 'bend':'弯曲',
'pedicles':'椎弓根', 'gel-like':'凝胶状', 'turning':'转动', 'promontory':'岬',
'lifting':'提起', 'stretch':'伸展', 'interconnects':'相互连接', 'flavum':'黄',
'enlarges':'增大', 'chiropractors':'整脊师', 'last':'最后', 'floating':'浮动的',
'indirectly':'间接', 'disappear':'消失', 'compared':'比较', 'disappears':'消失',
'appears':'出现', 'gaps':'间隙', 'adapted':'适应', 'shorter':'较短',
'suprascapular':'肩胛上', 'overuse':'过度使用', 'gripping':'握持', 'digits':'指（趾）',
'coxal':'髋', 'posteroinferior':'后下', 'indentation':'凹陷', 'recovery':'恢复',
'fovea':'凹', 'capitis':'头', 'trochanters':'转子', 'incorporated':'纳入',
'palpated':'触及', 'prolonged':'持续', 'cast':'石膏', 'periodontal':'牙周',
'chronic':'慢性', 'arthroplasty':'关节置换', 'stabilize':'稳定', 'selected':'选定的',
'subtalar':'距下', 'adults':'成人', 'adolescence':'青春期', 'centrally':'居中',
'infraorbital':'眶下', 'cheek':'颊', 'singular':'单个', 'pituitary':'垂体',
'vertically':'垂直地', 'terminates':'终止', 'disability':'功能障碍', 'ages':'年龄',
'subsequent':'随后', 'impact':'冲击', 'overlying':'覆盖的', 'defect':'缺损',
'births':'分娩', 'leaving':'留下', 'nasolacrimal':'鼻泪', 'anterior-lateral':'前外侧',
'deeper':'较深', 'pattern':'模式', 'hypoglossal':'舌下', 'larynx':'喉', 'pharynx':'咽',
'tailbone':'尾骨', 'rates':'比率', 'bifid':'分叉', 'thinner':'较薄', 'painful':'疼痛的',
'falling':'跌倒', 'thorax':'胸廓', 'ossified':'骨化的', 'angles':'角', 'extent':'范围',
'rod-like':'杆状', 'premature':'过早', 'deformity':'畸形', 'inverted':'内翻的',
'v-shaped':'V 形', 'oval':'卵圆形', 'elevated':'抬高的', 'girdles':'带',
'freedom':'自由度', 'costoclavicular':'肋锁', 'arms':'上肢', 'coracoclavicular':'喙锁',
'driven':'驱动', 'dislocation':'脱位', 'sports':'运动', 'intertubercular':'结节间',
'bicipital':'二头肌', 'supracondylar':'髁上', 'knob-like':'结节状', 'pointed':'尖的',
'midcarpal':'腕中', 'syndrome':'综合征', 'rest':'休息', 'frequent':'频繁',
'colles':'Colles', 'initial':'初始', 'repaired':'修复', 'fan-like':'扇形',
'obturator':'闭孔', 'narrower':'较窄', 'anthropology':'人类学', 'pathologist':'病理学家',
'anthropologist':'人类学家', 'kneecap':'髌骨', 'gluteal':'臀肌', 'linea':'线',
'aspera':'粗线', 'lifts':'提起', 'soccer':'足球', 'slender':'细长', 'eminence':'隆起',
'bunion':'拇囊炎', 'apical':'顶端', 'ectodermal':'外胚层', 'sixth':'第六',
'paddle':'桨状', 'manubriosternal':'胸柄', 'axes':'轴', 'spreading':'伸展',
'fits':'契合', 'strengthen':'增强', 'crossing':'交叉', 'subcutaneous':'皮下',
'submuscular':'肌下', 'stiffness':'僵硬', 'gout':'痛风', 'convex':'凸的',
'throwing':'投掷', 'alleviate':'缓解', 'circular':'环形', 'supinated':'旋后的',
'coracohumeral':'喙肱', 'humeroulnar':'肱尺', 'femoropatellar':'股髌',
'menisci':'半月板', 'glides':'滑动', 'calcaneofibular':'跟腓', 'sprains':'扭伤',
'objects':'物体', 'rotating':'旋转', 'midpoint':'中点', 'cheekbone':'颧骨',
'occupied':'占据', 'varies':'变化', 'joining':'连接', 'tool':'工具',
'stylomastoid':'茎乳', 'zig-zag':'锯齿状', 'arteries':'动脉', 'entrance':'入口',
'rectangular':'矩形', 'branches':'分支', 'letter':'字母', 'bleeding':'出血',
'elderly':'老年', 'automobile':'汽车', 'brain-case':'脑颅', 'contrecoup':'对冲',
'counterblow':'反冲击', 'accumulates':'积聚', 'quarter':'四分之一', 'defects':'缺损',
'mylohyoid':'下颌舌骨肌', 'apex':'尖', 'dry':'干燥', 'incoming':'传入',
'overlies':'覆盖', 'positioned':'位于', 'posterior-lateral':'后外侧', 'grooves':'沟',
'terminate':'终止', 'pointing':'指向', 'shock':'休克', 'stand':'站立',
'accompanied':'伴随', 'enhance':'增强', 'collapse':'塌陷', 'brace':'支撑',
'bent':'弯曲', 'density':'密度', 'laminae':'板', 'aligned':'排列', 'notches':'切迹',
'overlap':'重叠', 'fibrocartilaginous':'纤维软骨', 'tough':'坚韧', 'circle':'环',
'decreasing':'递减', 'supplied':'供应', 'football':'橄榄球', 'whiplash':'挥鞭伤',
'expands':'扩张', 'elastic':'弹性', 'examination':'检查', 'repeating':'重复',
'somites':'体节', 'localized':'局部', 'disappearance':'消失', 'accompanying':'伴随',
'artificial':'人工', 'exhibit':'呈现', 'considerable':'相当大', 'enabling':'使能够',
'displacement':'移位', 'supraglenoid':'盂上', 'hook-like':'钩状', 'depressions':'凹陷',
'infraspinous':'冈下', 'player':'运动员', 'hook':'钩', 'digit':'指（趾）',
'converge':'汇聚', 'ligamentum flavum':'黄韧带', 'linea aspera':'粗线',
'fovea capitis':'股骨头凹', 'sella turcica':'蝶鞍', 'crista galli':'鸡冠',
'Q-angle':'Q 角', 'q-angle':'Q 角', 'Colles fracture':'Colles 骨折',
'arthroplasty':'关节置换术', 'clubfoot':'马蹄内翻足', 'bursitis':'滑囊炎',
'osteoarthritis':'骨关节炎', 'osteoporosis':'骨质疏松症', 'scoliosis':'脊柱侧凸',
'kyphosis':'脊柱后凸', 'lordosis':'脊柱前凸', 'craniosynostosis':'颅缝早闭',
'cleft lip':'唇裂', 'cleft palate':'腭裂', 'carpal tunnel':'腕管',
'runner':'跑步者', 'runner’s knee':'跑步膝', 'chiropractor':'整脊师',
'forensic':'法医', 'pathology':'病理学', 'anthropology':'人类学',
'weight-bearing':'承重', 'non-weight-bearing':'非承重', 'range of motion':'关节活动度',
}
ALL.update(EXTRA2)
for k, v in EXTRA2.items():
    ALL[k.lower()] = v
KEY = sorted(ALL.keys(), key=len, reverse=True)

# 语境修正（覆盖基础词库中的歧义译法）
ALL['axis'] = '轴'
ALL['axial'] = '中轴'
ALL['中轴的骨骼'] = '中轴骨骼'
ALL['axis'] = '轴'
ALL['axial'] = '中轴'
ALL['中轴的骨骼'] = '中轴骨骼'
ALL['back'] = '背部'
ALL['backward'] = '向后'
ALL['make'] = '形成'
ALL['makes'] = '形成'
ALL['contact'] = '接触'
ALL['which'] = '该'
ALL['that'] = '该'
ALL['in'] = '于'
ALL['to'] = '至'
ALL['give'] = '给予'
ALL['shape'] = '形状'
ALL['on'] = '于'
ALL['at'] = '于'
ALL['to'] = '至'
ALL['with'] = '与'
ALL['into'] = '进入'
ALL['onto'] = '到……上'
ALL['of'] = '的'
ALL['and'] = '与'
ALL['or'] = '或'
KEY = sorted(ALL.keys(), key=len, reverse=True)

ALL['consists of'] = '由组成'
ALL['consist of'] = '由……组成'
ALL['is composed of'] = '由组成'
ALL['are composed of'] = '由组成'
ALL['made up of'] = '由组成'
ALL['between'] = '与'
ALL['in addition to'] = '除'
ALL['attached to'] = '附着于'
ALL['associated with'] = '与……相关'
ALL['in the body'] = '人体内'
ALL['of the body'] = '人体的'
ALL['the human body'] = '人体'
KEY = sorted(ALL.keys(), key=len, reverse=True)

# 精准短语词典（最高优先级：先于逐词翻译）
PHRASE = {
 'the skeletal system':'骨骼系统', 'skeletal system':'骨骼系统',
 'axial skeleton':'中轴骨骼', 'appendicular skeleton':'附肢骨骼',
 'the axial skeleton':'中轴骨骼', 'the axial':'中轴', 'central axis':'中轴', 'vertical axis':'垂直轴', 'the appendicular skeleton':'附肢骨骼',
 'the skull':'颅骨', 'the vertebral column':'脊柱', 'the thoracic cage':'胸廓',
 'the human body':'人体', 'the body':'身体', 'body structures':'身体结构',
 'all of the bones':'所有骨', 'all of the':'所有的', 'the bones':'骨',
 'the brain':'脑', 'the spinal cord':'脊髓', 'the heart':'心脏', 'the lungs':'肺',
 'adult':'成人', 'younger':'较年轻的', 'for adults':'对成人而言',
 'in the adult':'在成人', 'in adults':'在成人', 'in the skull':'在颅骨内',
 'there are':'有', 'a number of':'若干', 'the major function':'主要功能',
 'the lower skeleton':'下半身骨骼', 'the upper skeleton':'上半身骨骼',
 'range of motion':'关节活动度', 'in contrast':'相比之下',
 'as a result':'因此', 'for example':'例如', 'such as':'例如',
 'during childhood':'在童年期', 'in addition to':'除……外',
 'by the end of this section':'学完本节后', 'you will be able to':'你将能够',
 'after studying this chapter':'学完本章后',
 'based on':'根据', 'consists of':'由……组成', 'consist of':'由……组成',
 'is composed of':'由……组成', 'are composed of':'由……组成',
 'made up of':'由……组成', 'divided into':'分为', 'subdivided into':'细分为',
 'is called':'称为', 'are called':'称为', 'known as':'称为', 'referred to as':'称为',
 'located in':'位于', 'located on':'位于', 'located at':'位于', 'located between':'位于……之间',
 'found in':'见于', 'found on':'见于', 'found at':'见于',
 'attaches to':'附着于', 'attached to':'附着于', 'connects to':'连接至',
 'associated with':'与……相关', 'articulates with':'与……构成关节',
 'provide for':'提供', 'provides for':'提供', 'responsible for':'负责',
 'in the body':'在人体内', 'of the body':'人体的', 'parts of the':'……的部分',
 'the following':'以下', 'which of the following':'以下哪项',
 'a joint':'关节', 'joints':'关节', 'the joint':'该关节',
 'the mandible':'下颌骨', 'the maxilla':'上颌骨', 'the palate':'腭',
 'the orbit':'眶', 'the nasal cavity':'鼻腔', 'the vertebral column':'脊柱',
 'brain case':'脑颅', 'facial bones':'面颅骨', 'the facial bones':'面颅骨',
 'the brain case':'脑颅', 'cranial cavity':'颅腔', 'the cranial cavity':'颅腔',
 'of the skull':'颅骨的', 'of the body':'人体的', 'of the hip':'髋的',
 'of the shoulder':'肩的', 'of the knee':'膝的', 'of the elbow':'肘的',
 'of the femur':'股骨的', 'of the tibia':'胫骨的', 'of the humerus':'肱骨的',
 'of the radius':'桡骨的', 'of the ulna':'尺骨的', 'of the scapula':'肩胛骨的',
 'of the clavicle':'锁骨的', 'of the pelvis':'骨盆的', 'of the sacrum':'骶骨的',
 'of the rib':'肋的', 'of the sternum':'胸骨的', 'of the vertebra':'椎骨的',
 'of the foot':'足的', 'of the hand':'手的', 'of the ankle':'踝的',
 'of the wrist':'腕的', 'of the joint':'关节的',
 'the pelvic girdle':'骨盆带', 'the pectoral girdle':'肩带', 'the hip bone':'髋骨',
 'the hip joint':'髋关节', 'the knee joint':'膝关节', 'the shoulder joint':'肩关节',
 'the elbow joint':'肘关节', 'the ankle joint':'踝关节', 'the temporomandibular joint':'颞下颌关节',
 'intervertebral disc':'椎间盘', 'an intervertebral disc':'一个椎间盘',
 'the intervertebral disc':'椎间盘', 'synovial joint':'滑膜关节', 'a synovial joint':'滑膜关节',
 'synovial joints':'滑膜关节', 'fibrous joints':'纤维关节', 'cartilaginous joints':'软骨关节',
 'the synovial membrane':'滑膜', 'synovial fluid':'滑液', 'joint capsule':'关节囊',
 'articular cartilage':'关节软骨', 'the articular cartilage':'关节软骨',
 'ligaments':'韧带', 'tendons':'肌腱', 'cartilage':'软骨', 'bones':'骨',
 'cranial fossae':'颅窝', 'anterior cranial fossa':'颅前窝',
 'middle cranial fossa':'颅中窝', 'posterior cranial fossa':'颅后窝',
 'paranasal sinuses':'鼻旁窦', 'the paranasal sinuses':'鼻旁窦',
 'nasal septum':'鼻中隔', 'nasal conchae':'鼻甲', 'hard palate':'硬腭',
 'soft palate':'软腭', 'the hard palate':'硬腭',
 'true ribs':'真肋', 'false ribs':'假肋', 'floating ribs':'浮肋',
 'the ribs':'肋', 'the sternum':'胸骨', 'the manubrium':'胸骨柄',
 'the xiphoid process':'剑突', 'sternal angle':'胸骨角',
 'atlas':'寰椎', 'axis':'轴', 'dens':'齿突', 'sacrum':'骶骨', 'coccyx':'尾骨',
 'cervical vertebrae':'颈椎', 'thoracic vertebrae':'胸椎', 'lumbar vertebrae':'腰椎',
 'spinous process':'棘突', 'transverse process':'横突', 'vertebral foramen':'椎孔',
 'vertebral arch':'椎弓', 'vertebral body':'椎体', 'pedicle':'椎弓根', 'lamina':'椎板',
 'superior articular process':'上关节突', 'inferior articular process':'下关节突',
 'intervertebral foramina':'椎间孔', 'sacral promontory':'骶岬',
 'clavicle':'锁骨', 'scapula':'肩胛骨', 'humerus':'肱骨', 'radius':'桡骨', 'ulna':'尺骨',
 'carpal bones':'腕骨', 'metacarpal bones':'掌骨', 'phalanges':'指（趾）骨',
 'ilium':'髂骨', 'ischium':'坐骨', 'pubis':'耻骨', 'femur':'股骨',
 'patella':'髌骨', 'tibia':'胫骨', 'fibula':'腓骨', 'tarsal bones':'跗骨',
 'metatarsal bones':'跖骨', 'calcaneus':'跟骨', 'talus':'距骨',
 'the thigh':'大腿', 'the leg':'小腿', 'the forearm':'前臂', 'the arm':'臂',
 'the hand':'手', 'the foot':'足',
 'flexion':'屈', 'extension':'伸', 'rotation':'旋转', 'abduction':'外展',
 'adduction':'内收', 'circumduction':'环转', 'pronation':'旋前', 'supination':'旋后',
 'dorsiflexion':'背屈', 'plantar flexion':'跖屈', 'inversion':'内翻', 'eversion':'外翻',
 'protraction':'前伸', 'retraction':'后缩', 'elevation':'上提', 'depression':'下降',
 'opposition':'对掌', 'reposition':'复位', 'excursion':'侧移',
 'skeletal muscle':'骨骼肌', 'smooth muscle':'平滑肌', 'cardiac muscle':'心肌',
 'muscle tissue':'肌肉组织', 'skeletal muscle tissue':'骨骼肌组织',
 'smooth muscle tissue':'平滑肌组织', 'cardiac muscle tissue':'心肌组织',
 'contractility':'收缩性', 'extensibility':'伸展性', 'elasticity':'弹性',
 'irritability':'兴奋性', 'excitability':'兴奋性',
 'suture':'缝', 'sutures':'缝', 'symphysis':'联合', 'syndesmosis':'韧带联合',
 'synchondrosis':'软骨结合', 'synostosis':'骨性结合', 'gomphosis':'钉合关节',
 'synarthrosis':'不动关节', 'amphiarthrosis':'微动关节', 'diarthrosis':'动关节',
 'ball-and-socket joint':'球窝关节', 'hinge joint':'铰链关节', 'pivot joint':'车轴关节',
 'condyloid joint':'髁状关节', 'saddle joint':'鞍状关节', 'plane joint':'平面关节',
 'uniaxial joint':'单轴关节', 'biaxial joint':'双轴关节', 'multiaxial joint':'多轴关节',
 'the six types':'六种类型', 'six types':'六种类型',
 'the axial and appendicular':'中轴与附肢',
 'in the middle':'在中间', 'on the lateral side':'在外侧', 'on the medial side':'在内侧',
 'on the anterior side':'在前侧', 'on the posterior side':'在后侧',
 'the anterior':'前部', 'the posterior':'后部', 'the superior':'上部', 'the inferior':'下部',
 'the medial':'内侧', 'the lateral':'外侧', 'the proximal':'近侧', 'the distal':'远侧',
 'the base':'底', 'the head':'头', 'the shaft':'体', 'the body':'体',
 'most of the':'大多数', 'some of the':'部分', 'each of the':'各',
 'one of the':'……之一', 'two of the':'其中两', 'part of':'……的一部分',
 'a part of':'……的一部分', 'a type of':'一种', 'a kind of':'一种',
 'consists of two':'由两部分组成', 'composed of':'由……组成',
 'as a result of':'由于', 'because of':'由于', 'due to':'由于',
 'instead of':'而非', 'in addition':'此外', 'in fact':'事实上',
 'with the exception of':'除……外', 'in relation to':'与……相关',
 'the same':'相同', 'the other':'另一', 'other than':'除……外',
 'from the fusion of':'由……融合而成', 'by the fusion of':'通过……融合',
 'endochondral ossification':'软骨内成骨', 'intramembranous ossification':'膜内成骨',
 'apical ectodermal ridge':'顶端外胚层嵴', 'limb bud':'肢芽', 'somites':'体节',
 'sclerotome':'生骨节', 'notochord':'脊索', 'joint interzone':'关节间区',
 'the joint cavity':'关节腔', 'the articular capsule':'关节囊',
 'structural classification':'结构分类', 'functional classification':'功能分类',
 'the structural classification of joints':'关节的结构分类',
 'the functional classification of joints':'关节的功能分类',
 'types of synovial joints':'滑膜关节的类型', 'types of body movements':'人体运动的类型',
 'chief function':'主要功能', 'main function':'主要功能',
 'the majority of':'大多数', 'the number of':'……的数目',
 'a pair of':'一对', 'paired':'成对的', 'unpaired':'不成对的',
 'in number':'在数目上', 'in size':'在大小上', 'in shape':'在形状上',
 'in length':'在长度上', 'in width':'在宽度上', 'in depth':'在深度上',
 'on either side':'在任一侧', 'on both sides':'在两侧',
 'at the level of':'在……水平', 'at the junction of':'在……交界处',
 'at the end of':'在……末端', 'at the base of':'在……底部',
 'the upper limb':'上肢', 'the lower limb':'下肢', 'upper limb':'上肢', 'lower limb':'下肢',
 'the upper and lower limbs':'上下肢', 'the axial and appendicular skeletons':'中轴骨骼与附肢骨骼',
 'the skeleton':'骨骼', 'the adult skeleton':'成年骨骼',
 'the vertebral column and thoracic cage':'脊柱与胸廓',
 'the orbits':'眶', 'the nasal cavity':'鼻腔', 'the oral cavity':'口腔',
 'the cranial fossae':'颅窝', 'the sutures of the skull':'颅缝',
 'the bones of the skull':'颅骨', 'the bones of the brain case':'脑颅骨',
 'the bones of the face':'面颅骨', 'the bones of the upper limb':'上肢骨',
 'the bones of the lower limb':'下肢骨', 'the bones of the foot':'足骨',
 'the bones of the hand':'手骨', 'the bones of the wrist':'腕骨',
 'the bones of the pelvis':'骨盆', 'the bones of the thoracic cage':'胸廓骨',
 'the skull and vertebral column':'颅骨与脊柱',
 'the rib cage':'胸廓', 'the chest':'胸部', 'the back':'背部', 'the neck':'颈部',
 'the head':'头部', 'the face':'面部', 'the eye':'眼', 'the ear':'耳',
 'the nose':'鼻', 'the mouth':'口', 'the jaw':'颌', 'the tongue':'舌',
 'the shoulder':'肩', 'the elbow':'肘', 'the wrist':'腕', 'the hip':'髋',
 'the knee':'膝', 'the ankle':'踝', 'the heel':'足跟',
 'the thumb':'拇指', 'the index finger':'示指', 'the great toe':'拇趾',
 'the groin':'腹股沟', 'the buttocks':'臀部', 'the abdomen':'腹部',
 'the pelvis':'骨盆', 'the chest wall':'胸壁', 'the abdominal wall':'腹壁',
 'the spinal cord':'脊髓', 'the brainstem':'脑干', 'the pituitary gland':'垂体',
 'blood vessels':'血管', 'blood cells':'血细胞', 'red blood cells':'红细胞',
 'white blood cells':'白细胞', 'bone marrow':'骨髓', 'the bone marrow':'骨髓',
 'the periosteum':'骨膜', 'the endosteum':'骨内膜', 'compact bone':'骨密质',
 'spongy bone':'骨松质', 'cancellous bone':'骨松质',
 'for example':'例如', 'for instance':'例如', 'in particular':'尤其',
 'in general':'一般而言', 'in contrast':'相比之下', 'on the other hand':'另一方面',
 'as well as':'以及', 'along with':'连同', 'together with':'与……一起',
 'in order to':'为了', 'so that':'以便', 'such that':'使得',
 'in addition to':'除……外', 'as a result':'因此', 'for this reason':'因此',
 'because':'因为', 'since':'由于', 'although':'尽管', 'however':'然而',
 'when':'当……时', 'where':'在……处', 'while':'而', 'whereas':'而',
 'if':'若', 'thus':'因此', 'therefore':'因此', 'so':'因此',
 'between the ages of':'在……岁之间', 'years of age':'岁',
 'weeks of development':'发育周', 'week of development':'发育周',
 'at birth':'出生时', 'after birth':'出生后', 'before birth':'出生前',
 'in the adult':'在成人', 'in the child':'在儿童', 'in the newborn':'在新生儿',
 'in females':'在女性', 'in males':'在男性', 'in women':'在女性', 'in men':'在男性',
 'the female pelvis':'女性骨盆', 'the male pelvis':'男性骨盆',
 'childbirth':'分娩', 'to bear weight':'承重', 'weight bearing':'承重',
 'range of motion':'关节活动度', 'freedom of movement':'活动自由度',
 'a wide range of':'广泛的', 'a greater range of':'更大的',
 'the amount of':'……的量', 'the shape of':'……的形状', 'the size of':'……的大小',
 'the position of':'……的位置', 'the location of':'……的位置',
 'the structure of':'……的结构', 'the function of':'……的功能',
 'the development of':'……的发育', 'the formation of':'……的形成',
 'the movement of':'……的运动', 'the movements of':'……的运动',
 'the attachment of':'……的附着', 'the surface of':'……的表面',
 'the margin of':'……的边缘', 'the border of':'……的边缘',
 'the end of':'……的末端', 'the base of':'……的底部',
 'the head of':'……的头', 'the shaft of':'……的体',
 'the posterior':'后部', 'the anterior':'前部', 'the superior':'上部', 'the inferior':'下部',
 'is located':'位于', 'are located':'位于', 'is found':'见于', 'are found':'见于',
 'is situated':'位于', 'are situated':'位于', 'is present':'存在', 'are present':'存在',
 'is called':'称为', 'are called':'称为', 'is known as':'称为', 'are known as':'称为',
 'is classified as':'归类为', 'are classified as':'归类为',
 'is divided into':'分为', 'are divided into':'分为',
 'is formed by':'由……形成', 'are formed by':'由……形成',
 'is formed from':'由……形成', 'are formed from':'由……形成',
 'is made of':'由……构成', 'are made of':'由……构成',
 'is composed of':'由……组成', 'are composed of':'由……组成',
 'is surrounded by':'被……围绕', 'is covered by':'被……覆盖',
 'is attached to':'附着于', 'are attached to':'附着于',
 'is connected to':'连接至', 'are connected to':'连接至',
 'is anchored to':'锚定于', 'are anchored to':'锚定于',
 'is supported by':'由……支持', 'is protected by':'受……保护',
 'is related to':'与……相关', 'is associated with':'与……相关',
 'is similar to':'与……相似', 'is different from':'与……不同',
 'is the only':'是唯一的', 'is the largest':'是最大的', 'is the smallest':'是最小的',
 'is the longest':'是最长的', 'is the shortest':'是最短的',
 'is the most':'是最', 'are the most':'是最',
 'allows for':'允许', 'provides for':'为……提供', 'accounts for':'占',
 'consists of':'由……组成', 'consist of':'由……组成',
 'contains':'含有', 'contain':'含有', 'includes':'包括', 'include':'包括',
 'has':'具有', 'have':'具有',
 'forms':'形成', 'form':'形成', 'makes up':'构成', 'make up':'构成',
 'surrounds':'围绕', 'protects':'保护', 'supports':'支持', 'connects':'连接',
 'attaches':'附着', 'articulates with':'与……构成关节', 'unites':'联合',
 'separates':'分隔', 'divides':'分为', 'covers':'覆盖', 'encloses':'包绕',
 'passes through':'穿过', 'runs through':'贯穿', 'extends from':'起自',
 'extends to':'延伸至', 'originates from':'起自', 'arises from':'起自',
 'is a':'是一种', 'are a':'是一类', 'is an':'是一种', 'are an':'是一类',
 'a small':'一个小的', 'a large':'一个大的', 'a long':'一条长的',
 'a short':'一条短的', 'a thin':'一层薄的', 'a thick':'一层厚的',
 'two major':'两个主要', 'two main':'两个主要', 'three main':'三个主要',
 'the two':'这两', 'the three':'这三', 'the four':'这四',
 'each other':'彼此', 'one another':'相互',
 'the same as':'与……相同', 'different from':'与……不同',
 'in front of':'在……前方', 'behind':'在……后方', 'above':'在……上方',
 'below':'在……下方', 'next to':'紧邻', 'close to':'靠近',
 'away from':'远离', 'far from':'远离',
 'as a result of':'由于', 'due to':'由于', 'because of':'由于',
 'regardless of':'不论', 'including':'包括', 'except':'除……外',
 'with respect to':'就……而言', 'with regard to':'关于',
 'in terms of':'按', 'in the form of':'以……形式',
 'the majority':'大多数', 'the rest':'其余', 'the remainder':'其余部分',
 'the following':'以下', 'the above':'上述', 'the below':'以下',
}
PHRASE_KEY = sorted(PHRASE.keys(), key=len, reverse=True)
def phrase_replace(s):
    """最长短语优先替换（仅精确匹配英文连续文本，忽略大小写）。"""
    out, i, n = [], 0, len(s)
    while i < n:
        c = s[i]
        if c.isalnum() or c in "’'-":
            best = None
            for key in PHRASE_KEY:
                L = len(key)
                if L <= n - i and s[i:i+L].lower() == key:
                    if i + L == n or not (s[i+L].isalnum() or s[i+L] in "’'-"):
                        if best is None or L > len(best):
                            best = key
            if best:
                out.append(PHRASE[best])
                i += len(best)
                continue
            j = i + 1
            while j < n and (s[j].isalnum() or s[j] in "’'-"):
                j += 1
            out.append(s[i:j])
            i = j
            continue
        out.append(c)
        i += 1
    return ''.join(out)

# 覆盖 BASIC 中的错误译法
ALL['axis'] = '轴'
ALL['axial'] = '中轴'
ALL['中轴的骨骼'] = '中轴骨骼'
ALL['axis'] = '轴'
ALL['axial'] = '中轴'
ALL['中轴的骨骼'] = '中轴骨骼'
ALL['枢椎'] = '枢椎'
# 直接替换英文轴语境
PHRASE['central axis'] = '中轴'
PHRASE['vertical axis'] = '垂直轴'
PHRASE['axis of the body'] = '身体中轴'
PHRASE_KEY = sorted(PHRASE.keys(), key=len, reverse=True)

# 短语词典增补（解剖学固定搭配）
PHRASE.update({
 'central axis of the body':'身体中轴', 'vertical axis of the body':'身体垂直轴',
 'all of the bones':'所有骨', 'all of the bones, cartilages, and ligaments of the body':'全身所有骨、软骨与韧带',
 'the vertical, central axis of the body':'身体垂直中轴',
 'give shape to':'赋予形态', 'give shape to the body':'赋予身体形态',
 'support and give shape to':'支持并赋予形态',
 'the body and body structures':'身体与身体结构',
 'the body and its structures':'身体及其结构',
 'all bones of the':'所有骨，包括',
 'the bones of the':'……的骨',
 'the bones of':'……的骨',
})
PHRASE_KEY = sorted(PHRASE.keys(), key=len, reverse=True)

# 消除残留占位符
ALL['……的'] = ''
ALL['……之一'] = '之一'
ALL['……的一部分'] = '的一部分'
ALL['……中'] = '中'
ALL['……上'] = '上'
ALL['……下'] = '下'
ALL['……之内'] = '之内'
ALL['……相关'] = '相关'
ALL['……期间'] = '期间'
ALL['……之间'] = '之间'
ALL['……之后'] = '之后'
ALL['……之前'] = '之前'
ALL['……形式'] = '形式'
ALL['……水平'] = '水平'
ALL['……交界处'] = '交界处'
ALL['……末端'] = '末端'
ALL['……底部'] = '底部'
ALL['……前方'] = '前方'
ALL['……后方'] = '后方'
ALL['……上方'] = '上方'
ALL['……下方'] = '下方'
ALL['……大小'] = '大小'
ALL['……形状'] = '形状'
ALL['……位置'] = '位置'
ALL['……结构'] = '结构'
ALL['……功能'] = '功能'
ALL['……发育'] = '发育'
ALL['……形成'] = '形成'
ALL['……的运动'] = '的运动'
ALL['……的数目'] = '的数目'
ALL['包括组成'] = '包括'
ALL['由组成'] = '由'
ALL['asked'] = '询问'
KEY = sorted(ALL.keys(), key=len, reverse=True)

# 补充高频词（二轮）
EXTRA3 = {
 'largely':'主要地', 'tmj':'TMJ', 'ca':'CA', 'immobility':'固定', 'posterolateral':'后外侧',
 'broader':'较宽', 'thicker':'较厚', 'mid-foot':'足中部', 'longest':'最长', 'mid-femur':'股骨中部',
 'patellofemoral':'髌股', 'tracking':'轨迹', 'bear':'承受', 'jumping':'跳跃', 'passed':'经过',
 'ectoderm':'外胚层', 'flattening':'变平', 'twelfth':'第十二', 'turned':'转向', 'child':'儿童',
 'filling':'填充', 'knuckle':'指关节', 'syndesmoses':'韧带联合', 'sternochondral':'胸肋软骨',
 'widest':'最宽', 'autoimmune':'自身免疫', 'posterior-going':'向后延伸', 'shaking':'抖动',
 'x-shape':'X 形', 'hit':'撞击', 'glide':'滑动', 'lock':'锁定', 'deepened':'加深',
 'rolling':'滚动', 'planted':'着地', 'tearing':'撕裂', 'sternocostal':'胸肋',
 'eyeballs':'眼球', 'exploded':'爆裂', 'color-coded':'彩色标记', 'dominated':'主导',
 'bridge':'桥', 'biting':'咬合', 'skullcap':'颅盖', 'earlobe':'耳垂',
 'resemblance':'相似', 'anteromedially':'前内侧', 'protrusion':'突起', 'nape':'项部',
 'resemble':'类似', 'marksboundary':'标志边界', 'complications':'并发症',
 'adolescents':'青少年', 'pushed':'推动', 'hematoma':'血肿', 'threatening':'危及',
 'error':'错误', 'communication':'交通', 'drains':'引流', 'drain':'引流', 'flap':'瓣',
 'contributions':'贡献', 'hidden':'隐藏', 'shallowest':'最浅', 'lobes':'叶', 'ledge':'嵴',
 'follows':'沿', 'opens':'开口', 'torn':'撕裂', 'deepest':'最深', 'venous':'静脉',
 'hollow':'中空', 'mucosa':'黏膜', 'voice':'声音', 'lighten':'减轻', 'obvious':'明显',
 'distinguishing':'区分', 'originally':'最初', 'fusions':'融合', 'ranging':'范围',
 'spring':'弹簧', 'walk':'行走', 'obesity':'肥胖', 'humpback':'驼背', 'hunchback':'驼背',
 'weakening':'减弱', 'erosion':'侵蚀', 'swayback':'鞍背', 'worse':'加重',
 'difficulty':'困难', 'going':'进行', 'intact':'完整', 'align':'对齐', 'bumps':'隆起',
 'determining':'确定', 'arising':'起自', 'reflecting':'反映', 'y-shaped':'Y 形',
 'shoulders':'肩', 'odontoid':'齿状', 'blunt':'钝', 'older':'年长', 'bumpy':'凹凸不平',
 'softer':'较软', 'protrude':'突出', 'herniation':'突出', 'forcible':'强力',
 'professionals':'专业人员', 'nonsurgical':'非手术', 'diagnosis':'诊断', 'assess':'评估',
 'program':'方案', 'practice':'操作', 'superior-lateral':'上外侧', 'identification':'识别',
 'vertebrosternal':'椎胸骨', 'vertebrochondral':'椎软骨', 'thickens':'增厚', 'infant':'婴儿',
 'underdeveloped':'发育不全', 'ossifies':'骨化', 'closure':'闭合', 'wedge-shaped':'楔形',
 'ring-likec':'环状', 'anterior-medial':'前内侧', 'remnants':'残余', 'stance':'站姿',
 'collarbone':'锁骨', 'palpate':'触诊', 'blade':'肩胛骨', 'fragment':'碎片',
 'anchoring':'锚定', 'corners':'角', 'hockey':'冰球', 'ruptures':'破裂', 'robust':'粗壮',
 'pulley-shaped':'滑轮状', 'hitting':'击打', 'disc-shaped':'盘状', 'pinky':'小指',
 'finishes':'终止', 'skating':'滑冰', 'rests':'位于', 'v-shape':'V 形', 'cup-shaped':'杯状',
 'angled':'成角', 'relate':'相关', 'deceased':'遗体', 'history':'病史', 'leverage':'杠杆',
 'expansions':'扩张', 'surgically':'手术', 'stabilized':'稳定', 'virtual':'虚拟',
 'prosthetic':'假体', 'ensured':'确保', 'downhill':'下坡', 'athletes':'运动员',
 'hips':'髋', 'measure':'测量', 'vulnerable':'易损', 'stopping':'停止', 'shin':'胫',
 'square-shaped':'方形', 'shoe':'鞋', 'flatten':'变平', 'disruption':'破坏',
 'absorption':'吸收', 'recoil':'回弹', 'overweight':'超重', 'appearing':'出现',
 'outgrowth':'赘生', 'constriction':'缩窄', 'shortly':'不久', 'handplate':'手板',
 'footplate':'足板', 'bone-producing':'成骨', 'despite':'尽管', 'newborns':'新生儿',
 'families':'家族', 'today':'如今', 'successful':'成功', 'comedian':'喜剧演员',
 'actor':'演员', 'maximally':'最大程度', 'mid-shaft':'骨干中部', 'metacarpals':'掌骨',
 'shafts':'骨干', 'convergence':'汇聚', 'one-half':'一半', 'pick':'挑出',
 'diarthrodial':'动关节', 'union':'联合', 'diarthrotic':'动关节', 'diarthroses':'动关节',
 'roots':'根', 'fastened':'固定', 'syndesmotic':'韧带联合', 'bands':'带',
 'synostoses':'骨性结合', 'cushioning':'缓冲', 'prevented':'防止', 'damaging':'损伤',
 'prepatellar':'髌前', 'trochanteric':'转子', 'acute':'急性', 'trauma':'创伤',
 'partially':'部分', 'rider':'骑行者', 'slide':'滑动', 'intercarpal':'腕骨间',
 'thickening':'增厚', 'cure':'治愈', 'prosthesis':'假体', 'uric':'尿酸',
 'mortality':'死亡率', 'arrives':'到达', 'hospital':'医院', 'legs':'腿',
 'malfunctions':'功能障碍', 'tremendous':'巨大', 'sole':'唯一', 'straightens':'伸直',
 'ball-and-sockets':'球窝', 'summation':'总和', 'quick':'快速', 'bite':'咬',
 'bag':'囊', 'returning':'返回', 'hinges':'铰链', 'hinging':'铰链运动',
 'loose':'松弛', 'supraspinatus':'冈上肌', 'teres':'圆肌', 'subscapularis':'肩胛下肌',
 'landing':'落地', 'cross-section':'横断面', 'reasons':'原因', 'clot':'血凝块',
 'consequence':'后果', 'unlocks':'解锁', 'roll':'滚动', 'rolls':'滚动',
 'forceful':'用力', 'holes':'孔', 'testing':'检测', 'woodworking':'木工',
 'flex':'屈', 'invertebral':'椎间', 'relax':'放松', 'concerned':'关注',
 'contractibility':'收缩性', 'stimuli':'刺激', 'contracting':'收缩',
 'actin-binding':'肌动蛋白结合', 'striations':'横纹', 'blood-cell':'血细胞',
 'vault':'穹窿', 'underlie':'位于……下方', 'nd':'', 'respective':'各自的',
 'emergence':'出现', 'sockets':'窝', 'narrows':'变窄', 'sight':'视力',
 'drawbridge':'吊桥', 'jointly':'共同', 'trench':'沟', 'ditch':'沟',
 'wisdom':'智', 'temple':'颞', 'gray':'灰', 'ears':'耳', 'stylus':'茎突',
 'pen':'笔', 'writing':'书写', 'brow':'眉', 'represent':'代表', 'scalp':'头皮',
 'keystone':'拱心石', 'flyingbird':'飞鸟', 'turkish':'土耳其', 'horsesaddles':'马鞍',
 'ottomanturks':'奥斯曼土耳其人', 'tall':'高', 'pea-sized':'豌豆大小',
 'wing-shaped':'翼形', 'isolation':'分离', 'rooster':'公鸡', 'scomb':'筛',
 'cribrum':'筛', 'termedolfactory':'称为嗅', 'olfactory':'嗅',
 'sagittallysectioned':'矢状切开', 'paths':'路径', 'interlock':'连锁',
 'upside-down':'倒置', 'capital':'大写', 'lambda':'λ', 'intersection':'交叉',
 'capital-h-shaped':'大写 H 形', 'weakest':'最弱', 'widths':'宽度',
 'traumatic':'创伤性', 'prevention':'预防', 'injury-relateddeaths':'损伤相关死亡',
 'motorcycleaccidents':'摩托车事故', 'radiate':'放射', 'comminuted':'粉碎性',
 'pieces':'碎片', 'depressed':'凹陷', 'apparent':'明显', 'untreated':'未治疗',
 'exert':'施加', 'maxillae':'上颌骨', 'alveolus':'牙槽', 'three-quarters':'四分之三',
 'suckling':'哺乳', 'nursing':'哺乳', 'malnutrition':'营养不良',
 'lateral-inferior':'下外侧', 'duct':'管', 'crying':'哭', 'irritation':'刺激',
 'runny':'流涕', 'posterior-inferior':'后下', 'upward-going':'向上延伸',
 'topped':'顶端', 'numb':'麻木', 'dental':'牙科', 'dentist':'牙医',
 'injectanesthesia':'注射麻醉', 'cone-shaped':'锥形', 'widens':'变宽',
 'diverges':'分叉', 'divergence':'分叉', 'constricted':'狭窄',
 'retina':'视网膜', 'nostrils':'鼻孔', 'swirl':'旋涡', 'moisturize':'湿润',
 'pollen':'花粉', 'viruses':'病毒', 'conforms':'贴合', 'situated':'位于',
 'butterfly':'蝶形', 'entry':'入口', 'branching':'分支', 'traced':'追溯',
 'artifact':'人工产物', 'ragged':'不规则', 'tellsus':'表明', 'raggededges':'不规则边缘',
 'nothing':'无', 'cerebellum':'小脑', 'aperture':'孔', 'hearing':'听觉',
 'equilibrium':'平衡', 'emerge':'出现', 'obstruct':'阻塞', 'yourself':'自身',
 'blockage':'阻塞', 'discomfort':'不适', 'lined':'内衬', 'congestion':'充血',
 'bilateral':'双侧', 'tips':'尖', 'coordinated':'协调', 'swallowing':'吞咽',
 'descending':'下行', 'interesting':'有趣', 'mammals':'哺乳动物',
 'regardless':'不论', 'shrew':'鼩鼱', 'giraffe':'长颈鹿', 'full-growngiraffe':'成年长颈鹿',
 'inchestall':'英寸高', 'backpack':'背包', 'learns':'学习', 'sit':'坐',
 'anomalies':'异常', 'pathological':'病理', 'shift':'移位', 'enhancement':'增强',
 'compensatory':'代偿性', 'abnormality':'异常', 'girls':'女孩',
 'differential':'鉴别', 'adolescent':'青少年', 'spurts':'突增',
 'recommended':'推荐', 'stands':'站立', 'profile':'侧面观',
 'progressively':'逐渐',
}
ALL.update({k.lower(): v for k, v in EXTRA3.items()})
ALL.update(EXTRA3)
KEY = sorted(ALL.keys(), key=len, reverse=True)

# 三轮：清零剩余英文词
EXTRA4 = {
 'tmj':'TMJ', 'flickr':'Flickr', 'colles':'Colles', 'ca':'CA', 'child':'儿童',
 'marksboundary':'标志边界', 'inches':'英寸', 'infant':'婴儿', 'ring-likec':'环状 C 形',
 'extensions':'延伸', 'evidence':'证据', 'repeated':'反复', 'nd':'', 'flyingbird':'飞鸟',
 'horsesaddles':'马鞍', 'ottomanturks':'奥斯曼土耳其人', 'rooster':'公鸡',
 'scomb':'筛', 'sieve':'筛', 'termed':'称为', 'sagittallysectioned':'矢状切开',
 'version':'版本', 'thumb':'拇指', 'injury-relateddeaths':'损伤相关死亡',
 'motorcycleaccidents':'摩托车事故', 'injectanesthesia':'注射麻醉',
 'tellsus':'表明', 'edges':'边缘', 'full-grown':'成年', 'column':'柱',
 'junctions':'连接处', 'display':'显示', 'proportion':'比例', 'sharply':'急剧',
 'ascends':'上升', 'mythology':'神话', 'god':'神', 'heavens':'天空',
 'ring-shaped':'环状', 'deeply':'深', 'respects':'方面', 'orientations':'方位',
 'midthoracic':'胸中部', 'determinants':'决定因素', 'tapers':'逐渐变细',
 'non-weight':'非承重', 'remnant':'残余', 'necessarily':'必然',
 'hipbone':'髋骨', 'summed':'总计', 'declines':'下降', 'rocks':'摇动',
 'neighbors':'邻近', 'ruptured':'破裂', 'slipped':'滑脱', 'bulging':'膨出',
 'sciatica':'坐骨神经痛', 'widespread':'广泛', 'radiates':'放射',
 'collisionaccident':'碰撞事故', 'mandatoryinstallation':'强制安装',
 'seatheadrests':'座椅头枕', 'passengers':'乘客', 'rear-end':'追尾',
 'collision':'碰撞', 'nuchae':'项', 'four-legged':'四足', 'cows':'牛',
 'hangs':'悬垂', 'popping':'弹响', 'tightens':'绷紧', 'yellowishcolor':'淡黄色',
 'musculoskeletal':'肌肉骨骼', 'headaches':'头痛', 'counseling':'咨询',
 'lifestyleissues':'生活方式问题', 'sleep':'睡眠', 'refer':'转诊',
 'specialists':'专科医师', 'drug-free':'非药物', 'hands-on':'手法',
 'exam':'检查', 'posture':'姿势', 'tests':'检查', 'manual':'手法',
 'manipulation':'整复', 'recommendtherapeutic':'推荐治疗',
 'rehabilitativeexercises':'康复锻炼', 'acupuncture':'针灸', 'massage':'按摩',
 'sport':'运动', 'neurology':'神经科', 'orthopaedics':'骨科',
 'pediatrics':'儿科', 'undergraduate':'本科', 'attendaccredited':'就读经认证',
 'chiropractic':'整脊', 'four-yeardoctor':'四年制博士', 'licensure':'执业许可',
 'baby-boomgeneration':'婴儿潮一代', 'employment':'就业', 'expected':'预计',
 'clavicles':'锁骨', 'palpation':'触诊', 'counting':'计数',
 'accordance':'依照', 'remainder':'其余', 'musculature':'肌群',
 'remodeling':'重塑', 'decades':'数十年', 'dorsally':'向背侧',
 'neural':'神经', 'mesoderm':'中胚层', 'block-like':'块状',
 'sclerotomes':'生骨节', 'spots':'点', 'squeezes':'挤压',
 'remained':'保持', 'achieves':'实现', 'disproportionally':'不成比例地',
 'underdevelopment':'发育不全', 'sizes':'大小', 'persist':'持续',
 'eighth':'第八', 'diverted':'转向', 'compensated':'代偿',
 'scaphocephaly':'舟状头畸形', 'misshapen':'畸形', 'prematurely':'过早',
 'constraints':'限制', 'alter':'改变', 'impede':'阻碍', 'team':'团队',
 'resume':'恢复', 'outcome':'结局', 'vibrations':'振动', 'fourteen':'十四',
 'emerges':'出现', 'drainage':'引流', 'medial-anterior':'前内侧',
 'terminating':'终止', 'knobs':'结节', 'quarters':'四分之一',
 'humidify':'湿润', 'sphenoidal':'蝶骨', 'ethmoidal':'筛骨',
 'h-shaped':'H 形', 'free-standing':'独立', 'canals':'管',
 'differs':'不同', 'hipbones':'髋骨', 'melissadooley':'Melissa Dooley',
 'constitute':'构成', 'demands':'要求', 'locomotion':'运动',
 'utilized':'利用', 'coupled':'耦合', 'manipulate':'操作',
 'opposablethumbs':'可对掌拇指', 'construct':'构建', 's-shaped':'S 形',
 'operate':'运作', 'enhances':'增强', 'strut':'支撑', 'maximal':'最大',
 'costo-':'肋', 'rougher':'较粗糙', 'manualworkers':'体力劳动者',
 'dislocated':'脱位', 'sagging':'下垂', 'fragments':'碎片',
 'override':'重叠', 'crow':'乌鸦', 'sbeak':'S 形喙', 'boards':'板',
 'thrust':'推', 'martialarts':'武术', 'bicepsbrachii':'肱二头肌',
 'weaker':'较弱', 'grasping':'抓握', 'spindle-':'纺锤', 'pulley':'滑轮',
 'crescentwrench':'月牙扳手', 'deviates':'偏离', 'swing':'摆动',
 'limiting':'限制', 'boat-shaped':'船形', 'moon-shaped':'月形',
 'three-cornered':'三角形', 'pea-shaped':'豌豆形', 'head-shaped':'头形',
 'hooked':'钩状', 'mnemonic':'助记', 'remembering':'记忆',
 'mnemonicstarts':'助记词开头', 'u-turn':'U 形转弯', 'starts':'起始',
 'creases':'皱褶', 'tracemeek':'Trace Meek', 'articulated':'关节连接的',
 'numbness':'麻木', 'knuckles':'指关节', 'grip':'握力',
 'improvingfirmness':'增强稳固性', 'soldiers':'士兵', 'transmission':'传导',
 'impacted':'嵌入', 'concern':'关注', 'irreparable':'不可修复',
 'ischemia':'缺血', 'col-lees':'Colles', 'drives':'驱动',
 'dinnerfork':'餐叉', 'high-speed':'高速', 'snowboarding':'单板滑雪',
 'persons':'人', 'yield':'产生', 'subsided':'消退', 'poor':'差',
 'danger':'危险', 'degenerative':'退行性', 'teenage':'青少年',
 'fan-shaped':'扇形', 'waist':'腰', 'arching':'弓形', 'waistline':'腰线',
 'anterolateral':'前外侧', 'dimple':'凹窝', 'wiggle':'摆动',
 'seat':'座椅', 'chair':'椅子', 'tilted':'倾斜', 'lie':'位于',
 'anteroinferior':'前下', 'immobilize':'固定', 'bladder':'膀胱',
 'anterosuperior':'前上', 'rounder':'较圆', 'male':'男性',
 'evidenced':'表现为', 'tuberosities':'粗隆', 'tapering':'渐细',
 'determination':'判定', 'lighter':'较轻', 'heart-shaped':'心形',
 'examiner':'检查者', 'medicallytrained':'受过医学训练',
 'specificallytrained':'专门训练', 'applies':'应用', 'dnaanalysis':'DNA 分析',
}
ALL.update({k.lower(): v for k, v in EXTRA4.items()})
ALL.update(EXTRA4)
# 防止英文缩写/专名被误译
ALL['tmj'] = 'TMJ'; ALL['flickr'] = 'Flickr'; ALL['colles'] = 'Colles'; ALL['ca'] = 'CA'
KEY = sorted(ALL.keys(), key=len, reverse=True)
