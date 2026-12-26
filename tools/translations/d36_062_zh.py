# -*- coding: utf-8 -*-
"""D36-062 汉化引擎：复用 d36_052 短语/术语词典 + d36_060 广泛词库 + 本批补充。"""
import re, html as H, sys
sys.path.insert(0, 'tools/translations')
from d36_052_gloss import ALL as A52
from d36_052_terms import TERM_ZH as T52
from d36_052_patch import RULES as P52
import d36_060_zh as Z60

TITLES = {
 '28-3-fetal-development': '28.3 胎儿发育',
 '28-4-changes-during-pregnancy-labor-and-birth': '28.4 妊娠、分娩与出生时母体的变化',
 '28-5-adjustments-of-the-infant-at-birth-and-postnatal-stages': '28.5 婴儿出生时及出生后各阶段的适应',
 '28-6-lactation': '28.6 泌乳',
 '28-7-patterns-of-inheritance': '28.7 遗传方式',
 '28-key-terms': '关键术语', '28-chapter-review': '本章小结',
 '28-interactive-link-questions': '互动链接题', '28-review-questions': '复习题',
 '28-critical-thinking-questions': '批判性思考题', 'references': '参考文献', 'index': '索引',
 'preface': '前言', '1-introduction': '引言',
 '1-1-overview-of-anatomy-and-physiology': '1.1 解剖学与生理学概述',
 '1-2-structural-organization-of-the-human-body': '1.2 人体的结构层次',
 '1-3-functions-of-human-life': '1.3 人类生命活动的功能',
 '1-4-requirements-for-human-life': '1.4 人类生命所需的条件',
 '1-5-homeostasis': '1.5 稳态', '1-6-anatomical-terminology': '1.6 解剖学术语',
 '1-7-medical-imaging': '1.7 医学影像', '1-key-terms': '关键术语',
 '1-chapter-review': '本章小结', '1-interactive-link-questions': '互动链接题',
 '1-review-questions': '复习题', '1-critical-thinking-questions': '批判性思考题',
 '2-introduction': '引言',
 '2-1-elements-and-atoms-the-building-blocks-of-matter': '2.1 元素与原子：构成物质的基本单位',
 '2-2-chemical-bonds': '2.2 化学键', '2-3-chemical-reactions': '2.3 化学反应',
 '2-4-inorganic-compounds-essential-to-human-functioning': '2.4 维持人体功能所必需的无机化合物',
 '2-5-organic-compounds-essential-to-human-functioning': '2.5 维持人体功能所必需的有机化合物',
 '2-key-terms': '关键术语', '2-chapter-review': '本章小结',
 '2-interactive-link-questions': '互动链接题', '2-review-questions': '复习题',
}

HEADINGS = {}
HEADINGS.update({
 'Sexual Differentiation': '性分化', 'The Fetal Circulatory System': '胎儿循环系统',
 'Other Organ Systems': '其他器官系统', 'Interactive Link': '互动链接',
 'Disorders of the...': '……的失调', 'Developing Fetus': '发育中的胎儿',
 'Effects of Hormones': '激素的作用', 'Weight Gain': '体重增加',
 'Changes in Organ Systems During Pregnancy': '妊娠期间器官系统的变化',
 'Digestive and Urinary System Changes': '消化系统与泌尿系统的变化',
 'Circulatory System Changes': '循环系统的变化', 'Respiratory System Changes': '呼吸系统的变化',
 'Integumentary System Changes': '皮肤系统的变化', 'Physiology of Labor': '分娩的生理学',
 'Stages of Childbirth': '分娩的阶段', 'Cervical Dilation': '宫颈扩张',
 'Expulsion Stage': '胎儿娩出期', 'Afterbirth': '胎盘娩出',
 'Respiratory Adjustments': '呼吸系统的适应', 'Circulatory Adjustments': '循环系统的适应',
 'Thermoregulatory Adjustments': '体温调节的适应',
 'Gastrointestinal and Urinary Adjustments': '胃肠与泌尿系统的适应',
 'Homeostatic Imbalances': '稳态失衡', 'Homeostasis in the Newborn: Apgar Score': '新生儿的稳态：阿普加评分',
 'Structure of the Lactating Breast': '泌乳期乳房的结构', 'The Process of Lactation': '泌乳过程',
 'Changes in the Composition of Breast Milk': '乳汁成分的变化',
 'From Genotype to Phenotype': '从基因型到表型', 'Mendel’s Theory of Inheritance': '孟德尔遗传理论',
 'Autosomal Dominant Inheritance': '常染色体显性遗传', 'Autosomal Recessive Inheritance': '常染色体隐性遗传',
 'X-linked Dominant or Recessive Inheritance': 'X 连锁显性或隐性遗传',
 'Other Inheritance Patterns: Incomplete Dominance, Codominance, and Lethal Alleles':
   '其他遗传方式：不完全显性、共显性与致死等位基因',
 'Chapter Review': '本章小结', 'Key Terms': '关键术语', 'Review Questions': '复习题',
 'Critical Thinking Questions': '批判性思考题', 'Learning Objectives': '学习目标',
 'Chapter Objectives': '本章目标', 'Introduction': '引言', 'References': '参考文献',
 'Index': '索引', 'Preface': '前言',
})

