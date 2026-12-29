# -*- coding: utf-8 -*-
"""D36-170: second pass over translated blocks to remove residual English and repair wording."""
import json, os, re, sys, html
sys.path.insert(0, 'tools/translations')
import d36_170_titles as T
import d36_170_terms as G
import d36_170_core as CORE
import d36_170_engine as eng

BOOK = 'clinical-nursing-skills'
PDIR = f'data/books/{BOOK}/pages'
TDIR = f'data/translations/{BOOK}'

# Exact phrase map (longest first), covering clause connectors and nursing phrasing
PH = {
 'by the end of this section, you will be able to': '学完本节后，你将能够：',
 'in addition to': '除……之外', 'in addition': '此外', 'for example': '例如',
 'for instance': '例如', 'such as': '例如', 'in general': '一般地',
 'in this section': '在本节中', 'in this chapter': '在本章中',
 'however': '然而', 'therefore': '因此', 'thus': '因此', 'additionally': '此外',
 'moreover': '此外', 'furthermore': '此外', 'similarly': '类似地', 'finally': '最后',
 'note that': '注意，', 'recall that': '回顾，', 'according to': '根据',
 'based on': '基于', 'in order to': '为了', 'prior to': '在……之前',
 'as a result of': '由于', 'due to': '由于', 'with regard to': '关于',
 'in terms of': '就……而言', 'is defined as': '定义为', 'are defined as': '定义为',
 'is known as': '称为', 'are known as': '称为', 'refers to': '是指',
 'is used to': '用于', 'are used to': '用于', 'is responsible for': '负责',
 'are responsible for': '负责', 'is required to': '必须', 'are required to': '必须',
 'should be': '应当', 'must be': '必须', 'may be': '可以是', 'will be': '将是',
 'it is important to': '重要的是', 'it is important that': '重要的是',
 'it is critical to': '至关重要', 'it is essential to': '必不可少的是',
 'the nurse should': '护士应当', 'the nurse must': '护士必须', 'the nurse may': '护士可以',
 'the nurse will': '护士将', 'the nurse is': '护士是', 'the nurse': '护士',
 'nurses should': '护士应当', 'nurses must': '护士必须', 'nurses': '护士',
 'the patient’s': '患者的', "the patient's": '患者的', 'the patient': '患者',
 'patients’': '患者的', "patients'": '患者的', 'patients': '患者',
 'the provider’s': '医疗提供者的', "the provider's": '医疗提供者的',
 'the provider': '医疗提供者', 'health care provider': '医疗提供者',
 'healthcare provider': '医疗提供者', 'primary care provider': '初级保健提供者',
 'in the event of': '若发生', 'in the absence of': '在缺乏……的情况下',
 'regardless of': '无论', 'instead of': '而非', 'as well as': '以及',
 'along with': '连同', 'at least': '至少', 'at a time': '一次',
 'one or more': '一个或多个', 'a variety of': '多种', 'a number of': '若干',
 'in compliance with': '遵循', 'in accordance with': '依照',
 'under the supervision of': '在……监督下', 'with the exception of': '除……之外',
 'on the basis of': '基于', 'in conjunction with': '结合',
 'in addition': '此外', 'refer back to': '回顾', 'refer to': '参见',
 'see chapter': '参见第', 'as needed': '按需', 'as ordered': '按医嘱',
 'per institutional policy': '按机构规定', 'according to the': '根据',
 'link to learning': '拓展学习', 'real rn stories': '真实注册护士故事',
 'patient conversations': '患者对话', 'life-stage context': '生命阶段背景',
 'cultural context': '文化语境', 'clinical judgment measurement model': '临床判断测量模型',
 'clinical safety and procedures (qsen)': '临床安全与程序（QSEN）',
 'unfolding case study': '逐步展开的案例研究', 'take action': '采取行动',
 'recognize cues': '识别线索', 'analyze cues': '分析线索',
 'generate solutions': '生成方案', 'form a hypothesis': '提出假设',
 'evaluate outcomes': '评价结局', 'qs en competency': 'QSEN 能力',
}
for k, v in G.TERMS.items():
    if ' ' in k:
        PH.setdefault(k, v[0] if isinstance(v, tuple) else v)
