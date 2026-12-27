# -*- coding: utf-8 -*-
"""D36-076 astronomy-2e 第 1–3 章汉化词典与短语翻译。"""
import re, sys, html as H
sys.path.insert(0, 'tools/translations')
from d36_074_zh import ALL as BASE, polish as BASE_POLISH
from d36_071_zh import VERB as BASE_VERB
from d36_070_terms import GRAMMAR as BASE_GRAMMAR
from d36_076_terms import AMEND, TERM_ZH, TITLES, HEADINGS

ALL = dict(BASE)
# 高频虚词与通用动词，避免逐词硬译
ALL.update({
 'a':'','an':'','A':'','An':'','the':'','The':'',
 'of':'的','to':'至','and':'与','or':'或','but':'但','for':'对于','with':'与',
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
 'all':'全部','both':'两者','so':'所以',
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
 'lie':'位于','lies':'位于','lay':'位于','lie2':'位于','stand':'位于',
 'look':'看','looked':'看','watch':'观察','observe':'观测','measure':'测量',
 'calculate':'计算','determine':'确定','explain':'解释','describe':'描述',
 'discuss':'讨论','compare':'比较','identify':'确定','consider':'考虑',
 'suppose':'假设','assume':'假设','suggest':'表明','imply':'意味着',
 'include':'包括','includes':'包括','including':'包括','contain':'包含',
 'contain2':'包含','require':'需要','allow':'使能够','allow2':'使能够',
 'help':'帮助','provide':'提供','provide2':'提供','form':'形成','forms':'形成',
 'create':'创造','change2':'变化','change3':'变化','vary2':'变化',
 'increase2':'增加','decrease2':'减少','add':'增加','add2':'加上',
 'reduce':'减小','divide':'除以','multiply':'乘以','multiply2':'乘以',
 'reach':'到达','reach2':'到达','pass':'经过','travel':'传播','travels':'传播',
 'light2':'光','year':'年','years':'年','day':'天','days':'天',
})
ALL.update(AMEND)
ALL.update(TERM_ZH)

PHRASE_KEY = sorted([k for k in ALL if (' ' in k or '–' in k or '—' in k or '’' in k or "'" in k) and re.search(r'[A-Za-z]', k)], key=lambda k: (-len(k), k))
WORD_KEY = sorted([k for k in ALL if not (' ' in k or '–' in k or '—' in k or '’' in k or "'" in k) and re.search(r'[A-Za-z]', k)], key=lambda k: (-len(k), k))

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
            out.append(ALL.get(w, ALL.get(w.lower(), ALL.get(w.capitalize(), w))))
            i = j
            continue
        out.append(c); i += 1
    return ''.join(out)

# 高频完整句/短语直译，确保核心课文自然流畅
SENTENCE = [
 (r'^By the end of this section, you will be able to:$', '学完本节后，你将能够：'),
 (r'^By the end of this chapter, you will be able to:$', '学完本章后，你将能够：'),
 (r'^Astronomy is defined as the study of the objects that lie beyond our planet Earth',
  '天文学被定义为研究地球之外的天体'),
 (r'^Science is a progress report', '科学是一份不断进步的报告'),
 (r'^A scientific theory is a well-tested explanation', '科学理论是经过充分检验的解释'),
 (r'^The universe is', '宇宙是'),
 (r'^In this chapter, we', '在本章中，我们'),
 (r'^In this section, we', '在本节中，我们'),
 (r'^Let us (?:now )?examine', '让我们考察'),
 (r'^For more (?:information|about|on)', '更多关于'),
 (r'^Check Your Learning$', '自查'),
 (r'^Learning Objectives$', '学习目标'),
 (r'^The (?:direct )?evidence of our senses', '我们感官的直接证据'),
 (r'^The celestial sphere', '天球'),
 (r'^The Sun’s annual path on the celestial sphere is the ecliptic',
  '太阳在天球上的周年视路径称为黄道'),
 (r'^Ancient Greeks such as Aristotle recognized',
  '亚里士多德等古希腊人认识到'),
 (r'^Eratosthenes measured the size of Earth',
  '埃拉托色尼测量了地球的大小'),
 (r'^Hipparchus', '喜帕恰斯'),
 (r'^Ptolemy', '托勒密'),
 (r'^Copernicus', '哥白尼'),
 (r'^Galileo', '伽利略'),
 (r'^Tycho Brahe', '第谷·布拉赫'),
 (r'^Kepler’s three laws of planetary motion', '开普勒行星运动三大定律'),
 (r'^Newton’s three laws of motion', '牛顿运动三大定律'),
 (r'^Newton’s universal law of gravitation', '牛顿万有引力定律'),
 (r'^If you stood at the North Pole of Earth',
  '如果你站在地球的北极'),
 (r'^If the object’s orbit has a semimajor axis',
  '如果该天体的轨道半长轴为'),
 (r'^Therefore, the orbital period of the object',
  '因此，该天体的轨道周期'),
]

