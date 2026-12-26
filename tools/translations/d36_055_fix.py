# -*- coding: utf-8 -*-
"""D36-055 句法重排：主谓宾/介词短语/从句转中文语序。"""
import re
from d36_055_zh import ALL, translate_tokens, cleanup, TERM_ZH, phrase_replace

def tt(s):
    return cleanup(translate_tokens(s.strip()))

def traw(s):
    return cleanup(''.join(__import__('d36_055_zh').match_tokens(phrase_replace(s.strip()))))

def np(s):
    """名词短语：A of B -> B的A；并列；逗号列举。"""
    s = s.strip().strip(',;:.')
    s = re.sub(r'^(?:the|a|an|its|their|his|her|our|your|this|that|these|those)\s+', '', s, flags=re.I)
    if not s:
        return ''
    m = re.match(r'^([\s\S]+?)\s+of\s+(?:the\s+)?([\s\S]+)$', s, flags=re.I)
    if m and not re.search(r'\bof\b', m.group(2), re.I):
        a, b = m.group(1), m.group(2)
        if re.search(r'^(?:the\s+)?(?:body|skull|joint|bone|bones|skeleton|head|neck|chest|back|hip|knee|shoulder|elbow|foot|hand|femur|tibia|humerus|radius|ulna|scapula|clavicle|pelvis|sacrum|rib|sternum|vertebra|limb|girdle|cranium|brain)\b', b, re.I):
            a = re.sub(r'^(?:the|a|an)\s+', '', a, flags=re.I)
            return np(a) + np(b)
        # 并列 A, B, and C of D -> D的A、B、C
        if ',' in a:
            return np(b) + '的' + '、'.join(np(p) for p in re.split(r',\s*', a))
        return np(b) + '的' + np(a)
    m = re.match(r'^([\s\S]+?)\s+(and|or)\s+([\s\S]+)$', s, flags=re.I)
    if m and not re.search(r'\b(of|in|on|at|by|with|from|to|between|during|that|which)\b', m.group(1), re.I):
        return np(m.group(1)) + ('与' if m.group(2).lower() == 'and' else '或') + np(m.group(3))
    if ',' in s:
        parts = re.split(r',\s*(?=and\s+|or\s+|the\s+)?', s)
        parts = [p for p in parts if p.strip()]
        if len(parts) > 1:
            return '、'.join(np(p) for p in parts)
    return traw(s).replace(",", "、")

LOC = r'(?:in|on|at|within|inside|between|along|across|around|near|above|below|under|over|from|by|with|to)'

