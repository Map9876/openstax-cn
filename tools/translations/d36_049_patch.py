# -*- coding: utf-8 -*-
"""D36-049 精准译文覆盖：高频段落、复习题、关键术语定义与图注"""
import re, json, sys, html as htmllib
sys.path.insert(0, 'tools/translations')
from d36_049_core import (BOOK, TITLES, HEADINGS, FIG_TITLES, clean, cite_aria,
                          html_para, html_ul, fig_localize, load, setup, put, finish,
                          inline_tokens, inline_fill)
from d36_049_terms import TERM_ZH
from d36_049_zh import translate

# 通用句法替换（在逐词翻译前执行，改善中文语序）
PATTERNS = [
 (r'Which of the following is not important in preventing backflow of blood\?',
  '以下哪项对防止血液反流不重要？'),
 (r'Relate heart rate to cardiac output', '说明心率与心输出量的关系'),
 (r'Describe the effect of exercise on heart rate', '描述运动对心率的影响'),
 (r'Identify cardiovascular centers and cardiac reflexes that regulate heart function', '指出调节心脏功能的心血管中枢与心血管反射'),
 (r'Describe factors affecting heart rate', '描述影响心率的因素'),
 (r'Distinguish between positive and negative (?:inotropic )?factors(?: that affect (?:heart|cardiac) contractility)?', '区分影响心肌收缩性的正性肌力因素与负性肌力因素'),
 (r'(?:Outline|Summarize) factors? affecting stroke volume and cardiac output', '概述影响每搏输出量与心输出量的因素'),
 (r'Describe the (?:heart’s|cardiac) response to (?:variations in )?blood flow and pressure', '描述心脏对血流与压力变化的应答'),
 (r'Describe the structure and function of the lymphatic tissue', '描述淋巴组织（淋巴液、淋巴管、淋巴导管与器官）的结构与功能'),
 (r'Explain the role of the lymphatic system in the immune response', '解释淋巴系统在免疫应答中的作用'),
 (r'Compare and contrast the three tunics that make up the walls of most blood vessels', '比较构成大多数血管壁的三层膜'),
 (r'(?:Describe|Discuss) the structure and function of the primary and secondary lymphatic organs', '描述中枢与外周淋巴器官的结构与功能'),
 (r'(?:Describe|Discuss) the cells of the immune system, how they function', '描述免疫系统的细胞及其功能'),
 (r'(?:List|Identify) the structures that make up the respiratory system', '列出构成呼吸系统的结构'),
 (r'Compare and contrast the functions of upper respiratory tract with the lower respiratory tract', '比较上呼吸道与下呼吸道的功能'),
 (r'(?:Describe|Explain) how the respiratory system processes oxygen and CO2', '描述呼吸系统如何处理氧气与二氧化碳'),
 (r'Cardiac output \(CO\) is a measurement of the amount of blood pumped by each ventricle in one minute\.',
  '心输出量（CO）是每个心室在一分钟内泵出血量的度量。'),
 (r'To calculate this value, multiply stroke volume \(SV\), the amount of blood pumped by each ventricle, by heart rate \(HR\), in contractions per minute \(or beats per minute, bpm\)\.',
  '计算时将每搏输出量（SV，即每个心室每次泵出的血量）乘以心率（HR，即每分钟收缩次数，或每分钟搏动次数，bpm）。'),
 (r'(CO = HR × SV)', r'\1'),
 (r'SV is normally measured using an echocardiogram to record EDV and ESV, and calculating the difference: SV = EDV – ESV\.',
  '通常用超声心动图记录舒张末期容积（EDV）与收缩末期容积（ESV），再计算差值：SV = EDV – ESV。'),
 (r'The autorhythmicity inherent in cardiac cells keeps the heart beating at a regular pace; however, the heart is regulated by and responds to outside influences as well\.',
  '心肌细胞固有的自律性使心脏以规律节律搏动；然而心脏也受外界因素影响并作出反应。'),
 (r'Neural and endocrine controls are vital to the regulation of cardiac function\.',
  '神经与内分泌调控对心脏功能的调节至关重要。'),
 (r'In addition, the heart is sensitive to a number of factors, including\.',
  '此外，心脏对多种因素敏感，包括：'),
 (r'By the end of this section, you will be able to:', '学完本节后，你将能够：'),
 (r'After studying this chapter, you will be able to:', '学完本章后，你将能够：'),
 (r'Which of the following is unique to cardiac muscle cells\?',
  '以下哪项为心肌细胞所特有？'),
 (r'Which of the following lists the valves in the order through which the blood flows from the vena cava through the heart\?',
  '以下哪项按血液自腔静脉流经心脏的顺序列出了各瓣膜？'),
 (r'Which of the following is (.+?)\?', r'以下哪项\1？'),
 (r'Which of the following (.+?)\?', r'以下哪项\1？'),
 (r'Which (.+?) is (.+?)\?', r'哪一\1\2？'),
 (r'Which (.+?) does (.+?)\?', r'哪一\1\2？'),
 (r'Which (.+?) are (.+?)\?', r'哪些\1\2？'),
 (r'Which (.+?) would (.+?)\?', r'哪一\1会\2？'),
 (r'Which (.+?) can (.+?)\?', r'哪一\1可\2？'),
 (r'Which (.+?) has (.+?)\?', r'哪一\1具有\2？'),
 (r'Which (.+?) consists of (.+?)\?', r'哪一\1由\2组成？'),
 (r'Which (.+?) results in (.+?)\?', r'哪一\1导致\2？'),
 (r'Which (.+?) is responsible for (.+?)\?', r'哪一\1负责\2？'),
 (r'Which (.+?) is the (.+?)\?', r'哪一\1是\2？'),
 (r'Which (.+?) separates (.+?) from (.+?)\?', r'哪一\1将\2与\3分开？'),
 (r'Which (.+?) corresponds to (.+?)\?', r'哪一\1对应\2？'),
 (r'Which (.+?) is typically used to refer (.+?)\?', r'通常用哪一\1指代\2？'),
 (r'The (\w+) layer secretes chemicals that help to regulate ionic environments and strength of contraction and serve as powerful vasoconstrictors\.',
  r'\1层分泌化学物质，有助于调节离子环境与收缩强度，并作为强效血管收缩剂。'),
 (r'The myocardium would be the thickest in the (.+?)\.', r'\1的心肌最厚。'),
 (r'The influx of which ion accounts for the (.+?)\?', r'哪种离子内流导致\1？'),
 (r'In which septum is it normal to find openings in the adult\?', '成人期哪个隔中通常可见开口？'),
 (r'What is the (.+?)\?', r'\1是什么？'),
 (r'What are the (.+?)\?', r'\1有哪些？'),
 (r'Why is (.+?)\?', r'为什么\1？'),
 (r'How does (.+?)\?', r'\1如何？'),
 (r'Where is (.+?)\?', r'\1位于何处？'),
 (r'When (.+?), (.+?)\.', r'当\1时，\2。'),
 (r'If (.+?), (.+?)\.', r'若\1，则\2。'),
 (r'Although (.+?), (.+?)\.', r'尽管\1，\2。'),
 (r'Because (.+?), (.+?)\.', r'由于\1，\2。'),
 (r'(\w+) is known as (.+?)\.', r'\1称为\2。'),
 (r'(\w+) is called (.+?)\.', r'\1称为\2。'),
 (r'(\w+) is defined as (.+?)\.', r'\1定义为\2。'),

 (r'is the (.+?) that (.+?)\.', r'是\1，其\2。'),
 (r'are the (.+?) that (.+?)\.', r'是\1，其\2。'),
 (r'is (.+?) located (.+?)\.', r'是位于\1的\2。'),
 (r'is (.+?) found (.+?)\.', r'是见于\1的\2。'),
 (r'is responsible for (.+?)\.', r'负责\1。'),
 (r'is caused by (.+?)\.', r'由\1引起。'),
 (r'are caused by (.+?)\.', r'由\1引起。'),
 (r'consists of (.+?)\.', r'由\1组成。'),
 (r'is composed of (.+?)\.', r'由\1组成。'),
 (r'results in (.+?)\.', r'导致\1。'),
 (r'leads to (.+?)\.', r'导致\1。'),
 (r'is produced by (.+?)\.', r'由\1产生。'),
 (r'is released by (.+?)\.', r'由\1释放。'),
 (r'is secreted by (.+?)\.', r'由\1分泌。'),
 (r'binds to (.+?)\.', r'与\1结合。'),
 (r'occurs in (.+?)\.', r'发生于\1。'),
 (r'occurs when (.+?)\.', r'当\1时发生。'),
 (r'flows from (.+?) to (.+?)\.', r'自\1流向\2。'),
 (r'flows into (.+?)\.', r'流入\1。'),
 (r'drains (.+?) from (.+?)\.', r'引流\2的\1。'),
 (r'supplies blood to (.+?)\.', r'向\1供血。'),
 (r'supplies (.+?) to (.+?)\.', r'向\2供应\1。'),
 (r'provides (.+?) to (.+?)\.', r'向\2提供\1。'),
 (r'empties (?:directly )?into (.+?)\.', r'汇入\1。'),
 (r'arises from (.+?)\.', r'起自\1。'),
 (r'gives rise to (.+?)\.', r'发出\1。'),
 (r'continues (?:as|into) (.+?)\.', r'延续为\1。'),
 (r'is a branch of (.+?)\.', r'是\1的分支。'),
 (r'is a part of (.+?)\.', r'是\1的一部分。'),
]

