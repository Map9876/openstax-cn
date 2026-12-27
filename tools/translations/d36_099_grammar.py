# -*- coding: utf-8 -*-
"""语序整理与高频句型改写，提升生物学译文可读性。"""

# 英文文本 -> 自然中文完整句（在分词翻译前应用，按序匹配）
SENTENCE = [
 (r'^Senses provide information about the body and its environment\.',
  '感觉提供关于身体及其环境的信息。'),
 (r'^There are two broad types of cellular systems that perform sensory transduction\.',
  '执行感觉转导的细胞系统大致有两类。'),
 (r'^The first step in sensation is reception, which is the activation of sensory receptors by stimuli',
  '感觉的第一步是感受，即刺激激活感觉受体'),
 (r'^The most fundamental function of a sensory system is the translation of a sensory signal to an electrical signal in the nervous system\.',
  '感觉系统最基本的功能是把感觉信号转化为神经系统中的电信号。'),
 (r'^A sensory activation occurs when a physical or chemical stimulus is processed into a neural signal',
  '当物理或化学刺激被感觉受体转化为神经信号（感觉转导）时，就产生了感觉激活'),
 (r'^Perception is an individual interpretation of a sensation and is a brain function\.',
  '知觉是个体对感觉的解释，是脑的功能。'),
 (r'^Humans have (five )?special senses',
  '人类具有特殊感觉'),
 (r'^All sensory signals, except those from the olfactory system, enter the central nervous system',
  '除来自嗅觉系统的信号外，所有感觉信号都进入中枢神经系统'),
 (r'^In humans, with the exception of olfaction, all sensory signals are routed from',
  '在人类中，除嗅觉外，所有感觉信号均由'),
 (r'^Somatosensation includes all sensation received from the skin and mucous membranes',
  '躯体感觉包括来自皮肤、黏膜以及四肢和关节的所有感觉'),
 (r'^There are (several |five |three |two |four )?types of',
  '存在若干类型的'),
 (r'^There are (five |four |three |two |seven |twelve )?',
  '共有'),
 (r'^The (human |mammalian |adult )?(eye|ear|skin|lung|heart|brain|skeleton|pancreas|thyroid gland|adrenal gland)',
  '人类的'),
 (r'^By the end of this section, you will be able to:', '学完本节后，你将能够：'),
 (r'^By the end of this chapter, you will be able to:', '学完本章后，你将能够：'),
 (r'^Which of the following is not (.+?)\?', r'以下哪项不是\1？'),
 (r'^Which of the following is (.+?)\?', r'以下哪项\1？'),
 (r'^Which of the following (.+?)\?', r'以下哪项\1？'),
 (r'^What is the (.+?)\?', r'\1是什么？'),
 (r'^What are the (.+?)\?', r'\1有哪些？'),
 (r'^Why is (.+?)\?', r'为什么\1？'),
 (r'^How does (.+?)\?', r'\1如何？'),
]

def apply_sentence(s):
    import re
    for pat, rep in SENTENCE:
        if re.search(pat, s, re.I):
            ns = re.sub(pat, rep, s, count=1, flags=re.I)
            if ns != s:
                return ns
    return s