# 动词短语（英文原形 -> 中文，宾语前置）
VP = [
 (r'^(?:consists|consist)\s+of\s+([\s\S]+)$', lambda m: '由' + np(m.group(1)) + '组成'),
 (r'^(?:is|are)\s+(?:composed|made up)\s+of\s+([\s\S]+)$', lambda m: '由' + np(m.group(1)) + '组成'),
 (r'^(?:is|are)\s+(?:also\s+)?(?:called|known as|referred to as|named)\s+([\s\S]+)$', lambda m: '称为' + np(m.group(1))),
 (r'^(?:is|are)\s+(?:located|found|situated|positioned)\s+' + LOC + r'\s+(?:the\s+)?([\s\S]+)$', lambda m: '位于' + np(m.group(1))),
 (r'^(?:is|are)\s+(?:located|found|situated|positioned)$', lambda m: '位于'),
 (r'^(?:is|are)\s+(?:a|an)\s+([\s\S]+?)\s+(?:that|which|in which)\s+([\s\S]+)$', lambda m: '是一种' + np(m.group(1)) + '，其' + tt(m.group(2))),
 (r'^(?:is|are)\s+(?:a|an)\s+([\s\S]+)$', lambda m: '是一种' + np(m.group(1))),
 (r'^(?:is|are)\s+([\s\S]+)$', lambda m: '是' + np(m.group(1))),
 (r'^(?:includes|include|contains|contain)\s+([\s\S]+)$', lambda m: '包括' + np(m.group(1))),
 (r'^(?:forms|form|constitutes|constitute)\s+(?:the\s+)?([\s\S]+)$', lambda m: '构成' + np(m.group(1))),
 (r'^(?:has|have|had)\s+([\s\S]+)$', lambda m: '具有' + np(m.group(1))),
 (r'^(?:articulates|articulate)\s+with\s+(?:the\s+)?([\s\S]+)$', lambda m: '与' + np(m.group(1)) + '构成关节'),
 (r'^(?:attaches|attach|is attached|are attached|connects|connect|is connected|are connected|unites|unite|joins|join)\s+(?:to|with)\s+(?:the\s+)?([\s\S]+)$', lambda m: '与' + np(m.group(1)) + '相连'),
 (r'^(?:protects|protect|supports|support|surrounds|surround|encloses|enclose|covers|cover|resists|resist|bears|bear)\s+(?:the\s+)?([\s\S]+)$',
  lambda m: tt(re.match(r'\S+', m.group(0)).group(0)) + np(m.group(1))),
 (r'^(?:provides|provide|offers|offer|supplies|supply)\s+(?:the\s+)?([\s\S]+)$', lambda m: '提供' + np(m.group(1))),
 (r'^(?:allows|allow|enables|enable)\s+(?:the\s+)?([\s\S]+?)\s+to\s+([\s\S]+)$', lambda m: '使' + np(m.group(1)) + '能够' + tt(m.group(2))),
 (r'^(?:lies|lie|sits|sit|runs|run|extends|extend|originates|originate|arises|arise|passes|pass|crosses|cross)\s+' + LOC + r'\s+(?:the\s+)?([\s\S]+)$', lambda m: '位于' + np(m.group(1))),
]

def clause(s):
    s = s.strip().strip(',;:.')
    if not s:
        return ''
    s = re.sub(r'^(?:the|a|an|its|their|this|that|these|those)\s+', '', s, flags=re.I)
    # 句首介词短语（In the..., At the..., During...）前置
    pm = re.match(r'^((?:in|on|at|during|after|before|by|with|from|between|along|through|without|for|as)\b[\s\S]*?)\s*,\s*([\s\S]+)$', s, flags=re.I)
    if pm:
        return tt(pm.group(1)) + '，' + clause(pm.group(2))
    # 主语 + 谓语
    for n in range(1, 12):
        ws = s.split()
        if len(ws) <= n:
            break
        subj, rest = ' '.join(ws[:n]), ' '.join(ws[n:])
        if re.search(r'\b(that|which|who|where|when|and|or|but|because|if|although|while)\b', subj, re.I):
            continue
        for pat, fn in VP:
            vm = re.match(pat, rest, flags=re.I)
            if vm:
                return np(subj) + fn(vm)
    # "There is/are ..." 存现句
    tm = re.match(r'^There\s+(?:is|are)\s+([\s\S]+)$', s, flags=re.I)
    if tm:
        return '存在' + np(tm.group(1))
    # 祈使句 / 其余
    return tt(s)

def sentence(s):
    t = s.strip()
    if not t:
        return ''
    if t in TERM_ZH or t.lower() in TERM_ZH:
        return TERM_ZH.get(t, TERM_ZH.get(t.lower(), t))
    # 分号/逗号分隔的长并列句
    if ';' in t:
        return '；'.join(sentence(p) for p in t.split(';') if p.strip())
    # 切出 that/which 从句
    m = re.match(r'^([\s\S]+?)\s+(that|which|who)\s+([\s\S]+)$', t, flags=re.I)
    if m and len(m.group(1)) > 6:
        head = clause(m.group(1))
        return head + '，其' + clause(m.group(3)) + '。' if t.endswith('.') else head + '，其' + clause(m.group(3))
    z = clause(t.rstrip('.').rstrip('?').rstrip('!'))
    if t.endswith('?'):
        return z + '？'
    if t.endswith('!'):
        return z + '！'
    return z + '。' if t.endswith('.') else z

def translate(s):
    if not s or not s.strip():
        return s
    parts = re.split(r'(?<=[.!?])\s+(?=[A-Z])', s.strip())
    return cleanup(''.join(sentence(p) for p in parts if p.strip()))