# 本批高频缺失词与短语（保留 URL/文献专名不译）
EXTRA = {
 'cited':'引用','cited 2013':'引用 2013','internet':'互联网','available from':'获取自',
 'science':'《科学》','nature':'《自然》','atlanta':'亚特兰大','ga':'佐治亚州',
 'pubmed':'PubMed','ncbi':'NCBI','nlm':'美国国家医学图书馆','nih':'美国国立卫生研究院',
 'completion':'完成','genetically':'遗传学上','distinguishable':'可区分的','morphologically':'形态学上',
 'integrated':'整合','severed':'切断','reconfigured':'重新配置','tube-shaped':'管状',
 'differentiates':'分化','shortcuts':'捷径','surgical':'外科的','diversion':'改道',
 'oxygenate':'使含氧','bypassing':'绕过','trickle':'少量','bypasses':'绕过',
 'uninflated':'未膨胀的','myocardium':'心肌','repeats':'重复','undeveloped':'未发育的',
 'jerky':'抽动式的','well-controlled':'控制良好的','blinking':'眨眼','scalp':'头皮',
 'well-formed':'成形良好的','restrictions':'空间限制','bent':'弯曲','knees':'膝',
 'sebaceous':'皮脂腺的','moisturizes':'滋润','lubrication':'润滑','silky':'柔滑',
 'coated':'包覆','insulating':'绝缘的','sheaths':'鞘','myelination':'髓鞘化',
 'adolescence':'青春期','eyelashes':'睫毛','exhibits':'表现出','approximate':'近似',
 'proportions':'比例','leaner':'更瘦长','hypodermis':'皮下组织','weighs':'重达',
 'confined':'受限','head-to-toe':'头顶至足底','tarry':'柏油样','seedy':'籽状',
 'devoid':'缺乏','deprivation':'剥夺','abuse':'滥用','cocaine':'可卡因','depletion':'耗竭',
 'post-term':'过期','gasping':'喘息','interferes':'干扰','perinatal':'围产期的',
 'sepsis':'脓毒症','irritates':'刺激','ruptures':'破裂','stained':'染成',
 'labored':'费力','barrel-shaped':'桶状','coarse':'粗糙','rattling':'啰音',
 'confirm':'确认','obstruct':'阻塞','stripping':'剥离','obstetricians':'产科医师',
 'approximation':'近似值','climb':'攀升','biological':'生物学的','outlet':'出口',
 'protecting':'保护','intensify':'增强','enlarges':'增大','ramps':'逐步增加',
 'markedly':'显著地','persist':'持续','subsides':'消退','complaint':'不适',
 'constrictive':'压迫性的','exacerbated':'加重','substantially':'大幅','manage':'处理',
 'moderately':'中度','hampering':'妨碍','varicose':'静脉曲张','descends':'下降',
 'ameliorates':'缓解','bleeds':'出血','weather':'天气','humidifier':'加湿器',
 'stretches':'伸展','deposits':'沉积','thighs':'大腿','striae':'妊娠纹',
 'silvery':'银白色','melanocyte-stimulating':'促黑素细胞','darkens':'变深',
 'areolae':'乳晕','darken':'变暗','discolor':'变色','chloasma':'黄褐斑',
 'persists':'持续','plateau':'平台期','overpowers':'压过','uterine-calming':'抑制子宫收缩的',
 'relieved':'缓解','so-called':'所谓','bloody':'血性','loosens':'松弛','boosting':'促进',
 'surprising':'令人惊讶的','progressing':'进展','induced':'诱导','pharmaceutical':'药物',
 'version':'胎位转正','intravenous':'静脉内','head-down':'头低位','regarded':'视为',
 'stimulant':'刺激剂','myometrial':'子宫肌层的','widely':'广泛','reflexive':'反射性',
 'lengthy':'漫长','vacuum':'负压吸引','forceps':'产钳','orientation':'朝向',
 'faces':'朝向','buttocks':'臀部','vaginally':'经阴道','today':'如今','edges':'边缘',
 'tears':'撕裂','aspirate':'吸入','birthed':'娩出','double-clamped':'双重夹闭',
 'clamps':'夹子','shears':'剪断','attempt':'尝试','manual':'手动','successful':'成功的',
 'detachment':'剥离','recently':'近期','rubra':'红色','pinkish':'淡粉色','tenth':'第十',
 'scant':'少量','crisis':'危象','snuggled':'紧贴','forcibly':'用力','limiting':'限制',
 'colder':'较冷','brighter':'更亮','louder':'更响','natal':'出生','spans':'持续',
 'thirtieth':'第三十','inhaling':'吸入','opportunity':'机会','elevating':'抬高',
 'aspirated':'误吸','reconfiguration':'重构','wharton’s':'华顿','jelly':'胶',
 'pulsating':'搏动','existing':'已有的','reconfigures':'重构','permanently':'永久',
 'reverses':'逆转','ovalis':'卵圆窝','arteriosum':'动脉韧带','thermoregulatory':'体温调节',
 'floats':'漂浮','fluctuation':'波动','exposes':'暴露','musculature':'肌肉组织',
 'underdeveloped':'发育不全','harder':'更困难','familiar':'熟悉','engage':'参与',
 'automatically':'自动','inhibitors':'抑制剂','harbors':'携带','invasion':'侵袭',
 'stark':'明显','inefficient':'低效','midwife':'助产士','nurse':'护士',
 'anesthesiologist':'麻醉师','virginia':'弗吉尼亚','healthcare':'医疗',
 'providers':'提供者','wellbeing':'健康','analgesics':'镇痛药','anesthetics':'麻醉药',
 'assessed':'评估','criterion':'标准','assigned':'评分','painless':'无痛',
 'instruments':'器械','scoring':'评分','mnemonic':'助记词','grimace':'皱眉',
 'immediate':'立即','resuscitate':'复苏','assessment':'评估','ideal':'理想',
 'non-lactating':'非泌乳','milk-transporting':'输乳','balloon-like':'气球状',
 'radially':'呈放射状','perforations':'穿孔','bumps':'隆起','darkened':'变暗',
 'montgomery':'蒙哥马利','chapping':'皲裂','cracking':'裂开','instrumental':'器械',
 'establishment':'建立','anatomically':'解剖学上','plateaus':'趋于稳定','lifted':'抬起',
 'commences':'开始','suckles':'哺乳','neuroendocrine':'神经内分泌','breastfeed':'母乳喂养',
 'nipples':'乳头','nonsterile':'非无菌','substitute':'替代品','soreness':'酸痛',
 'triplets':'三胞胎','spurts':'喷出','resumed':'恢复','laxative':'泻药',
 'neurotoxic':'神经毒性','phototherapy':'光疗','codes':'编码','behavioral':'行为',
 'concept':'概念','social':'社会','legal':'法律','concepts':'概念','parenthood':'为人父母',
 'banding':'显带','indicating':'表明','nondominant':'非显性','simplest':'最简单',
 'scenario':'情形','theoretical':'理论','experimental':'实验','sequencing':'测序',
 'annotation':'注释','helped':'帮助','better':'更好','multigenic':'多基因',
 'handful':'少数','single-gene':'单基因','clinicians':'临床医师','contemporary':'当代',
 'rests':'依赖','nineteenth-century':'19 世纪','gregor':'格雷戈尔','garden':'花园',
 'discrete':'离散','mated':'交配','differed':'不同','looked':'表现','possessed':'具有',
 'variations':'变异','studied':'研究','lineage':'谱系','showed':'显示','reappeared':'重现',
 'proposed':'提出','language':'语言','homo-':'纯合','hetero-':'杂合','practice':'实践',
 'capital':'大写','lowercase':'小写','letters':'字母','indistinguishable':'无法区分',
 'deduced':'推断','seems':'似乎','interesting':'有趣','genotypic':'基因型',
 'share':'共享','reappearing':'重现','prompted':'促使','formulate':'提出',
 'diversity':'多样性','mendelian':'孟德尔','fundamentals':'基础','qualifiers':'限定条件',
 'applying':'应用','findings':'发现','phenotypic':'表型','overcame':'克服',
 'variability':'变异性','defective':'缺陷','inherits':'遗传','autosomes':'常染色体',
 'non-sex':'非性','deformities':'畸形','creator':'创立者','british':'英国',
 'geneticist':'遗传学家','reginald':'雷金纳德','achondroplastic':'软骨发育不全性',
 'childbearing':'育龄','tenacious':'顽强','lived':'生活','technology':'技术',
 'tracks':'追踪','autosome':'常染色体','illnesses':'疾病','sickle-cell':'镰状细胞',
 'resistant':'抵抗','blood-clotting':'凝血','hemophilia':'血友病','dystrophy':'营养不良',
 'imagine':'设想','snapdragons':'金鱼草','red-flowered':'红花','white-flowered':'白花',
 'pink-flowered':'粉花','curly':'卷曲','incompletely':'不完全','straight-hair':'直发',
 'blended':'混合','classic':'经典','masks':'掩盖','co-dominant':'共显性',
 'homozygotes':'纯合子','stillbirths':'死产','irreversible':'不可逆','offered':'提供',
 'insults':'损伤','viruses':'病毒','smoke':'烟雾','abortions':'流产','incorrect':'错误',
 'matters':'事项','monosomy':'单体','women':'女性','intricate':'复杂',
 'orchestration':'协调','intends':'旨在','partner':'伴侣','interpret':'解读',
 'risks':'风险','status':'状态','fragile':'脆性','disabilities':'残疾','educate':'宣教',
 'implications':'意义','amniocentesis':'羊膜穿刺','sampling':'取样','advantages':'优点',
 'drawbacks':'缺点','partners':'伴侣','unborn':'未出生','undergraduate':'本科',
 'program':'项目','accredited':'认证','certification':'资格认证','attained':'获得',
 'examinations':'考试','references':'参考文献','abstract':'摘要','facts':'事实',
 'preview':'预览','weekly':'每周','completion':'完成','listening':'聆听',
 'cow’s':'牛的','mother':'母亲','father':'父亲','woman':'女性','daughter':'女儿',

}