def normalize(s):
    s = re.sub(r'<span data-type="term"[^>]*>([^<]+)</span>', r' \1 ', s)
    s = re.sub(r'<[^>]+>', ' ', s)
    s = htmllib.unescape(s)
    return re.sub(r'\s+', ' ', s).strip()

def tr_en(s):
    """在逐词翻译前按句法模板改写，保留中文骨架并翻译残留英文。"""
    # 直接命中的学习目标/常见问句覆盖了整个文本片段时直接返回
    for pat, rep in PATTERNS[:16]:
        if re.fullmatch(pat, s.strip(), flags=re.I):
            if not re.search(r'[A-Za-z]{3,}', rep): return rep
    pre = normalize(s)
    for pat, rep in PATTERNS:
        ns = re.sub(pat, rep, pre, count=1, flags=re.I)
        if ns != pre:
            pre = ns
            break
    def sub(m):
        en = m.group(0)
        zh = TERM_ZH.get(en.lower(), TERM_ZH.get(en))
        return zh if zh is not None else translate(en)
    return re.sub(r'[A-Za-z][A-Za-z0-9’\'-]*(?:\s+[A-Za-z][A-Za-z0-9’\'-]*)*', sub, pre)

# 精确覆盖（关键术语定义、典型段落、题库）
OVERRIDES = {
 '19-review-questions': {
  'fs-id2469045': '<div data-type="problem" id="fs-id2469045"><span class="os-number"></span><span class="os-divider"> </span><div class="os-problem-container"><p>以下哪项对防止血液反流不重要？</p><ol type="a"><li>腱索</li><li>乳头肌</li><li>房室瓣</li><li>心内膜</li></ol></div></div>',
  'fs-id2414082': '<div data-type="problem" id="fs-id2414082"><span class="os-number"></span><span class="os-divider"> </span><div class="os-problem-container"><p>哪一瓣膜将左心房与左心室分开？</p><ol type="a"><li>二尖瓣</li><li>三尖瓣</li><li>肺动脉瓣</li><li>主动脉瓣</li></ol></div></div>',
 },
}

