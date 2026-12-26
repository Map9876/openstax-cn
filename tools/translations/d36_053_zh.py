# -*- coding: utf-8 -*-
"""D36-053 词组与语序汉化引擎（短语优先 + 句式模板）"""
import re, html as htmllib
from d36_053_terms import TERM_ZH, LINK_ZH
from d36_053_gloss import BASIC
from d36_053_extra import EXTRA
from d36_053_add import ADD

ALL = dict(BASIC)
ALL.update(EXTRA)
ALL.update(TERM_ZH)
ALL.update({k.lower(): v for k, v in ADD.items()})
ALL.update(ADD)

# 歧义修正（高频词优先级）
FIX = {
 'be':'是', 'being':'是', 'been':'是', 'basic':'基本的', 'basically':'基本上',
 'base':'碱', 'bases':'碱', 'with':'与', 'into':'进入', 'onto':'到……上',
 'function':'功能', 'functions':'功能', 'plasma':'血浆', 'architecture':'构造',
 'observed':'观察到', 'analyzed':'分析', 'the':'', 'a':'', 'an':'',
 'of':'的', 'and':'与', 'or':'或', 'to':'至', 'in':'于', 'on':'于', 'at':'于',
 'for':'为', 'by':'由', 'from':'自', 'as':'作为', 'is':'是', 'are':'是',
 'was':'是', 'were':'是', 'that':'该', 'which':'其', 'this':'此',
 'these':'这些', 'those':'那些', 'it':'其', 'its':'其', 'their':'其',
 'his':'其', 'her':'其', 'our':'我们的', 'your':'你的', 'you':'你',
 'we':'我们', 'they':'它们', 'one':'一', 'two':'两', 'three':'三',
 'four':'四', 'five':'五', 'six':'六', 'seven':'七', 'eight':'八',
 'nine':'九', 'ten':'十', 'eleven':'十一', 'twelve':'十二',
 'first':'第一', 'second':'第二', 'third':'第三', 'single':'单一',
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
 'near':'靠近', 'toward':'朝向', 'towards':'朝向', 'along':'沿', 'back':'返回',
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
 'body’s':'身体的', 'cell’s':'细胞的', 'atom’s':'原子的', 'element’s':'元素的',
 'carbon’s':'碳的', 'object’s':'物体的', 'patient’s':'患者的',
 'person’s':'人的', 'protein’s':'蛋白质的', 'one’s':'某人的', 'earth’s':'地球的',
 'body\'s':'身体的', 'cell\'s':'细胞的',
 'levels of organization':'结构层次', 'six levels of organization':'六个结构层次',
 'organ systems':'器官系统', 'organ system':'器官系统',
 'anatomy and physiology':'解剖学与生理学', 'scientific study':'科学研究',
 'study of':'……的研究', 'structure and function':'结构与功能',
 'structures and functions':'结构与功能', 'basic architecture':'基本构造',
 'methods of study':'研究方法', 'fundamental relationship':'基本关系',
 'homeostatic imbalance':'稳态失衡', 'homeostatic imbalances':'稳态失衡',
 'blood pressure':'血压', 'heart rate':'心率', 'breathing':'呼吸', 'breathe':'呼吸',
 'oxygen':'氧气', 'nutrients':'营养素', 'nutrient':'营养素',
 'carbon':'碳', 'hydrogen':'氢', 'nitrogen':'氮', 'sodium':'钠',
 'potassium':'钾', 'chlorine':'氯', 'calcium':'钙',
 'proton':'质子', 'neutron':'中子', 'electron':'电子',
 'atomic number':'原子序数', 'mass number':'质量数',
 'valence shell':'价电子层', 'electron shell':'电子层',
 'ionic bond':'离子键', 'covalent bond':'共价键', 'hydrogen bond':'氢键',
 'anion':'阴离子', 'cation':'阳离子', 'ion':'离子',
 'polar molecule':'极性分子', 'reactant':'反应物', 'product':'产物',
 'activation energy':'活化能', 'catalyst':'催化剂', 'enzyme':'酶',
 'solution':'溶液', 'solute':'溶质', 'solvent':'溶剂',
 'acid':'酸', 'base':'碱', 'buffer':'缓冲液', 'pH':'pH',
 'organic compound':'有机化合物', 'inorganic compound':'无机化合物',
 'functional group':'官能团', 'macromolecule':'大分子',
 'carbohydrate':'碳水化合物', 'lipid':'脂质', 'protein':'蛋白质',
 'amino acid':'氨基酸', 'nucleotide':'核苷酸',
 'cell membrane':'细胞膜', 'plasma membrane':'质膜',
 'organelle':'细胞器', 'cytoplasm':'细胞质', 'cytosol':'胞质溶胶',
 'nucleus':'细胞核', 'ribosome':'核糖体', 'lysosome':'溶酶体',
 'mitochondrion':'线粒体', 'mitochondria':'线粒体', 'peroxisome':'过氧化物酶体',
 'Golgi apparatus':'高尔基体', 'endoplasmic reticulum':'内质网',
 'cytoskeleton':'细胞骨架', 'microtubule':'微管', 'microfilament':'微丝',
 'intermediate filament':'中间丝', 'centriole':'中心粒', 'flagellum':'鞭毛',
 'nuclear envelope':'核膜', 'nuclear pore':'核孔', 'nucleolus':'核仁',
 'chromatin':'染色质', 'histone':'组蛋白', 'nucleosome':'核小体',
 'chromosome':'染色体', 'DNA replication':'DNA 复制', 'gene':'基因',
 'transcription':'转录', 'translation':'翻译', 'codon':'密码子',
 'anticodon':'反密码子', 'polypeptide':'多肽', 'splicing':'剪接',
 'spliceosome':'剪接体', 'intron':'内含子', 'exon':'外显子',
 'cell cycle':'细胞周期', 'interphase':'间期', 'mitosis':'有丝分裂',
 'cytokinesis':'胞质分裂', 'prophase':'前期', 'metaphase':'中期',
 'anaphase':'后期', 'telophase':'末期', 'centromere':'着丝粒',
 'kinetochore':'动粒', 'checkpoint':'检查点', 'cyclin':'细胞周期蛋白',
 'stem cell':'干细胞', 'differentiation':'分化',
 'passive transport':'被动运输', 'active transport':'主动运输',
 'diffusion':'扩散', 'osmosis':'渗透', 'endocytosis':'胞吞',
 'exocytosis':'胞吐', 'pinocytosis':'胞饮', 'phagocytosis':'吞噬',
 'concentration gradient':'浓度梯度', 'selective permeability':'选择透过性',
 'isotonic':'等渗的', 'hypertonic':'高渗的', 'hypotonic':'低渗的',
 'sodium-potassium pump':'钠钾泵', 'vesicle':'囊泡',
 'hydrophilic':'亲水的', 'hydrophobic':'疏水的', 'amphipathic':'两亲性的',
 'integral protein':'整合蛋白', 'peripheral protein':'外周蛋白',
 'channel protein':'通道蛋白', 'receptor':'受体', 'ligand':'配体',
 'glycoprotein':'糖蛋白', 'glycocalyx':'糖萼',
 'inorganic':'无机的', 'organic':'有机的',
 'synthesis':'合成', 'decomposition':'分解', 'exchange':'交换',
 'synthesis reaction':'合成反应', 'decomposition reaction':'分解反应',
 'exchange reaction':'交换反应', 'kinetic energy':'动能',
 'potential energy':'势能', 'chemical energy':'化学能',
 'periodic table of the elements':'元素周期表',
 'computed tomography':'计算机断层扫描', 'magnetic resonance imaging':'磁共振成像',
 'positron emission tomography':'正电子发射断层扫描', 'ultrasonography':'超声检查',
 'X-ray':'X 射线', 'anatomical position':'解剖学姿势',
 'sagittal plane':'矢状面', 'frontal plane':'额状面', 'transverse plane':'横切面',
 'oblique plane':'斜切面', 'cranial cavity':'颅腔', 'spinal cavity':'椎管',
 'thoracic cavity':'胸腔', 'abdominopelvic cavity':'腹盆腔',
 'serous membrane':'浆膜', 'pleura':'胸膜', 'pericardium':'心包', 'peritoneum':'腹膜',
 'gross anatomy':'大体解剖学', 'microscopic anatomy':'显微解剖学',
 'regional anatomy':'局部解剖学', 'systemic anatomy':'系统解剖学',
 'set point':'调定点', 'normal range':'正常范围', 'sensor':'感受器',
 'control center':'控制中心', 'effector':'效应器', 'stimulus':'刺激',
 'response':'反应', 'homeostasis':'稳态', 'metabolism':'新陈代谢',
 'anabolism':'合成代谢', 'catabolism':'分解代谢', 'anatomy':'解剖学',
 'physiology':'生理学', 'negative feedback':'负反馈', 'positive feedback':'正反馈',
 'is':'是', 'are':'是', 'have':'具有', 'has':'具有', 'had':'具有',
 'do':'做', 'does':'做', 'make':'制造', 'makes':'产生', 'made':'制成',
 'form':'形成', 'forms':'形成', 'formed':'形成', 'forming':'形成',
 'take':'采取', 'takes':'需要', 'give':'给予', 'gives':'产生', 'given':'给定',
 'get':'获得', 'keep':'保持', 'keeps':'保持', 'hold':'容纳', 'holds':'保持',
 'contain':'含有', 'contains':'含有', 'containing':'含有',
 'create':'产生', 'creates':'产生', 'created':'产生', 'produce':'产生',
 'produces':'产生', 'produced':'产生', 'producing':'产生',
 'release':'释放', 'releases':'释放', 'released':'释放', 'releasing':'释放',
 'absorb':'吸收', 'absorbs':'吸收', 'absorbed':'吸收', 'bind':'结合',
 'binds':'结合', 'bound':'结合的', 'binding':'结合', 'attach':'附着',
 'attaches':'附着', 'attached':'附着的', 'connect':'连接', 'connects':'连接',
 'combine':'结合', 'combines':'结合', 'combined':'结合的',
 'separate':'分离', 'separates':'分离', 'separated':'分离的',
 'divide':'分裂', 'divides':'分裂', 'divided':'分裂',
 'break':'分解', 'breaks':'分解', 'broken':'分解的', 'breaking':'分解',
 'split':'分裂', 'dissolve':'溶解', 'dissolves':'溶解',
 'dissociate':'解离', 'dissociates':'解离', 'dissociated':'解离的',
 'change':'改变', 'changes':'改变', 'convert':'转化', 'converts':'转化',
 'converted':'转化', 'move':'移动', 'moves':'移动', 'moving':'移动',
 'pass':'通过', 'passes':'通过', 'enter':'进入', 'enters':'进入',
 'remain':'保持', 'remains':'保持', 'stay':'保持',
 'become':'成为', 'becomes':'成为', 'becoming':'成为',
 'act':'作用', 'acts':'作用', 'work':'工作', 'works':'起作用',
 'serve':'充当', 'serves':'充当', 'help':'帮助', 'helps':'有助于',
 'allow':'使', 'allows':'使', 'enable':'使能够', 'enables':'使能够',
 'require':'需要', 'requires':'需要', 'need':'需要', 'needs':'需要',
 'use':'使用', 'uses':'使用', 'used':'使用', 'using':'使用',
 'carry':'携带', 'carries':'携带', 'transport':'运输', 'transports':'运输',
 'transfer':'转移', 'transfers':'转移', 'transferred':'转移',
 'send':'发送', 'sends':'发送', 'sent':'发送', 'receive':'接收',
 'receives':'接收', 'accept':'接受', 'accepts':'接受', 'donate':'提供',
 'donates':'提供', 'share':'共享', 'shares':'共享', 'shared':'共享的',
 'store':'储存', 'stores':'储存', 'stored':'储存的',
 'control':'控制', 'controls':'控制', 'controlled':'受控的',
 'regulate':'调节', 'regulates':'调节', 'regulated':'受调节的',
 'maintain':'维持', 'maintains':'维持', 'maintaining':'维持',
 'monitor':'监测', 'monitors':'监测', 'detect':'检测',
 'respond':'反应', 'responds':'反应', 'react':'反应', 'reacts':'反应',
 'increase':'增加', 'increases':'增加', 'increased':'增加的',
 'decrease':'减少', 'decreases':'减少', 'reduce':'减少', 'reduces':'减少',
 'reduced':'减少的', 'lower':'降低', 'raise':'升高', 'rise':'升高',
 'rises':'升高', 'drop':'下降', 'grow':'生长', 'grows':'生长',
 'develop':'发育', 'develops':'发育', 'differentiate':'分化',
 'differentiates':'分化', 'specialize':'特化', 'specialized':'特化的',
 'protect':'保护', 'protects':'保护', 'prevent':'防止', 'prevents':'防止',
 'defend':'防御', 'repair':'修复', 'replace':'替代', 'replaces':'替代',
 'replaced':'替代的', 'remove':'移除', 'removes':'移除', 'removed':'移除的',
 'destroy':'破坏', 'destroyed':'破坏的', 'synthesize':'合成',
 'synthesized':'合成的', 'secrete':'分泌', 'secreted':'分泌的',
 'secretes':'分泌', 'export':'输出', 'exported':'输出', 'fuse':'融合',
 'fuses':'融合', 'fusing':'融合', 'pump':'泵送', 'pumps':'泵送',
 'push':'推动', 'pull':'拉动', 'attract':'吸引', 'attracts':'吸引',
 'repel':'排斥', 'repelled':'排斥的', 'occupy':'占据', 'fill':'填充',
 'fills':'填充', 'cover':'覆盖', 'covers':'覆盖', 'surround':'围绕',
 'surrounds':'围绕', 'enclose':'包绕', 'encloses':'包绕', 'wrap':'包裹',
 'extend':'延伸', 'extends':'延伸', 'fold':'折叠', 'folds':'折叠',
 'folded':'折叠的', 'unwind':'解旋', 'unwinds':'解旋', 'expose':'暴露',
 'exposed':'暴露的', 'affect':'影响', 'affects':'影响', 'determine':'决定',
 'determines':'决定', 'influence':'影响', 'depend':'取决于',
 'depends':'取决于', 'describe':'描述', 'describes':'描述',
 'explain':'解释', 'explains':'解释', 'define':'定义', 'defines':'定义',
 'identify':'识别', 'compare':'比较', 'contrast':'对比', 'discuss':'讨论',
 'list':'列出', 'outline':'概述', 'summarize':'总结', 'distinguish':'区分',
 'observe':'观察', 'examine':'检查', 'study':'研究', 'studies':'研究',
 'learn':'学习', 'understand':'理解', 'remember':'记住', 'recall':'回忆',
 'think':'思考', 'consider':'考虑', 'explore':'探索', 'visit':'访问',
 'read':'阅读', 'watch':'观看', 'view':'查看', 'show':'显示', 'shows':'显示',
 'shown':'所示的', 'illustrate':'说明', 'indicate':'表明', 'indicates':'表明',
 'suggest':'提示', 'suggests':'提示', 'reveal':'揭示', 'reveals':'揭示',
 'demonstrate':'证明', 'provide':'提供', 'provides':'提供', 'offer':'提供',
 'supply':'供给', 'deliver':'递送', 'bring':'带来', 'put':'放置',
 'place':'放置', 'placed':'放置的', 'set':'设定', 'follow':'跟随',
 'followed':'随后', 'begin':'开始', 'begins':'开始', 'start':'开始',
 'stop':'停止', 'stops':'停止', 'complete':'完成', 'completed':'完成的',
 'continue':'继续', 'occur':'发生', 'occurs':'发生', 'happen':'发生',
 'happens':'发生', 'proceed':'进行', 'exclude':'排除',
 'contribute':'促成', 'contributes':'促成', 'participate':'参与',
 'engage':'参与', 'involve':'涉及', 'involves':'涉及', 'involved':'涉及的',
 'lack':'缺乏', 'lacks':'缺乏', 'sustain':'维持', 'survive':'存活',
 'contraction':'收缩', 'contractions':'收缩', 'digest':'消化',
 'replicate':'复制', 'transcribe':'转录', 'translate':'翻译',
 'code':'编码', 'coded':'编码的', 'mark':'标记', 'check':'检查',
 'limit':'限制', 'resist':'抵抗', 'cause':'引起', 'causes':'引起',
 'trigger':'触发', 'prompt':'促使', 'induce':'诱导', 'induced':'诱导的',
 'inhibit':'抑制', 'inhibits':'抑制', 'block':'阻断', 'stimulate':'刺激',
 'stimulates':'刺激', 'balance':'平衡', 'equal':'相等', 'equals':'等于',
 'fit':'契合', 'small':'小', 'smaller':'较小', 'smallest':'最小',
 'large':'大', 'larger':'较大', 'largest':'最大', 'long':'长',
 'short':'短', 'high':'高', 'higher':'更高', 'highest':'最高',
 'low':'低', 'lower':'较低', 'lowest':'最低', 'tiny':'微小',
 'thin':'薄', 'thick':'厚', 'wide':'宽', 'narrow':'狭窄',
 'strong':'强', 'stronger':'更强', 'weak':'弱', 'stable':'稳定的',
 'unstable':'不稳定的', 'constant':'恒定的', 'constantly':'持续地',
 'continuous':'连续的', 'continuously':'持续地', 'rapid':'快速',
 'rapidly':'迅速地', 'slow':'缓慢', 'slowly':'缓慢地', 'fast':'快',
 'simple':'简单', 'complex':'复杂', 'fundamental':'基本',
 'primary':'主要', 'major':'主要', 'main':'主要', 'minor':'次要',
 'important':'重要', 'essential':'必需', 'necessary':'必要',
 'critical':'关键', 'key':'关键', 'central':'中心',
 'specific':'特定', 'particular':'特定', 'special':'特殊',
 'general':'一般', 'common':'常见', 'ordinary':'普通', 'unique':'独特',
 'distinct':'明显不同', 'similar':'相似', 'identical':'相同',
 'opposite':'相反', 'complementary':'互补', 'corresponding':'相应',
 'relative':'相对', 'internal':'内部', 'external':'外部',
 'inner':'内层', 'outer':'外层', 'interior':'内部', 'exterior':'外部',
 'upper':'上部', 'top':'顶部', 'bottom':'底部', 'front':'前部',
 'left':'左', 'right':'右', 'middle':'中间', 'horizontal':'水平',
 'vertical':'垂直', 'parallel':'平行', 'positive':'正', 'negative':'负',
 'neutral':'中性', 'charged':'带电的', 'electrical':'电的',
 'magnetic':'磁的', 'electromagnetic':'电磁的', 'radiant':'辐射的',
 'mechanical':'机械的', 'thermal':'热的', 'chemical':'化学的',
 'physical':'物理的', 'biological':'生物的', 'scientific':'科学的',
 'medical':'医学的', 'clinical':'临床的', 'physiological':'生理的',
 'anatomical':'解剖学的', 'structural':'结构的', 'functional':'功能的',
 'cellular':'细胞的', 'molecular':'分子的', 'atomic':'原子的',
 'subatomic':'亚原子的', 'nuclear':'核的', 'genetic':'遗传的',
 'enzymatic':'酶促的', 'acidic':'酸性的', 'alkaline':'碱性的',
 'aqueous':'水性的', 'liquid':'液态', 'solid':'固态', 'gaseous':'气态',
 'fluid':'液体', 'polar':'极性的', 'nonpolar':'非极性的',
 'saturated':'饱和的', 'unsaturated':'不饱和的', 'permeable':'可通透的',
 'semipermeable':'半透的', 'selective':'选择性', 'soluble':'可溶的',
 'insoluble':'不溶的', 'dissolved':'溶解的', 'extracellular':'细胞外',
 'intracellular':'细胞内', 'interstitial':'组织间的',
 'membrane-bound':'膜结合的', 'transmembrane':'跨膜的',
 'visceral':'脏层的', 'parietal':'壁层的', 'serous':'浆液的',
 'skeletal':'骨骼的', 'muscular':'肌肉的', 'cardiac':'心脏的',
 'rough':'粗面', 'smooth':'光面', 'red':'红', 'white':'白',
 'new':'新', 'old':'旧', 'young':'年轻', 'mature':'成熟',
 'adult':'成年', 'embryonic':'胚胎的', 'male':'男性', 'female':'女性',
 'anterior':'前', 'posterior':'后', 'superior':'上', 'inferior':'下',
 'medial':'内侧', 'lateral':'外侧', 'proximal':'近侧', 'distal':'远侧',
 'superficial':'浅', 'deep':'深', 'dorsal':'背侧', 'ventral':'腹侧',
 'cranial':'颅侧', 'caudal':'尾侧', 'prone':'俯卧', 'supine':'仰卧',
 'extreme':'极端', 'severe':'严重', 'excessive':'过量', 'adequate':'充足',
 'sufficient':'充足', 'abundant':'丰富', 'limited':'有限',
 'healthy':'健康', 'harmful':'有害', 'beneficial':'有益', 'safe':'安全',
 'dangerous':'危险', 'toxic':'有毒', 'accurate':'准确', 'precise':'精确',
 'detailed':'详细', 'available':'可用', 'appropriate':'适当',
 'compatible':'相容', 'relevant':'相关', 'rare':'罕见', 'possible':'可能',
 'impossible':'不可能', 'likely':'很可能', 'unlikely':'不太可能',
 'effective':'有效', 'efficient':'高效', 'useful':'有用', 'full':'满',
 'empty':'空', 'open':'开放', 'closed':'闭合', 'complete':'完整',
 'partial':'部分', 'entire':'整个', 'whole':'整个', 'total':'全部',
 'overall':'总体', 'added':'添加的', 'extra':'额外', 'additional':'额外',
 'further':'进一步', 'various':'各种', 'several':'数个', 'numerous':'众多',
 'trillions':'数万亿', 'billions':'数十亿', 'millions':'数百万',
 'thousands':'数千', 'hundreds':'数百', 'dozens':'数十',
 'human':'人类', 'humans':'人类', 'animal':'动物', 'animals':'动物',
 'plant':'植物', 'plants':'植物', 'bacteria':'细菌', 'bacterial':'细菌的',
 'blood':'血液', 'heart':'心脏', 'brain':'脑', 'lung':'肺', 'lungs':'肺',
 'kidney':'肾', 'kidneys':'肾', 'liver':'肝', 'stomach':'胃',
 'skin':'皮肤', 'bone':'骨', 'bones':'骨', 'muscle':'肌肉',
 'muscles':'肌肉', 'nerve':'神经', 'nerves':'神经',
 'sugar':'糖', 'sugars':'糖', 'fat':'脂肪', 'fats':'脂肪',
 'salt':'盐', 'salts':'盐', 'food':'食物', 'foods':'食物',
 'time':'时间', 'hours':'小时', 'minutes':'分钟', 'days':'天',
 'weeks':'周', 'years':'年', 'century':'世纪', 'period':'时期',
 'data':'数据', 'information':'信息', 'language':'语言',
 'latin':'拉丁语', 'greek':'希腊语', 'college':'大学', 'university':'大学',
 'community':'社区', 'course':'课程', 'education':'教育',
 'resource':'资源', 'resources':'资源', 'technology':'技术',
 'technique':'技术', 'device':'设备', 'scan':'扫描', 'scans':'扫描',
 'image':'图像', 'images':'图像', 'imaging':'成像', 'radiation':'辐射',
 'credit':'图片来源', 'figure':'图', 'table':'表', 'chapter':'章',
 'section':'节', 'page':'页', 'text':'正文', 'book':'书', 'books':'书',
 'question':'问题', 'answer':'答案', 'example':'例', 'ability':'能力',
 'life':'生命', 'living':'生命的', 'alive':'存活的', 'death':'死亡',
 'survival':'生存', 'health':'健康', 'disease':'疾病', 'disorder':'失调',
 'damage':'损伤', 'pain':'疼痛', 'surgery':'手术', 'patient':'患者',
 'physician':'医师', 'scientist':'科学家', 'research':'研究',
 'student':'学生', 'instructor':'教师', 'textbook':'教科书',
 'energy':'能量', 'force':'力', 'light':'光', 'mass':'质量',
 'water':'水', 'heat':'热', 'temperature':'温度', 'pressure':'压力',
 'body':'身体', 'bodies':'身体', 'cells':'细胞', 'cell':'细胞',
 'molecules':'分子', 'molecule':'分子', 'atoms':'原子', 'atom':'原子',
 'bonds':'化学键', 'bond':'化学键', 'acids':'酸', 'acids and bases':'酸与碱',
 'reactions':'反应', 'reaction':'反应', 'structures':'结构', 'structure':'结构',
 'systems':'系统', 'system':'系统', 'organs':'器官', 'organ':'器官',
 'tissues':'组织', 'tissue':'组织', 'elements':'元素', 'element':'元素',
 'compounds':'化合物', 'compound':'化合物', 'ions':'离子', 'ion':'离子',
 'electrons':'电子', 'electron':'电子', 'protons':'质子', 'proton':'质子',
 'neutrons':'中子', 'neutron':'中子', 'organelles':'细胞器', 'organelle':'细胞器',
 'cavities':'腔', 'cavity':'腔', 'regions':'区域', 'region':'区域',
 'planes':'切面', 'plane':'切面', 'membranes':'膜', 'membrane':'膜',
 'walls':'壁', 'wall':'壁', 'layers':'层', 'layer':'层',
 'surfaces':'表面', 'surface':'表面', 'sides':'侧', 'side':'侧',
 'parts':'部分', 'part':'部分', 'components':'组分', 'component':'组分',
 'substances':'物质', 'substance':'物质', 'materials':'材料', 'material':'材料',
 'processes':'过程', 'process':'过程', 'properties':'性质', 'property':'性质',
 'characteristics':'特征', 'steps':'步骤', 'step':'步骤',
 'stages':'阶段', 'stage':'阶段', 'phases':'时期', 'phase':'时期',
 'levels':'层次', 'level':'层次', 'types':'类型', 'type':'类型',
 'forms':'形式', 'form':'形式', 'groups':'基团', 'group':'基团',
 'chains':'链', 'chain':'链', 'strands':'链', 'strand':'链',
 'pairs':'对', 'pair':'对', 'number':'数目', 'amount':'量',
 'rate':'速率', 'ratio':'比例', 'percent':'百分比', 'value':'值',
 'values':'值', 'range':'范围', 'point':'点', 'center':'中心',
 'space':'空间', 'area':'区域', 'line':'线', 'word':'词', 'words':'词',
 'term':'术语', 'terms':'术语', 'name':'名称', 'meaning':'含义',
 'way':'方式', 'ways':'方式', 'method':'方法', 'model':'模型',
}
ALL.update({k.lower(): v for k, v in FIX.items()})
ALL.update(FIX)
for k in ('be','basic','basically','base','bases','with','into','onto','function','functions','plasma'):
    ALL[k] = FIX[k]