EXTRA.update({'abstract': '摘要', 'content': '内容', 'fulltext': '全文', 'sciencemag': '科学网', 'science': '《科学》', 'nature': '《自然》', 'jan': '1 月', 'feb': '2 月', 'mar': '3 月', 'apr': '4 月', 'may': '5 月', 'jun': '6 月', 'jul': '7 月', 'aug': '8 月', 'sep': '9 月', 'oct': '10 月', 'nov': '11 月', 'dec': '12 月', 'prolong': '延长', 'excited': '兴奋', 'glia': '神经胶质', 'neurogenesis': '神经发生', 'mammalian': '哺乳动物', 'transfusion': '输血', 'transplantation': '移植', 'immunology': '免疫学', 'retrovirus': '逆转录病毒', 'epidemiology': '流行病学', 'racial': '种族的', 'ethnic': '族裔的', 'dependence': '依赖', 'lifetimes': '寿命', 'lives': '寿命', 'annals': '年鉴', 'actuarial': '精算', 'pathology': '病理学', 'rhinovirus': '鼻病毒', 'carcinoma': '癌', 'dermatology': '皮肤病学', 'tattoos': '文身', 'piercings': '穿孔', 'atlantic': '大西洋月刊', 'progestin': '孕激素', 'insulin': '胰岛素', 'glucagon': '胰高血糖素', 'estrogen': '雌激素', 'progesterone': '孕酮', 'testosterone': '睾酮', 'oxytocin': '催产素', 'prolactin': '催乳素', 'relaxin': '松弛素', 'pituitary': '垂体', 'hypothalamus': '下丘脑', 'thyroid': '甲状腺', 'adrenal': '肾上腺', 'ovary': '卵巢', 'ovaries': '卵巢', 'testis': '睾丸', 'testes': '睾丸', 'placenta': '胎盘', 'umbilical': '脐带的', 'fetus': '胎儿', 'fetal': '胎儿的', 'embryo': '胚胎', 'embryonic': '胚胎的', 'newborn': '新生儿', 'lactation': '泌乳', 'colostrum': '初乳', 'milk': '乳汁', 'breast': '乳房', 'nipple': '乳头', 'meconium': '胎粪', 'lanugo': '胎毛', 'vernix': '胎脂', 'apgar': '阿普加', 'lochia': '恶露', 'inheritance': '遗传', 'allele': '等位基因', 'alleles': '等位基因', 'genotype': '基因型', 'phenotype': '表型', 'dominant': '显性', 'recessive': '隐性', 'heterozygous': '杂合的', 'homozygous': '纯合的', 'autosomal': '常染色体的', 'punnett': '庞氏', 'mendel': '孟德尔', 'mendelian': '孟德尔的', 'karyotype': '核型', 'trisomy': '三体', 'monosomy': '单体', 'nondisjunction': '不分离', 'huntington': '亨廷顿', 'marfan': '马凡', 'tay': '泰', 'sachs': '萨克斯', 'hemophilia': '血友病', 'dystrophy': '营养不良', 'sickle': '镰状', 'amniocentesis': '羊膜穿刺', 'counseling': '咨询', 'counselor': '咨询师', 'genetics': '遗传学', 'genetic': '遗传的', 'gene': '基因', 'genes': '基因', 'chromosome': '染色体', 'chromosomes': '染色体', 'shunt': '分流', 'shunts': '分流', 'ductus': '导管', 'ovale': '卵圆孔', 'arteriosus': '动脉导管', 'venosus': '静脉导管', 'foramen': '孔', 'cloaca': '泄殖腔', 'müllerian': '苗勒管', 'wolffian': '中肾管', 'chorionic': '绒毛膜的', 'trophoblast': '滋养层', 'blastocyst': '囊胚', 'morula': '桑椹胚', 'zygote': '合子', 'pregnancy': '妊娠', 'pregnant': '妊娠的', 'gestation': '妊娠', 'childbirth': '分娩', 'labor': '分娩', 'trimester': '孕期', 'trimesters': '孕期', 'placental': '胎盘的', 'uterus': '子宫', 'uterine': '子宫的', 'cervix': '子宫颈', 'vagina': '阴道', 'vaginal': '阴道的', 'oocyte': '卵母细胞', 'sperm': '精子', 'fertilization': '受精', 'implantation': '着床', 'ovulation': '排卵', 'conception': '受孕', 'postpartum': '产后', 'postnatal': '出生后', 'neonatal': '新生儿的', 'prenatal': '产前的', 'parturition': '分娩', 'lactating': '泌乳期', 'breastfeeding': '母乳喂养'})
EXTRA.update({'mid': '中期', 'lay': '铺垫', 'tan': '黄褐色', 'hips': '髋', 'torn': '撕裂', 'fade': '消退', 'drip': '滴注', 'numb': '麻木', 'cut': '切断', 'neo': '新', 'monk': '僧侣', 'knew': '知道', 'came': '出现', 'says': '称', 'seed': '籽', 'real': '真实', 'ago': '以前', 'wavy': '波浪状', 'news': '新闻', 'inc': '公司', 'occupy': '占据', 'blastomere': '卵裂球', 'imminent': '临近', 'unchanged': '不变', 'granules': '颗粒', 'epidermis': '表皮', 'cylinder': '圆柱', 'impenetrable': '不可穿透', 'embeds': '嵌入', 'expresses': '表达', 'shrinkage': '萎缩', 'silk': '丝', 'whitish': '发白', 'healed': '愈合', 'implanted': '植入', 'longitudinally': '纵向', 'invagination': '内陷', 'rod': '杆', 'manifestation': '表现', 'placement': '位置', 'mathematical': '数学', 'felt': '感到', 'determination': '决定', 'shortcut': '捷径', 'repeating': '重复', 'shell': '外壳', 'precede': '先于', 'abate': '减轻', 'gel': '凝胶', 'attacked': '攻击', 'phagocytic': '吞噬的', 'improves': '改善', 'doubles': '加倍', 'enveloped': '包绕', 'plan': '计划', 'counterpart': '对应物', 'ossifies': '骨化', 'blinks': '眨眼', 'attributable': '归因于', 'defenses': '防御', 'discretely': '分别', 'articulated': '阐明', 'variants': '变体', 'postulated': '推测', 'interested': '关注', 'lethality': '致死性', 'blastocysts': '囊胚', 'disintegrates': '解体', 'hatches': '孵出', 'gave': '给予', 'became': '成为', 'flush': '冲洗', 'assume': '假定', 'culprit': '诱因', 'dilating': '扩张', 'arteriosis': '动脉炎', 'feedings': '喂养', 'conceiving': '受孕', 'ovulates': '排卵', 'sluggishly': '迟缓地', 'gone': '消失', 'saturday': '周六', 'unprotected': '无保护', 'tuesday': '周二', 'twinge': '刺痛', 'feels': '感到', 'ovulating': '排卵', 'anxious': '焦虑', 'valid': '有效', 'episode': '发作', 'recommends': '建议', 'fortified': '强化', 'incorporating': '纳入', 'reveals': '显示', 'home': '家中', 'anywhere': '任何部位', 'exam': '检查', 'dilated': '扩张', 'infusion': '输注', 'prolong': '延长', 'monkeys': '猴', 'aug': '8 月', 'jan': '1 月', 'excited': '兴奋', 'neurogenesis': '神经发生', 'mammalian': '哺乳动物', 'apr': '4 月', 'nov': '11 月', 'dec': '12 月', 'mar': '3 月', 'src': '来源', 'nyt': '纽约时报', 'cited': '引用', 'mid-cycle': '月经中期', 'time-lapse': '延时', 'finger-like': '指状', 'cap-like': '帽状', 'balloon-like': '气球状', 'rod-shaped': '杆状', 'tube-shaped': '管状', 'cheese-like': '干酪样', 'gel-like': '凝胶状', 'silk-like': '丝状', 'head-down': '头低位', 'head-to-toe': '头顶至足底', 'double-clamped': '双重夹闭', 'pre-pregnancy': '孕前', 'non-lactating': '非泌乳', 'milk-transporting': '输乳', 'uterine-calming': '抑制子宫收缩', 'blood-clotting': '凝血', 'sex-linked': '伴性', 'single-gene': '单基因', 'pure-breeding': '纯种', 'purebred': '纯种', 'first-generation': '子一代', 'second-generation': '子二代', 'third-generation': '子三代', 'nonshivering': '非寒战', 'post-term': '过期产', 'x-linked': 'X 连锁', 'low-calorie': '低热量', 'short-term': '短期', 'nineteenth-century': '19 世纪', 'colostrum': '初乳', 'prolactin': '催乳素', 'oxytocin': '催产素', 'relaxin': '松弛素', 'estrogen': '雌激素', 'estrogens': '雌激素', 'progesterone': '孕酮', 'hcg': '人绒毛膜促性腺激素', 'apgar': '阿普加', 'lochia': '恶露', 'meconium': '胎粪', 'lanugo': '胎毛', 'vernix': '胎脂', 'caseosa': '胎脂', 'breech': '臀位', 'vertex': '头位', 'occiput': '枕部', 'episiotomy': '会阴切开术', 'let-down': '射乳反射', 'foremilk': '前乳', 'hindmilk': '后乳', 'areola': '乳晕', 'lactiferous': '输乳', 'lactocytes': '泌乳细胞', 'myoepithelial': '肌上皮', 'montgomery': '蒙哥马利腺', 'cloaca': '泄殖腔', 'müllerian': '苗勒管', 'wolffian': '中肾管', 'bipotential': '双潜能', 'ductus': '导管', 'venosus': '静脉导管', 'arteriosus': '动脉导管', 'ovale': '卵圆孔', 'foramen': '孔', 'shunts': '分流', 'valve': '瓣膜', 'bypass': '绕过', 'oxygenated': '含氧的', 'deoxygenated': '脱氧的', ' trimester': '孕期', 'trimester': '孕期', 'trimesters': '孕期', 'placentation': '胎盘形成', 'parturition': '分娩', 'postpartum': '产后', 'postnatal': '出生后', 'neonatal': '新生儿的', 'prenatal': '产前的', 'gestational': '妊娠的', 'conceptus': '孕体', 'blastocyst': '囊胚', 'blastocoel': '囊胚腔', 'trophoblast': '滋养层', 'syncytiotrophoblast': '合体滋养层', 'cytotrophoblast': '细胞滋养层', 'morula': '桑椹胚', 'zygote': '合子', 'gamete': '配子', 'gametes': '配子', 'oocyte': '卵母细胞', 'sperm': '精子', 'acrosome': '顶体', 'acrosomal': '顶体的', 'capacitation': '获能', 'corona': '放射冠', 'radiata': '放射冠', 'pellucida': '透明带', 'polyspermy': '多精入卵', 'cortical': '皮质', 'cleavage': '卵裂', 'gastrulation': '原肠形成', 'neurulation': '神经胚形成', 'organogenesis': '器官发生', 'epiblast': '上胚层', 'hypoblast': '下胚层', 'allantois': '尿囊', 'amnion': '羊膜', 'amniotic': '羊膜的', 'chorionic': '绒毛膜的', 'endometrium': '子宫内膜', 'myometrium': '子宫肌层', 'decidua': '蜕膜', 'decidual': '蜕膜的', 'cervix': '子宫颈', 'uterus': '子宫', 'uterine': '子宫的', 'vagina': '阴道', 'vaginal': '阴道的', 'placenta': '胎盘', 'placental': '胎盘的', 'umbilical': '脐带的', 'umbilicus': '脐', 'wharton': '华顿', 'fetuses': '胎儿', 'embryo': '胚胎', 'embryonic': '胚胎的', 'fetus': '胎儿', 'fetal': '胎儿的', 'newborn': '新生儿', 'newborns': '新生儿', 'infant': '婴儿', 'childbirth': '分娩', 'labor': '分娩', 'pregnancy': '妊娠', 'pregnant': '妊娠的', 'gestation': '妊娠', 'conception': '受孕', 'fertilization': '受精', 'implantation': '着床', 'Ovulation': '排卵', 'ovulation': '排卵', 'corpus': '体', 'luteum': '黄体', 'allele': '等位基因', 'alleles': '等位基因', 'genotype': '基因型', 'genotypes': '基因型', 'phenotype': '表型', 'phenotypes': '表型', 'heterozygous': '杂合的', 'homozygous': '纯合的', 'heterozygotes': '杂合子', 'homozygotes': '纯合子', 'autosomal': '常染色体的', 'autosomes': '常染色体', 'dominant': '显性', 'recessive': '隐性', 'dominance': '显性', 'recessiveness': '隐性', 'codominance': '共显性', 'codominant': '共显性', 'mendel': '孟德尔', 'punnett': '庞氏', 'karyotype': '核型', 'nondisjunction': '不分离', 'trisomy': '三体', 'monosomy': '单体', 'turner': '特纳', 'klinefelter': '克氏', 'huntington': '亨廷顿', 'marfan': '马凡', 'tay': '泰', 'sachs': '萨克斯', 'achondroplastic': '软骨发育不全', 'neurofibromatosis': '神经纤维瘤病', 'hemophilia': '血友病', 'dystrophy': '营养不良', 'sickle': '镰状', 'cell': '细胞', 'anemia': '贫血', 'trait': '性状', 'traits': '性状', 'inherit': '遗传', 'inherited': '遗传的', 'inheritance': '遗传', 'inheriting': '遗传', 'heritable': '可遗传的', 'offspring': '后代', 'parent': '亲本', 'parents': '亲本', 'parental': '亲本的', 'generation': '世代', 'generations': '世代', 'probability': '概率', 'chance': '几率', 'likelihood': '可能性', 'crossed': '杂交', 'sex': '性别', 'chromosome': '染色体', 'chromosomes': '染色体', 'chromosomal': '染色体的', 'haploid': '单倍体', 'diploid': '二倍体', 'meiosis': '减数分裂', 'segregation': '分离', 'assortment': '自由组合', 'counselor': '咨询师', 'counselors': '咨询师', 'counseling': '咨询', 'testing': '检测', 'amniocentesis': '羊膜穿刺', 'score': '评分', 'scores': '评分', 'scoring': '评分', 'resuscitate': '复苏', 'midwife': '助产士', 'anesthesiologist': '麻醉师', 'obstetrician': '产科医师', 'obstetricians': '产科医师', 'pitocin': '催产素', 'braxton': '布拉克斯顿', 'hicks': '希克斯', 'bloody': '血性', 'rubra': '红色', 'alba': '白色', 'pinkish': '淡粉色', 'engorgement': '乳房胀满', 'lactation': '泌乳', 'lactating': '泌乳期', 'breastfeeding': '母乳喂养', 'breast': '乳房', 'breasts': '乳房', 'breastfeed': '母乳喂养', 'nipple': '乳头', 'nipples': '乳头', 'immunoglobulins': '免疫球蛋白', 'phototherapy': '光疗', 'hyperbilirubinemia': '高胆红素血症', 'thermogenesis': '产热', 'brown': '棕色', 'fat': '脂肪', 'cold': '寒冷', 'oxygen': '氧', 'glucose': '葡萄糖', 'suckling': '吮吸', 'sucking': '吮吸', 'milk': '乳汁', 'mammary': '乳腺的', 'newborn’s': '新生儿的', 'infant’s': '婴儿的', 'oocyte’s': '卵母细胞的', 'embryo’s': '胚胎的', 'mother’s': '母亲的', 'father’s': '父亲的', 'person’s': '人的', 'parent’s': '亲本的', 'cow’s': '牛的', 'couple’s': '夫妇的', 'newborns’': '新生儿的', 'children’s': '儿童的', 'baby’s': '婴儿的', 'woman’s': '女性的'})
ALL = dict(Z60.ALL)
ALL.update({k.lower(): v for k, v in A52.items()})
ALL.update({k.lower(): v for k, v in T52.items()})
ALL.update({k.lower(): v for k, v in EXTRA.items()})
for k, v in {'the':'','a':'','an':'','of':'的','and':'与','or':'或','to':'至','in':'于',
             'on':'于','at':'于','for':'为','by':'由','from':'自','as':'作为','is':'是',
             'are':'是','was':'是','were':'是','be':'是','that':'该','which':'其',
             'this':'此','these':'这些','those':'那些','it':'其','its':'其','their':'其',
             'you':'你','your':'你的','we':'我们','our':'我们的','with':'与','into':'进入',
             'during':'在……期间','between':'在……之间','through':'经','after':'在……之后',
             'before':'在……之前','until':'直至','from the':'自','in the':'在……中',
             'of the':'……的','to the':'至……','the end of':'……的末端','in utero':'在子宫内'}.items():
    ALL[k] = v
