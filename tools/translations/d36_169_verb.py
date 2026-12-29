# -*- coding: utf-8 -*-
"""D36-169: verb/grammar and common-word polish pass."""
import json, re, sys, html
sys.path.insert(0, 'tools/translations')
import d36_169_titles as T

BOOK = 'clinical-nursing-skills'
PDIR = f'data/books/{BOOK}/pages'
TDIR = f'data/translations/{BOOK}'

PHRASES = {
 '学完本节后，你将能够：': '学完本节后，你将能够：',
 '该主要目的呼吸 (或肺的) 系统是': '呼吸系统（或肺系统）的主要目的是',
 '非 药物治疗': '非药物治疗',
 '患者-受控 analgesia': '患者自控镇痛',
 '医疗医疗服务提供者': '医疗服务提供者',
 '感知 threat': '感知到的威胁',
 '阴性情绪': '负性情绪',
 '表情的疼痛': '疼痛的表达',
 '上方时间': '随时间推移',
 '打开-ended': '开放式',
 'a 全面疼痛评估': '全面疼痛评估',
 'A 全面疼痛评估': '全面疼痛评估',
 'upward': '向上',
 '进行远离': '逃离',
}

WORDS = {
 'travel': '传递', 'travels': '传递', 'travelling': '传递', 'traveling': '传递',
 'pathway': '通路', 'pathways': '通路', 'processes': '处理', 'process': '处理',
 'describes': '描述', 'describe': '描述', 'alerted': ' alerted', 'alert': '警示',
 'felt': '感受到', 'allowed': '允许', 'circumstances': '情境', 'circumstance': '情境',
 'accept': '接受', 'accepting': '接受', 'whatever': '无论', 'says': '所述', 'say': '所述',
 'individualize': '个体化', 'strategies': '策略', 'strategy': '策略',
 'initiate': '启动', 'initiates': '启动', 'fight': '对抗', 'run': '逃离',
 'vocalize': '发声表达', 'demonstrate': '表现', 'demonstrates': '表现',
 'dealing': '应对', 'cope': '应对', 'coping': '应对', 'greatly': '大幅',
 'involuntary': '非自主', 'associates': '关联', 'hard': '困难', 'time': '时间',
 'catastrophizes': '灾难化', 'expects': '预期', 'educating': '教育', 'big': '显著',
 'choosing': '选择', 'choose': '选择', 'asked': '询问', 'asking': '询问',
 'evaluations': '评价', 'evaluation': '评价', 'timely': '及时', 'achieved': '实现',
 'ensures': '确保', 'deemed': '视为', 'concern': '关注', 'involvement': '参与',
 'encounter': '遇到', 'caution': '谨慎', 'vigilant': '警惕', 'meets': '符合',
 'paired': '联合', 'shown': '表明', 'avoid': '避免', 'allowing': '允许',
 'recall': '回顾', 'supports': '支持', 'support': '支持', 'bodily': '身体的',
 'science': '科学', 'scientists': '科学家', 'scientifically': '科学地',
 'impacted': '影响', 'improved': '改进', 'occurring': '产生', 'occurred': '发生',
 'aid': '辅助', 'mealtime': '进餐', 'recommends': '推荐', 'recommend': '推荐',
 'broken': '分解', 'down': '向下', 'stored': '储存', 'released': '释放',
 'release': '释放', 'oxidized': '氧化', 'converted': '转化', 'utilization': '利用',
 'meet': '满足', 'supplying': '供给', 'supplies': '供给', 'supply': '供给',
 'digested': '消化', 'absorbed': '吸收', 'excreted': '排泄', 'synthesized': '合成',
 'regulates': '调节', 'regulate': '调节', 'maintains': '维持', 'balances': '平衡',
 'affects': '影响', 'affect': '影响', 'influences': '影响', 'influence': '影响',
 'determines': '确定', 'detect': '检测', 'detects': '检测', 'prevents': '预防',
 'promotes': '促进', 'reduces': '减少', 'increases': '增加', 'decreases': '降低',
 'improves': '改善', 'relieves': '缓解', 'relieve': '缓解', 'provides': '提供',
 'requires': '需要', 'including': '包括', 'involves': '涉及', 'involve': '涉及',
 'performed': '实施', 'perform': '实施', 'administered': '给予', 'obtained': '获得',
 'collected': '采集', 'measured': '测量', 'documented': '记录', 'recorded': '记录',
 'monitored': '监测', 'assessed': '评估', 'evaluated': '评价', 'identified': '识别',
 'recognized': '识别', 'analyzed': '分析', 'treated': '治疗', 'managed': '管理',
 'controlled': '控制', 'adjusted': '调整', 'modified': '调整', 'changed': '改变',
 'used': '使用', 'using': '使用', 'uses': '使用', 'use': '使用',
 'located': '位于', 'consists': '组成', 'composed': '组成', 'contains': '含',
 'contains': '含', 'filled': '充满', 'lining': '衬里', 'surrounded': '围绕',
 'expanded': '扩张', 'contracted': '收缩', 'relaxed': '放松', 'expanded': '扩张',
 'inhaled': '吸入', 'exhaled': '呼出', 'inspiring': '吸气', 'expiring': '呼气',
 'choosing': '选择', 'selected': '选择', 'considered': '考虑', 'designed': '设计',
 'based': '基于', 'known': '已知', 'called': '称为', 'defined': '定义',
 'classified': '分类', 'categorized': '分类', 'measured': '测量', 'labeled': '标示',
 'associated': '相关', 'related': '相关', 'compared': '比较', 'contrasted': '对比',
 'resulted': '导致', 'resulting': '导致', 'caused': '引起', 'triggered': '触发',
 'activated': '激活', 'stimulated': '刺激', 'blocked': '阻断', 'inhibited': '抑制',
 'suppressed': '抑制', 'enhanced': '增强', 'increased': '增加', 'decreased': '降低',
 'reduced': '减少', 'elevated': '升高', 'lowered': '降低', 'narrowed': '变窄',
 'dilated': '扩张', 'widened': '增宽', 'thickened': '增厚', 'stiffened': '变硬',
 'weakened': '减弱', 'damaged': '受损', 'impaired': '受损', 'destroyed': '破坏',
 'healed': '愈合', 'restored': '恢复', 'replaced': '替代', 'removed': '移除',
 'inserted': '插入', 'placed': '放置', 'applied': '应用', 'administered': '给予',
 'delivered': '输送', 'transported': '运送', 'transmitted': '传递', 'carried': '携带',
 'circulated': '循环', 'distributed': '分布', 'absorbed': '吸收', 'ingested': '摄入',
 'consumed': '摄入', 'digested': '消化', 'metabolized': '代谢', 'excreted': '排泄',
 'filtered': '过滤', 'secreted': '分泌', 'reabsorbed': '重吸收', 'retained': '保留',
 'lost': '丢失', 'gained': '增加', 'depleted': '耗竭', 'accumulated': '蓄积',
 'balanced': '平衡', 'maintained': '维持', 'regulated': '调节', 'controlled': '控制',
 'supported': '支持', 'assisted': '协助', 'guided': '指导', 'educated': '教育',
 'informed': '告知', 'notified': '通知', 'reported': '报告', 'documented': '记录',
 'recorded': '记录', 'reviewed': '复习', 'checked': '检查', 'inspected': '检查',
 'observed': '观察', 'palpated': '触诊', 'auscultated': '听诊', 'measured': '测量',
 'tested': '检查', 'screened': '筛查', 'monitored': '监测', 'tracked': '追踪',
 'followed': '遵循', 'adhered': '依从', 'recommended': '推荐', 'suggested': '建议',
 'required': '需要', 'needed': '需要', 'expected': '预期', 'allowed': '允许',
 'permitted': '允许', 'prohibited': '禁止', 'avoided': '避免', 'prevented': '预防',
 'treated': '治疗', 'managed': '管理', 'cared': '照护', 'helped': '帮助',
 'improved': '改善', 'enhanced': '增强', 'promoted': '促进', 'restored': '恢复',
 'achieved': '实现', 'attained': '达到', 'obtained': '获得', 'acquired': '获得',
 'provided': '提供', 'offered': '提供', 'supplied': '供给', 'given': '给予',
 'received': '接受', 'accepted': '接受', 'acknowledged': '确认', 'recognized': '认可',
 'addressed': '处理', 'resolved': '解决', 'corrected': '纠正', 'adjusted': '调整',
 'changed': '改变', 'altered': '改变', 'modified': '调整', 'adapted': '适应',
 'initiated': '启动', 'started': '开始', 'began': '开始', 'continued': '继续',
 'stopped': '停止', 'discontinued': '停止', 'completed': '完成', 'finished': '完成',
 'occurred': '发生', 'happened': '发生', 'developed': '发生', 'emerged': '出现',
 'appeared': '出现', 'disappeared': '消失', 'persisted': '持续', 'lasted': '持续',
 'varies': '变化', 'vary': '变化', 'varied': '变化', 'different': '不同',
 'similar': '相似', 'equal': '相等', 'equivalent': '等效', 'opposite': '相反',
 'common': '常见', 'rare': '罕见', 'uncommon': '不常见', 'typical': '典型',
 'atypical': '不典型', 'normal': '正常', 'abnormal': '异常', 'acute': '急性',
 'chronic': '慢性', 'severe': '重度', 'mild': '轻度', 'moderate': '中度',
 'mildly': '轻度', 'severely': '严重', 'significantly': '显著', 'slightly': '略微',
 'gradually': '逐渐', 'suddenly': '突然', 'rapidly': '迅速', 'slowly': '缓慢',
 'immediately': '立即', 'promptly': '迅速', 'frequently': '频繁', 'rarely': '很少',
 'occasionally': '偶尔', 'usually': '通常', 'generally': '通常', 'typically': '通常',
 'always': '始终', 'never': '从不', 'sometimes': '有时', 'often': '经常',
 'primarily': '主要', 'mainly': '主要', 'especially': '尤其', 'particularly': '尤其',
 'specifically': '具体', 'generally': '一般', 'essentially': '本质上',
 'approximately': '约', 'about': '约', 'nearly': '几乎', 'almost': '几乎',
 'exactly': '精确', 'precisely': '精确', 'roughly': '大致', 'around': '约',
}