KEY = sorted(ALL.keys(), key=len, reverse=True)

def match_tokens(s):
    """Single-pass longest-match tokenizer: phrases first, then words."""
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

def zh_inline(s):
    s = re.sub(r'^Figure (\d+(?:\.\d+)?)$', r'图 \1', s)
    s = re.sub(r'^Table (\d+(?:\.\d+)?)$', r'表 \1', s)
    return LINK_ZH.get(s, TERM_ZH.get(s, TERM_ZH.get(s.lower(), s)))

def translate_tokens(s):
    return cleanup(''.join(match_tokens(s)))

def cleanup(z):
    z = re.sub(r'\s+', '', z)
    z = z.replace('的之', '的').replace('之的', '的').replace('的的', '的')
    z = z.replace('与与', '与').replace('为为', '为').replace('是是', '是')
    z = z.replace('于于', '于').replace('由由', '由').replace('至至', '至')
    z = z.replace('了了', '了').replace('，,', '，').replace('。。', '。')
    z = z.replace('称为为', '称为').replace('为称为', '称为')
    return z

# ---- Sentence / clause-level templates for common book frames ----
SENTENCES = [
 # question stems
 (r'^Which of the following is not (.+?)\?$', r'以下哪项不是\1？'),
 (r'^Which of the following is (.+?)\?$', r'以下哪项是\1？'),
 (r'^Which of the following (.+?)\?$', r'以下哪项\1？'),
 (r'^Which of these (.+?)\?$', r'以下哪项\1？'),
 (r'^What is the (.+?)\?$', r'\1是什么？'),
 (r'^What are the (.+?)\?$', r'\1有哪些？'),
 (r'^What is (.+?)\?$', r'\1是什么？'),
 (r'^What are (.+?)\?$', r'\1有哪些？'),
 (r'^Why is (.+?)\?$', r'为什么\1？'),
 (r'^Why does (.+?)\?$', r'为什么\1？'),
 (r'^How does (.+?)\?$', r'\1如何？'),
 (r'^How is (.+?)\?$', r'\1如何？'),
 (r'^Where is (.+?)\?$', r'\1位于何处？'),
 # imperatives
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
 # declarative frames
 (r'^(\w[\w\s\-]+?) is (?:a|an) (.+?) (?:that|which) (.+?)\.$', r'\1是一种\2，其\3。'),
 (r'^(\w[\w\s\-]+?) is (?:a|an) (.+?)\.$', r'\1是一种\2。'),
 (r'^(\w[\w\s\-]+?) are (.+?)\.$', r'\1是\2。'),
]

CLAUSES = [
 (r'\bthe (?:structure|composition|function|organization|study|role|process|formation|movement|transport|control|regulation|development|growth|division|replication|synthesis|breakdown|exchange|components|functions|structures|properties) of (?:the )?([A-Za-z][A-Za-z\s\-]+?)(?=[,.;:]|\s(?:is|are|was|were|and|or|that|which|in|by|to|as|with|for)\b|$)',
  lambda m: translate_tokens(m.group(1)) + '的' + translate_tokens(m.group(0).split(' of ')[0].split()[-1])),
]

def translate(text):
    s = htmllib.unescape(text).replace('\xa0', ' ')
    if '<math' in s:
        return s
    t = s.strip()
    if t.startswith('Figure ') or t.startswith('Table ') or t in LINK_ZH or t.lower() in TERM_ZH:
        return zh_inline(t)
    # exact known sentences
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