PHRASE_KEY = sorted([k for k in ALL if ' ' in k], key=lambda k: (-len(k), k))
WORD_KEY = sorted([k for k in ALL if ' ' not in k], key=lambda k: (-len(k), k))

def clean(s):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', s)).strip()

PHRASE_KEY = sorted([k for k in ALL if ' ' in k], key=lambda k: (-len(k), k))
WORD_KEY = sorted([k for k in ALL if ' ' not in k], key=lambda k: (-len(k), k))

def translate_tokens(s):
    out, i, n = [], 0, len(s)
    while i < n:
        c = s[i]
        if c.isalnum() or c in "’'-":
            best = None
            for key in PHRASE_KEY:
                L = len(key)
                if L <= n - i and s[i:i+L].lower() == key and (i == 0 or not s[i-1].isalnum()) and (i+L == n or not s[i+L].isalnum()):
                    best = key
                    break
            if not best:
                for key in WORD_KEY:
                    L = len(key)
                    if L <= n - i and s[i:i+L].lower() == key and (i+L == n or not (s[i+L].isalnum() or s[i+L] in "’'-")):
                        best = key
                        break
            if best:
                out.append(ALL[best])
                i += len(best)
                continue
            j = i + 1
            while j < n and (s[j].isalnum() or s[j] in "’'-"):
                j += 1
            out.append(ALL.get(s[i:j].lower(), s[i:j]))
            i = j
            continue
        out.append(c)
        i += 1
    return Z60.cleanup(''.join(out))

def translate(text):
    s = H.unescape(text).replace('\xa0', ' ')
    for a, b in [('By the end of this section, you will be able to:', '学完本节后，你将能够：'),
                 ('After studying this chapter, you will be able to:', '学完本章后，你将能够：')]:
        if a.lower() in s.lower():
            idx = s.lower().index(a.lower())
            return s[:idx] + b + translate_tokens(s[idx+len(a):])
    return translate_tokens(s)

    s = H.unescape(text).replace('\xa0', ' ')
    return Z60.cleanup(''.join(Z60.match_tokens(s)))