for k, v in eng.PHRASE.items():
    if ' ' in k and v:
        PH.setdefault(k, v)

WORDS = {}
for src in (CORE.WORDS, CORE.FUNC, CORE.EXTRA, CORE.MORE, eng.TERM, eng.PHRASE):
    for k, v in src.items():
        if ' ' not in k and not re.search(r'[A-Za-z]{5,}', str(v)):
            WORDS.setdefault(k.lower(), v)
for k, v in G.TERMS.items():
    if ' ' not in k:
        WORDS[k.lower()] = v[0] if isinstance(v, tuple) else v
# second-pass general verbs/nouns
WORDS.update({
 'that': '', 'which': '', 'who': '', 'whom': '', 'whose': '', 'being': '',
 'does': '', 'doesn': '', 'didn': '', 'isn': '', 'aren': '', 'wasn': '', 'weren': '',
 'cannot': '无法', 'can’t': '无法', "can't": '无法', 'don’t': '不', "don't": '不',
 'doesn’t': '不', "doesn't": '不', 'didn’t': '不', "didn't": '不',
 'isn’t': '不是', "isn't": '不是', 'aren’t': '不是', "aren't": '不是',
 'stimulates': '刺激', 'stimulate': '刺激', 'follows': '跟随', 'losses': '丢失',
 'headaches': '头痛', 'irritability': '易激惹', 'presents': '呈现', 'determines': '确定',
 'presence': '存在', 'earlier': '更早', 'indications': '指征', 'father': '父亲',
 'cancer': '癌症', 'currently': '目前', 'furosemide': '呋塞米', 'gland': '腺体',
 'ranges': '范围', 'defines': '定义', 'definition': '定义', 'performance': '表现',
 'loop': '袢', 'hydrogen': '氢', 'abnormalities': '异常', 'hard': '硬',
 'dangerous': '危险', 'association': '关联', 'tubule': '肾小管', 'named': '命名',
 'poverty': '贫困', 'exposed': '暴露', 'admission': '入院', 'orthostatic': '体位性',
 'upon': '在……时', 'please': '请', 'little': '少量', 'monitored': '监测',
 'dairy': '乳制品', 'indwelling': '留置', 'assisting': '协助', 'done': '完成',
 'vary': '变化', 'activities': '活动', 'options': '选项', 'effectiveness': '有效性',
 'rates': '速率', 'hospitalized': '住院', 'vegetables': '蔬菜', 'seeds': '种子',
 'floor': '地面', 'esteem': '自尊', 'evaluating': '评价', 'direct': '直接',
 'gathered': '采集', 'names': '姓名', 'gives': '给予', 'opportunity': '机会',
 'institute': '机构', 'struggle': '挣扎', 'strategies': '策略', 'realize': '意识到',
 'blue': '青紫', 'pill': '药片', 'said': '说', 'females': '女性', 'males': '男性',
 'auditory': '听觉', 'demeanor': '举止', 'events': '事件', 'violent': '暴力的',
 'despite': '尽管', 'memories': '记忆', 'beer': '啤酒', 'teens': '青少年',
 'heroin': '海洛因', 'money': '金钱', 'sane': '神志清醒', 'incident': '事件',
 'signals': '信号', 'diagnostic': '诊断性', 'toilet': '厕所', 'fast': '禁食',
 'advanced': '高级', 'alveoli': '肺泡', 'breaths': '呼吸', 'enters': '进入',
 'saturation': '饱和度', 'reflects': '反映', 'reflect': '反映', 'affects': '影响',
 'affect': '影响', 'require': '需要', 'requires': '需要', 'provides': '提供',
 'provide': '提供', 'includes': '包括', 'including': '包括', 'causing': '引起',
 'caused': '引起', 'leads': '导致', 'lead': '导致', 'resulting': '导致',
 'results': '结果', 'result': '结果', 'suggests': '提示', 'indicates': '提示',
 'occurs': '发生', 'occur': '发生', 'increased': '增加', 'decreased': '减少',
 'higher': '较高', 'lower': '较低', 'greater': '较大', 'smaller': '较小',
 'normal': '正常', 'abnormal': '异常', 'significant': '显著', 'common': '常见',
 'severe': '严重', 'mild': '轻度', 'acute': '急性', 'chronic': '慢性',
 'various': '各种', 'several': '若干', 'multiple': '多种', 'different': '不同',
 'similar': '相似', 'specific': '特定', 'particular': '特定', 'certain': '某些',
 'part': '部分', 'whole': '整体', 'type': '类型', 'types': '类型', 'form': '形式',
 'forms': '形式', 'level': '水平', 'levels': '水平', 'amount': '量',
 'amounts': '量', 'number': '数量', 'rate': '速率', 'rates': '速率',
 'ratio': '比值', 'measure': '测量', 'measurement': '测量', 'value': '值',
 'values': '值', 'range': '范围', 'ranges': '范围', 'limit': '限制',
 'limits': '限制', 'site': '部位', 'area': '区域', 'areas': '区域',
 'space': '间隙', 'spaces': '间隙', 'side': '侧', 'sides': '侧',
 'within': '在……内', 'outside': '在……外', 'inside': '在……内',
 'through': '通过', 'throughout': '贯穿', 'between': '在……之间', 'among': '在……之间',
 'across': '横跨', 'along': '沿', 'against': '对抗', 'toward': '朝向',
 'towards': '朝向', 'around': '周围', 'about': '关于', 'above': '高于',
 'below': '低于', 'under': '低于', 'over': '超过', 'beyond': '超出',
 'during': '在……期间', 'before': '在……之前', 'after': '在……之后',
 'since': '自……以来', 'until': '直到', 'while': '而', 'when': '当',
 'where': '在……处', 'whereas': '而', 'although': '尽管', 'though': '尽管',
 'because': '因为', 'if': '如果', 'unless': '除非', 'whether': '是否',
 'also': '也', 'too': '也', 'either': '任一', 'neither': '两者均不',
 'both': '两者', 'each': '每', 'every': '每', 'all': '全部',
 'some': '一些', 'any': '任何', 'no': '无', 'none': '无', 'not': '不',
 'more': '更多', 'most': '最多', 'less': '较少', 'least': '最少',
 'much': '大量', 'many': '许多', 'few': '少量', 'little': '少量',
 'very': '很', 'extremely': '极其', 'particularly': '尤其', 'especially': '尤其',
 'often': '经常', 'frequently': '频繁', 'usually': '通常', 'typically': '通常',
 'always': '始终', 'never': '从不', 'sometimes': '有时', 'rarely': '罕见',
 'still': '仍然', 'already': '已经', 'yet': '然而', 'again': '再次',
 'only': '仅', 'just': '仅仅', 'even': '甚至', 'simply': '仅仅',
 'quickly': '迅速', 'rapidly': '迅速', 'slowly': '缓慢', 'gradually': '逐渐',
 'easily': '容易', 'closely': '密切', 'carefully': '仔细', 'accurately': '准确',
 'directly': '直接', 'immediately': '立即', 'promptly': '及时', 'fully': '完全',
 'commonly': '通常', 'generally': '一般', 'specifically': '具体', 'mainly': '主要',
 'primarily': '主要', 'mostly': '主要', 'especially': '尤其',
})
KEEP = {k.lower() for k in CORE.KEEP}
KEEP.update({'qsen', 'openstax', 'richard', 'baker', 'terry', 'rice', 'cauti', 'raas',
             'flickr', 'wikimedia', 'pubmed', 'statpearls', 'ncbi', 'nih', 'cdc',
             'who', 'fda', 'hipaa', 'abg', 'vbg', 'icf', 'ecf', 'fvd', 'fve', 'siadh',
             'adh', 'ivf', 'ivfs', 'sud', 'cfi', 'uti', 'iuc', 'pvd', 'pvr', 'aed',
             'acls', 'cpr', 'bls', 'bpm', 'meq', 'mmhg', 'ml', 'mg', 'mcg', 'kg', 'l',
             'nacl', 'kcl', 'na', 'k', 'ca', 'mg', 'cl', 'o2', 'co2', 'ph', 's3', 's1', 's2'})
