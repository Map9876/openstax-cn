# -*- coding: utf-8 -*-
"""S012 quality patch: preserve MathML in lists and polish multi-node paragraphs."""
import json, sys
sys.path.insert(0, 'tools/translations')
from s012_core import *

def patch(slug, updates):
    p = f'data/books/{BOOK}/pages/{slug}.json'
    d = json.load(open(p))
    B = {b['id']: b['en'] for b in d['blocks']}
    tr = json.load(open(f'data/translations/{BOOK}/{slug}.json'))
    for bid, zh in updates.items():
        assert bid in B, (slug, bid)
        tr['blocks'][bid] = zh
    for b in d['blocks']:
        if b['id'] in updates:
            b['zh'] = tr['blocks'][b['id']]
            b['text_zh'] = clean(b['zh'])
    json.dump(d, open(p, 'w'), ensure_ascii=False, indent=2)
    json.dump(tr, open(f'data/translations/{BOOK}/{slug}.json', 'w'), ensure_ascii=False, indent=2)
    print('patched', slug, len(updates))

# 6-3: preserve MathML in example/your-turn lists
s = '6-3-simple-interest'
d = load(s); B = {b['id']: b['en'] for b in d['blocks']}
patch(s, {
 'list-00002': li_pgm(B['list-00002'], [
     ['本金 ', ' = 4,000 美元，年利率 ', ' = 5.5%，年数 ', ' = 4'],
     ['本金 ', ' = 14,800 美元，年利率 ', ' = 7.9%，年数 ', ' = 7']]),
 'list-00011': li_pgm(B['list-00011'], [
     ['终值 ', ' = 15 年，年单利 5.5%'],
     ['终值 ', ' = 20 年，年单利 6.25%'],
     ['终值 ', ' = 486 个月，年单利 4.75%']]),
})

# 6-4: preserve MathML in present-value list
s = '6-4-compound-interest'
d = load(s); B = {b['id']: b['en'] for b in d['blocks']}
patch(s, {
 'list-00005': li_pgm(B['list-00005'], [
     ['终值 '],
     ['终值 ']]),
})

# 6-8: polish term definitions and amortization paragraph
s = '6-8-the-basics-of-loans'
d = load(s); B = {b['id']: b['en'] for b in d['blocks']}
parts = re.split(r'(<math\b[\s\S]*?</math>|<[^>]+>)', B['para-00010'])
idx = [i for i, x in enumerate(parts) if not x.startswith('<') and x.strip()]
p10 = [
 'APR 即年百分率，是对所借资金按年支付的利息。', '本金', '是贷款总额或已融资总额。',
 '固定利率', '贷款在整个贷款期内利率不变。', '浮动利率',
 '贷款在贷款期内利率可能变化。', '期限', '指借款人还清贷款所需时间。',
 '分期贷款', '有固定期限，借款人每期支付固定金额直至还清，期数几乎一律按月。',
 '贷款摊还', '用于计算每期还款中有多少用于本金、多少用于利息的过程。',
 '循环信贷', '又称开放式信贷，是多数信用卡的运作方式，也是一种贷款账户',
 '「信用卡」', '（我们将在「信用卡」一节学习信用卡）。你可以在不超过称为信用额度的特定金额内任意使用，只要按发卡机构条款还款，就能继续从该账户借款。']
assert len(idx) == len(p10), (len(idx), len(p10))
for i, t in zip(idx, p10): parts[i] = t
p10_zh = strip_empty_markup(''.join(parts))
patch(s, {
 'para-00010': p10_zh,
 'para-00041': ptq(B['para-00041'], [
     ('An', '摊还表或摊还计划表详细列出贷款每期还款中用于本金和利息的分配情况，贷款本金在期限内逐步还清。通常每期还款额相等。重要的是，其中一列显示每期用于利息的金额，另一列显示用于冲减未偿本金的金额，还有一列显示剩余本金或余额（见'),
     ('Figure 6.19', '图 6.19'), ('.', '）。')]),
})

# 6-10: subtitle
s = '6-10-credit-cards'
d = load(s); B = {b['id']: b['en'] for b in d['blocks']}
patch(s, {'blk-00011': hs(B['blk-00011'], '主要旅行与娱乐卡')})
