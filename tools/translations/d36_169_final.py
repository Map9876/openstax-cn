# -*- coding: utf-8 -*-
"""D36-169: final polish of residual English in translated HTML blocks."""
import json, os, re, sys, html
sys.path.insert(0, 'tools/translations')
import d36_169_titles as T
import d36_169_terms as G
import d36_169_words as W
import d36_168_engine as eng

BOOK = 'clinical-nursing-skills'
PDIR = f'data/books/{BOOK}/pages'
TDIR = f'data/translations/{BOOK}'

EXACT = {
 'Learning Objectives': '学习目标',
 'Chapter Outline': '本章大纲',
 'Unfolding Case Study': '逐步展开的案例研究',
 'Link to Learning': '拓展学习',
 'Real RN Stories': '真实注册护士故事',
 'Patient Conversations': '患者对话',
 'Cultural Context': '文化语境',
 'Life-Stage Context': '生命阶段背景',
 'Clinical Safety and Procedures (QSEN)': '临床安全与程序（QSEN）',
 'Clinical Judgment Measurement Model': '临床判断测量模型',
 'Summary': '本章小结', 'Key Terms': '关键术语', 'Assessments': '评估',
 'Review Questions': '复习题', 'Check Your Understanding Questions': '检验理解问题',
 'Reflection Questions': '反思问题', 'What Should the Nurse Do?': '护士应该怎么做？',
 'Competency-Based Assessments': '基于能力的评估', 'References': '参考文献',
 'Introduction': '导言', 'Critical-Thinking Questions about Case Studies': '案例研究批判性思维题',
}
for k, v in G.TERMS.items():
    EXACT.setdefault(k, v[0] if isinstance(v, tuple) else v)
for k, v in T.HEADINGS.items():
    EXACT.setdefault(k, v)

EXACT_RE = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in sorted(EXACT, key=len, reverse=True)) + r')(?![A-Za-z])')

WORD_VAL = {k.lower(): v for k, v in W.WORD.items()}
for k, v in G.TERMS.items():
    if re.fullmatch(r"[A-Za-z][A-Za-z’'-]*", k):
        WORD_VAL.setdefault(k.lower(), v[0] if isinstance(v, tuple) else v)
WORD_RE = re.compile(r'(?i)(?<![A-Za-z])(' + '|'.join(re.escape(k) for k in sorted(WORD_VAL, key=len, reverse=True)) + r')(?![A-Za-z])')

CLOSERS = [
 (r'(?i)\bby the end of this section,?\s*you will be able to:?', '学完本节后，你将能够：'),
 (r'(?i)\bin order to\b', '为了'),
 (r'(?i)\bdue to\b', '由于'),
 (r'(?i)\bsuch as\b', '例如'),
 (r'(?i)\bis defined as\b', '定义为'),
 (r'(?i)\bfor example,?\s*', '例如，'),
 (r'(?i)\bhowever,?\s*', '然而，'),
 (r'(?i)\btherefore,?\s*', '因此，'),
 (r'(?i)\bthe nurse should\b', '护士应当'),
 (r'(?i)\bthe nurse must\b', '护士必须'),
 (r'(?i)\bit is important to\b', '重要的是'),
]

def zhify(text):
    s = EXACT_RE.sub(lambda m: EXACT.get(m.group(1).lower()) or EXACT.get(m.group(1)) or m.group(1), text)
    for pat, rep in CLOSERS:
        s = re.sub(pat, rep, s)
    s = EXACT_RE.sub(lambda m: EXACT.get(m.group(1).lower()) or EXACT.get(m.group(1)) or m.group(1), s)
    s = WORD_RE.sub(lambda m: WORD_VAL.get(m.group(1).lower()) or m.group(1), s)
    s = EXACT_RE.sub(lambda m: EXACT.get(m.group(1).lower()) or EXACT.get(m.group(1)) or m.group(1), s)
    s = re.sub(r'([\u4e00-\u9fff])\s+([\u4e00-\u9fff])', r'\1\2', s)
    s = re.sub(r'([，。；：、])\s+', r'\1', s)
    s = re.sub(r'：:+', '：', s)
    s = re.sub(r'\s+([,.;:!?])', r'\1', s)
    s = re.sub(r'\s{2,}', ' ', s)
    for ch in '的是与在为了':
        s = re.sub(ch + r'{2,}', ch, s)
    return s.strip()

def polish_block(zh, en):
    if 'data-type="answer-content"' in en:
        return zh
    # fix duplicated chapter number in rex title spans
    if 'data-rex-keep="true"' in en:
        m = re.search(r'<span class="os-number">([\d.]+)</span>', en)
        if m:
            num = m.group(1)
            zh = re.sub(r'(<span[^>]*\bos-text\b[^>]*>)' + re.escape(num) + r'\s*', r'\1', zh, count=1)
    # localize aria-label / alt / data-alt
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
    # clean up heading/label text nodes
    def fix_seg(m):
        seg = m.group(0)
        if not re.search(r'[A-Za-z]{3,}', seg):
            return seg
        return zhify(seg)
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