# drop accidental placeholders
WORDS.pop('alerted', None)

PHRASE_RE = re.compile(r'(?i)(' + '|'.join(re.escape(k) for k in sorted(PHRASES, key=len, reverse=True)) + r')')
WORD_RE = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in sorted(WORDS, key=len, reverse=True)) + r')(?![A-Za-z])')
PHRASE_MAP = {k.lower(): v for k, v in PHRASES.items()}
WORD_MAP = {k.lower(): v for k, v in WORDS.items()}

def clean(h):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h))).strip()

def patch_segment(seg):
    s = PHRASE_RE.sub(lambda m: PHRASE_MAP.get(m.group(1).lower(), m.group(1)), seg)
    s = WORD_RE.sub(lambda m: WORD_MAP.get(m.group(1).lower(), m.group(1)), s)
    s = PHRASE_RE.sub(lambda m: PHRASE_MAP.get(m.group(1).lower(), m.group(1)), s)
    s = re.sub(r'([\u4e00-\u9fff])\s+([\u4e00-\u9fff])', r'\1\2', s)
    s = re.sub(r'([，。；：、])\s+', r'\1', s)
    s = re.sub(r'：:+', '：', s)
    s = re.sub(r'\s+([,.;:!?])', r'\1', s)
    s = re.sub(r'\s{2,}', ' ', s)
    for ch in '的是与在为了':
        s = re.sub(ch + r'{2,}', ch, s)
    return s.strip()