PH_KEYS = sorted({k for k in PH if k and re.search(r'[A-Za-z]', k)}, key=len, reverse=True)
PH_RE = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in PH_KEYS) + r')(?![A-Za-z])')
W_KEYS = sorted({k for k in WORDS if k and re.search(r'[A-Za-z]', k)}, key=len, reverse=True)
W_RE = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in W_KEYS) + r')(?![A-Za-z])')

def zhify(text):
    s = PH_RE.sub(lambda m: PH.get(m.group(1).lower()) or m.group(1), text)
    s = W_RE.sub(lambda m: WORDS.get(m.group(1).lower()) or m.group(1), s)
    s = PH_RE.sub(lambda m: PH.get(m.group(1).lower()) or m.group(1), s)
    s = re.sub(r'([\u4e00-\u9fff])\s+([\u4e00-\u9fff])', r'\1\2', s)
    s = re.sub(r'([，。；：、])\s+', r'\1', s)
    s = re.sub(r'：:+', '：', s)
    s = re.sub(r'\s+([,.;:!?])', r'\1', s)
    s = re.sub(r'\s{2,}', ' ', s)
    for ch in '的是与在为了':
        s = re.sub(ch + r'{2,}', ch, s)
    return s.strip()

def polish_block(zh, en):
    # Remove duplicated chapter number in rex title spans
    if 'data-rex-keep="true"' in en:
        m = re.search(r'<span class="os-number">([\d.]+)</span>', en)
        if m:
            num = m.group(1)
            zh = re.sub(r'(<span[^>]*\bos-text\b[^>]*>)' + re.escape(num) + r'\s*', r'\1', zh, count=1)
    # Strip leading English articles stranded before Chinese
    for attr in ('data-alt', 'alt', 'aria-label'):
        def fix_attr(m):
            val = html.unescape(m.group(2))
            if not re.search(r'[A-Za-z]{3,}', val) or val.startswith(('http://', 'https://')):
                return m.group(0)
            if val.startswith('Click to enlarge image of '):
                return m.group(1) + html.escape('点击放大：' + zhify(val[len('Click to enlarge image of '):]), quote=True) + '"'
            if val.startswith('View '):
                mm = re.fullmatch(r'View (Figure|Table)\s*([\d.]+)', val)
                if mm:
                    return m.group(1) + html.escape('查看' + ('图 ' if mm.group(1) == 'Figure' else '表 ') + mm.group(2), quote=True) + '"'
                return m.group(1) + html.escape('查看' + zhify(val[5:]), quote=True) + '"'
            if val.startswith('Go to '):
                rest = val[6:]
                if rest.startswith(('http://', 'https://')):
                    return m.group(1) + html.escape('转至 ' + rest, quote=True) + '"'
                return m.group(1) + html.escape('转至' + zhify(rest), quote=True) + '"'
            return m.group(1) + html.escape(zhify(val), quote=True) + '"'
        zh = re.sub(r'(\b' + attr + r'=")([^"]*)"', fix_attr, zh)
    out = []
    for seg in re.split(r'(<[^>]+>)', zh):
        if seg.startswith('<') or not re.search(r'[A-Za-z]{3,}', seg):
            out.append(seg)
        else:
            out.append(zhify(seg))
    return ''.join(out)

def clean(h):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h))).strip()

def main():
    total = 0
    for slug in T.TITLES:
        pp = f'{PDIR}/{slug}.json'
        tp = f'{TDIR}/{slug}.json'
        page = json.load(open(pp, encoding='utf-8'))
        tr = json.load(open(tp, encoding='utf-8'))
        for b in page['blocks']:
            zh = polish_block(tr['blocks'][b['id']], b['en'])
            zh = zh.replace('=""', '="\x00"').replace('""', '”').replace('="\x00"', '=""')
            tr['blocks'][b['id']] = zh
            b['zh'] = zh
            b['text_zh'] = clean(zh)
        json.dump(page, open(pp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        json.dump(tr, open(tp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        total += len(page['blocks'])
    print('POLISHED', total, 'blocks')

if __name__ == '__main__':
    main()