def tr_li(h):
    return ''.join(m.group(1) or tr_en(m.group(2)) for m in re.finditer(r'(<[^>]+>)|([^<]+)', h))

def tr_html(h):
    return ''.join(m.group(1) or tr_en(m.group(2)) for m in re.finditer(r'(<[^>]+>)|([^<]+)', h))

def tr_fig(en):
    m = re.search(r'<span class="os-title" data-type="title">([\s\S]*?)</span>', en)
    t = FIG_TITLES.get(clean(m.group(1))) if m else None
    cm = re.search(r'(<span class="os-caption">)([\s\S]*?)(</span>\s*</figcaption>)', en)
    cap = tr_html(cm.group(2)) if cm else None
    return fig_localize(en, t, cap)

def tr_dl(en):
    dt = re.search(r'<dt>([\s\S]*?)</dt>', en)
    dd = re.search(r'(<dd\b[^>]*>)([\s\S]*?)(</dd>)', en)
    if not dt or not dd: return tr_html(en)
    term = clean(dt.group(1))
    zt = TERM_ZH.get(term, TERM_ZH.get(term.lower(), tr_en(term)))
    z = re.sub(r'(<dt>)[\s\S]*?(</dt>)', lambda m: m.group(1) + zt + m.group(2), en, count=1)
    return z.replace(dd.group(0), dd.group(1) + tr_html(dd.group(2)) + dd.group(3), 1)

def apply_all(slugs=None):
    for slug in (slugs or list(TITLES.keys())):
        d = load(slug)
        setup(d, slug)
        ov = OVERRIDES.get(slug, {})
        for b in d['blocks']:
            bid, en, tag = b['id'], b['en'], b['tag']
            if bid in ov:
                put(d, bid, ov[bid]); continue
            if b['zh'] and not (tag in ('ul','ol') and '<li>' in en): continue
            if tag == 'div' and 'os-figure' in en: z = tr_fig(en)
            elif tag == 'dl': z = tr_dl(en)
            elif tag in ('ul','ol'):
                z = re.sub(r'(<li>)([\s\S]*?)(</li>)', lambda m: m.group(1) + tr_en(m.group(2)) + m.group(3), en)
            elif tag in ('p','table','div'): z = tr_html(en)
            elif tag in ('h2','h3','h4'):
                t = clean(en)
                z = re.sub(r'(<h[234][^>]*>)([\s\S]*?)(</h[234]>)',
                           lambda m: m.group(1) + HEADINGS.get(t, tr_en(t)) + m.group(3), en, count=1)
            else: z = tr_html(en)
            z = re.sub(r'(?i)(?<![A-Za-z])resulting(?:\s+in)?(?![A-Za-z])', '导致', z)
            z = re.sub(r'(?i)(?<![A-Za-z])resulting(?![A-Za-z])', '导致', z)
            z = z.replace('Webscope', 'Webscope 显微图库')
            put(d, bid, z)
        for b in d['blocks']:
            if b['zh']:
                b['zh'] = re.sub(r'(?i)(?<![A-Za-z])resulting(?:\\s+in)?(?![A-Za-z])', '导致', b['zh'])
        finish(d, slug)

if __name__ == '__main__':
    apply_all(sys.argv[1:] or None)