def patch_block(zh, en):
    if 'data-type="answer-content"' in en:
        return zh
    for attr in ('data-alt', 'alt', 'aria-label'):
        def fix_attr(m):
            val = html.unescape(m.group(2))
            if not re.search(r'[A-Za-z]{3,}', val) or val.startswith(('http://', 'https://')):
                return m.group(0)
            if val.startswith(('View ', 'Go to ', '点击放大：', '查看', '转至')):
                return m.group(0)
            return m.group(1) + html.escape(patch_segment(val), quote=True) + '"'
        zh = re.sub(r'(\b' + attr + r'=")([^"]*)"', fix_attr, zh)
    out = []
    for seg in re.split(r'(<[^>]+>)', zh):
        if seg.startswith('<') or not re.search(r'[A-Za-z]{3,}', seg):
            out.append(seg)
        else:
            out.append(patch_segment(seg))
    return ''.join(out)

def main():
    total = 0
    for slug in T.TITLES:
        pp = f'{PDIR}/{slug}.json'
        tp = f'{TDIR}/{slug}.json'
        page = json.load(open(pp, encoding='utf-8'))
        tr = json.load(open(tp, encoding='utf-8'))
        for b in page['blocks']:
            zh = patch_block(tr['blocks'][b['id']], b['en'])
            zh = zh.replace('=""', '="\x00"').replace('""', '”').replace('="\x00"', '=""')
            tr['blocks'][b['id']] = zh
            b['zh'] = zh
            b['text_zh'] = clean(zh)
        json.dump(page, open(pp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        json.dump(tr, open(tp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        total += len(page['blocks'])
    print('VERB-PATCHED', total, 'blocks')

if __name__ == '__main__':
    main()