# 中文虚词与语序清洗（在分词翻译后应用）
POST = [
 # 英文残留高频词修正
 (r'\bsense\b', '感觉'), (r'\bsenses\b', '感觉'),
 (r'\bhearing\b', '听觉'), (r'\bsmell\b', '嗅觉'),
 (r'\btaste\b', '味觉'), (r'\btastes\b', '味觉'),
 (r'\bpain\b', '痛觉'), (r'\btouch\b', '触觉'),
 (r'\bprocess\b', '过程'), (r'\bprocesses\b', '过程'),
 (r'\bfunction\b', '功能'), (r'\bfunctions\b', '功能'),
 (r'\bstructure\b', '结构'), (r'\bstructures\b', '结构'),
 (r'\bresponse\b', '反应'), (r'\bresponses\b', '反应'),
 (r'\bstimulus\b', '刺激'), (r'\bstimuli\b', '刺激'),
 (r'\bsignal\b', '信号'), (r'\bsignals\b', '信号'),
 (r'\bcell\b', '细胞'), (r'\bcells\b', '细胞'),
 (r'\btissue\b', '组织'), (r'\btissues\b', '组织'),
 (r'\borgan\b', '器官'), (r'\borgans\b', '器官'),
 (r'\bsystem\b', '系统'), (r'\bsystems\b', '系统'),
 (r'\bblood\b', '血液'), (r'\bwater\b', '水'),
 (r'\bair\b', '空气'), (r'\boxygen\b', '氧气'),
 (r'\bpressure\b', '压力'), (r'\bvolume\b', '容积'),
 (r'\blevel\b', '水平'), (r'\blevels\b', '水平'),
 (r'\bweight\b', '重量'), (r'\bweights\b', '重量'),
 (r'\bstep\b', '步骤'), (r'\bweight\b', '重量'),
 (r'\blight\b', '光'), (r'\bsound\b', '声音'),
 (r'\bwave\b', '波'), (r'\bwaves\b', '波'),
 (r'\bgrowth\b', '生长'), (r'\bcontraction\b', '收缩'),
 (r'\bactin\b', '肌动蛋白'), (r'\bmyosin\b', '肌球蛋白'),
 (r'\bsomatosensation\b', '躯体感觉'),
 (r'\btransduction\b', '转导'), (r'\bperception\b', '知觉'),
 (r'\breception\b', '感受'), (r'\bencoding\b', '编码'),
 (r'\btransmission\b', '传递'),
 (r'\bglucose\b', '葡萄糖'), (r'\bhormone\b', '激素'), (r'\bhormones\b', '激素'),
 (r'\breceptor\b', '受体'), (r'\breceptors\b', '受体'),
 (r'\bneuron\b', '神经元'), (r'\bneurons\b', '神经元'),
 (r'\bbone\b', '骨'), (r'\bbones\b', '骨'),
 (r'\bmuscle\b', '肌肉'), (r'\bmuscles\b', '肌肉'),
 (r'\bjoint\b', '关节'), (r'\bjoints\b', '关节'),
 (r'\blung\b', '肺'), (r'\blungs\b', '肺'),
 (r'\brelease\b', '释放'), (r'\bbinding\b', '结合'),
 (r'\bactivation\b', '激活'), (r'\bregulation\b', '调节'),
 (r'\bproduction\b', '生成'), (r'\bsecretion\b', '分泌'),
 (r'\bconcentration\b', '浓度'), (r'\bconcentrations\b', '浓度'),
 (r'\bmembrane\b', '膜'), (r'\bmembranes\b', '膜'),
 # 中文重复与虚词修正
 (r'是否是否','是否'), (r'是否是','是'), (r'是否不','不'),
 (r'如何许多','多少'), (r'如何多','有多少'), (r'如何远','有多远'),
 (r'如何大','有多大'), (r'如何长','有多长'), (r'如何我们','我们如何'),
 (r'至测量','以测量'), (r'至计算','以计算'), (r'至确定','以确定'),
 (r'至解释','以解释'), (r'至观察','以观察'), (r'至发现','以发现'),
 (r'至测试','以检验'), (r'至获得','以获得'), (r'至保持','以保持'),
 (r'至使','以使'), (r'至产生','以产生'), (r'至传递','以传递'),
 (r'至 provoke','以引发'),
 (r'被使用至','被用于'), (r'需要至','需要'), (r'能够至','能够'),
 (r'使用至','用于'), (r'导致至','导致'), (r'相似至','类似于'),
 (r'相关至','与……相关'), (r'贡献至','有助于'),
 (r'于在','在'), (r'于与','与'), (r'在在','在'), (r'与与','与'),
 (r'是是','是'), (r'为为','为'), (r'至至','至'), (r'由由','由'),
 (r'的的','的'), (r'于于','于'), (r'和和','和'),
 (r'是位于','位于'), (r'是由','由'), (r'是可见于','可见于'),
 (r'的该','的'), (r'一另一','另一个'), (r'一相同','相同'),
 (r'大约约','约'), (r'是约','约为'),
 (r'作为 一(?!\s*[个种名项])','作为一个'),
 (r'被 称为','称为'), (r'被 激活','被激活'), (r'被 释放','被释放'),
 (r'被 使用','被使用'), (r'被 发现','被发现'), (r'被 运输','被运输'),
 (r'被 分泌','被分泌'), (r'被 吸收','被吸收'), (r'被 过滤','被过滤'),
 (r'是 由', '由'), (r'是 在', '在'), (r'是 与', '与'),
 (r'在……中 的', '中的'),
 (r'([一-鿿]) ([，。；：！？])', r'\1\2'),
 (r'（\s+', '（'), (r'\s+）', '）'),
 (r'  +', ' '),
 (r'([，。；：、！？）])\1+', r'\1'),
]

def polish(z):
    import re
    for pat, rep in POST:
        z = re.sub(pat, rep, z)
    z = z.replace(',', '，').replace(';', '；')
    z = re.sub(r'(?<=[\u4e00-\u9fff])\.(?=\s|$)', '。', z)
    z = re.sub(r'(?<=[\u4e00-\u9fff])\?', '？', z)
    z = re.sub(r'(?<=[\u4e00-\u9fff])\!', '！', z)
    z = re.sub(r'(?<=[\u4e00-\u9fff]):(?=\s|$)', '：', z)
    return z