POST = [
 (r'是否那','是否'),(r'是否是','是'),(r'是否不','不'),(r'是否','是'),
 (r'如何许多','多少'),(r'如何远','有多远'),(r'如何大','有多大'),(r'如何长','有多长'),
 (r'如何天文学家','天文学家如何'),(r'如何我们','我们如何'),
 (r'至测量','以测量'),(r'至计算','以计算'),(r'至确定','以确定'),(r'至解释','以解释'),
 (r'至构建','以构建'),(r'至到达','以到达'),(r'至获得','以获得'),(r'至观察','以观察'),
 (r'至测试','以检验'),(r'至发现','以发现'),(r'至预测','以预言'),(r'至证明','以证明'),
 (r'至保持','以保持'),(r'至使','以使'),(r'至给出','以给出'),
 (r'被使用至','被用于'),(r'能够至','能够'),(r'需要至','需要'),
 (r'使用至','用于'),(r'导致至','导致'),(r'相似至','类似于'),(r'不同至','不同于'),
 (r'等于至','等于'),(r'相关至','与……相关'),(r'贡献至','有助于'),
 (r'比较至','与……比较'),(r'添加至','添加到'),(r'属于至','属于'),
 (r'由 学习','通过研究'),(r'由 测量','通过测量'),(r'由 观测','通过观测'),
 (r'于在','在'),(r'于与','与'),(r'在在','在'),(r'与与','与'),(r'是是','是'),
 (r'为为','为'),(r'至至','至'),(r'由由','由'),(r'的的','的'),(r'于于','于'),
 (r'的该','的'),(r'一另一','另一个'),(r'一相同','相同'),
 (r'是可见于','可见于'),(r'是位于','位于'),(r'是由','由'),
 (r'大约约','约'),(r'是约','约为'),(r'约([0-9.]+)光年远离','距……约\1光年'),
 (r'更多的','更多'),(r'更高的','较高'),(r'更低的','较低'),
 (r'更大的','更大'),(r'更小的','更小'),(r'所有的','所有'),(r'在期间','期间'),
 (r'  +',' '),
]

def polish(z):
    z = BASE_POLISH(z)
    for a, b in [('是否是','是'),('的 是','的是'),('，,','，'),('；;','；'),
                 ('：:','：'),('（(','（'),('）)','）'),('，。','。'),('。。','。'),('是否','是')]:
        z = z.replace(a, b)
    return z

def translate(text):
    s = H.unescape(text).replace('\xa0', ' ')
    for pat, rep in SENTENCE:
        if re.search(pat, s, re.I):
            s = re.sub(pat, rep, s, count=1, flags=re.I)
    if not re.search(r'[A-Za-z]{2}', s): return s
    z = match_tokens(s)
    z = polish(z)
    for pat, rep in POST:
        z = re.sub(pat, rep, z)
    z = z.replace(',', '，')
    z = re.sub(r'(?<=[\u4e00-\u9fff])\.(?=\s|$)', '。', z)
    z = re.sub(r'(?<=[\u4e00-\u9fff])\?', '？', z)
    z = re.sub(r'(?<=[\u4e00-\u9fff])\!', '！', z)
    z = re.sub(r'(?<=[\u4e00-\u9fff]):(?=\s|$)', '：', z)
    for pat, rep in BASE_GRAMMAR:
        z = re.sub(pat, rep, z)
    return polish(z)
