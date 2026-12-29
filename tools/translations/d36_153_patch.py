# -*- coding: utf-8 -*-
"""D36-153: targeted cleanup pass to fix phrase-order artifacts and residual English."""
import re, json, os, sys
sys.path.insert(0, 'tools/translations')
import d36_153_engine as eng
import d36_153_polish as polish_mod

BOOK = 'calculus-volume-3'
PDIR = 'data/books/' + BOOK + '/pages'
TDIR = 'data/translations/' + BOOK

# Global regex substitutions applied to the already translated HTML (outside tags/math)
GLOBAL = [
 (r'(?<![A-Za-z])a\s+(?=[\u4e00-\u9fff])', ''),
 (r'(?<![A-Za-z])an\s+(?=[\u4e00-\u9fff])', ''),
 (r'(?<![A-Za-z])the\s+(?=[\u4e00-\u9fff])', ''),
 (r'([\u4e00-\u9fff])\s+(?:a|an|the)\s+', r'\1'),
 (r'Figure\s+(\d+\.\d+)', r'图 \1'),
 (r'Table\s+(\d+\.\d+)', r'表 \1'),
 (r'\bfrom\s+……\s+开始', '从……开始'),
 (r'从……开始与', '从'),
 (r'取代入 account', '考虑'),
 (r'由……组成的', '由……组成'),
 (r'取代入', '代入'),
 (r'到解释', '解释'),
 (r'到联系', '联系'),
 (r'到图形', '作图'),
 (r'到确定', '确定'),
 (r'到求', '求'),
 (r'到计算', '计算'),
 (r'到证明', '证明'),
 (r'到映射', '映射到'),
 (r'函数的二变量', '二元函数'),
 (r'函数的三变量', '三元函数'),
 (r'函数的三或更多变量', '三元及更多元函数'),
 (r'函数的更多比一变量', '多于一个变量的函数'),
 (r'函数的二独立变量', '两个独立变量的函数'),
 (r'函数的一变量', '一元函数'),
 (r'图形的函数', '函数的图形'),
 (r'定义的函数', '函数的定义'),
 (r'值域的', '……的值域'),
 (r'定义域的', '……的定义域'),
 (r'的的函数', '的函数'),
 (r'的的', '的'),
 (r'是称为', '称为'),
 (r'是定义为', '定义为'),
 (r'是给出为', '给出为'),
 (r'是位于', '位于'),
 (r'是连续', '连续'),
 (r'是可微', '可微'),
 (r'是正方形', '为正方形'),
 (r'值是', '值为'),
 (r'数是', '数为'),
 (r'集合的', '集合'),
 (r'所有的实数数', '所有实数'),
 (r'实数数', '实数'),
 (r'令’s', '令我们'),
 (r'令 us', '令'),
 (r'instead 的', '取代'),
 (r'ordered pairs', '有序数对'),
 (r'ordered pair', '有序数对'),
 (r'实数平面', '实平面'),
 (r'至少一', '至少一个'),
 (r'最少一', '至少一个'),
 (r'该有在', '存在'),
 (r'该可以', '可能'),
 (r'该', '其'),
 (r'与…', '与'),
 (r'…', ''),
 (r'（\s*', '（'),
 (r'\s*）', '）'),
 (r'\s+([，。；：、])', r'\1'),
 (r'([，。；：、])\s+', r'\1'),
 (r'([一-鿿])\s+([一-鿿])', r'\1\2'),
 (r'\. (?=[\u4e00-\u9fff])', '。'),
 (r', (?=[\u4e00-\u9fff])', '，'),
 (r'(?<=[\u4e00-\u9fff])\.(?=\s|$)', '。'),
 (r'(?<=[\u4e00-\u9fff]),(?=\s|$)', '，'),
]

# Phrase-order patterns on translated plain text (outside HTML tags and <math>)
ORDER = [
 (r'识别 (\S+) 与确定它的定义域与值域', r'识别\1，并确定其定义域与值域'),
 (r'草绘 (\S+) 的图形', r'绘制\1的图形'),
 (r'草绘若干截痕或等值曲线的 (\S+)', r'绘制\1的若干截痕或等高线'),
 (r'识别 (\S+) 与确定它的等值曲面', r'识别\1，并确定其等值面'),
 (r'确定 (\S+) 的定义域', r'确定\1的定义域'),
 (r'(\S+) 的定义域', r'\1的定义域'),
 (r'(\S+) 的梯度', r'\1的梯度'),
 (r'(\S+) 的值域', r'\1的值域'),
 (r'(\S+) 的极限', r'\1的极限'),
]

def patch_html(zh):
    # protect <math>...</math> and tags
    tokens = []
    def stash(m):
        tokens.append(m.group(0))
        return f'\x01{len(tokens)-1}\x02'
    s = re.sub(r'(<math\b[^>]*>[\s\S]*?</math>|<[^>]+>)', stash, zh)
    s = re.sub(r'&nbsp;', ' ', s)
    for pat, rep in GLOBAL:
        s = re.sub(pat, rep, s, flags=re.I)
    for pat, rep in ORDER:
        s = re.sub(pat, rep, s, flags=re.I)
    s = re.sub(r'\x01(\d+)\x02', lambda m: tokens[int(m.group(1))], s)
    return s

def main():
    report = []
    for f in sorted(os.listdir(PDIR)):
        if not f.endswith('.json'): continue
        slug = f[:-5]
        pp = os.path.join(PDIR, f)
        tp = os.path.join(TDIR, f)
        if not os.path.exists(tp): continue
        page = json.load(open(pp, encoding='utf-8'))
        tr = json.load(open(tp, encoding='utf-8'))
        if slug.endswith('-chapter-review'):
            continue
        for b in page['blocks']:
            zh = patch_html(tr['blocks'][b['id']])
            tr['blocks'][b['id']] = zh
            b['zh'] = zh
            b['text_zh'] = eng.clean_text(zh)
        json.dump(page, open(pp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        json.dump(tr, open(tp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        ew = sum(len(re.findall(r'[A-Za-z]{3,}', eng.clean_text(b['en']))) for b in page['blocks'])
        zw = sum(len(re.findall(r'[A-Za-z]{3,}', b['text_zh'])) for b in page['blocks'])
        report.append((slug, ew, zw))
    for slug, ew, zw in report:
        print(f'{slug}: {ew} -> {zw}')
    print('TOTAL', sum(x[1] for x in report), '->', sum(x[2] for x in report))

if __name__ == '__main__':
    main()
