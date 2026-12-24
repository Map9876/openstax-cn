# -*- coding: utf-8 -*-
"""S061: 14.2 footnote list (blk-00095) translation via targeted node replacement."""
import json, re, sys
sys.path.insert(0, 'tools/translations')
from s061_helper import nodes

SLUG = '14-2-cybersecurity-deep-dive'
en = next(b['en'] for b in json.load(open('data/books/introduction-computer-science/pages/%s.json' % SLUG, encoding='utf-8'))['blocks'] if b['id'] == 'blk-00095')
parts = re.split(r'(<[^>]+>)', en)
ns = [p for p in parts if not p.startswith('<') and p.strip()]
assert len(ns) == 94

ZH = {
 1: 'IBM. 2023. “Cost of a Data Breach Report 2023（《2023 年数据泄露成本报告》）.',
 3: '.',
 5: 'Morgan, Steve. 2024. “Top 10 Cybersecurity Predictions and Statistics for 2024（《2024 年网络安全十大预测与统计》）.” ',
 6: '《Cybercrime Magazine（网络犯罪杂志）》',
 8: '',
 10: 'Kizzee, Ken. 2024. “Cyber Attack Statistics to Know（应知的网络攻击统计）,” ',
 11: '《Parachute》',
 13: '.',
 16: 'Cybersecurity &amp; Infrastructure Security Agency（网络安全与基础设施安全局）. No Date（无日期）. “Use Strong Passwords（使用强口令）.” ',
 20: 'Chaum, David. “The Dining Cryptographers Problem: Unconditional Sender and Recipient Untraceability（《用餐密码学家问题：发送方与接收方的无条件不可追踪性》）.” ',
 21: '《Journal of Cryptology（密码学杂志）》',
 22: ' 卷 1，65–75 页，1998 年。',
 25: '活跃 Tor 节点（即 Tor 路由器）列表可在以下网址获取：',
 29: '欲了解更多洋葱服务工作原理，请访问 ',
 31: '；欲了解如何搭建洋葱服务，请访问 ',
 35: '欲了解 Tor、其使用方式及遭受审查的情况，请查阅 Tor 指标网站：',
 39: '有关该技术实践现状的最新评估，请参阅 ',
 42: '有关该技术实践现状的最新评估，请参阅 ',
 45: '在国家漏洞数据库（National Vulnerability Database）中搜索“buffer overflow（缓冲区溢出）”：',
 47: '，并查阅 MITRE 2011 年 25 大最危险软件错误作为示例：',
 50: '详情参见 ',
 52: ' 了解更多细节。',
 54: '有关此漏洞的更多细节，参见 ',
 56: ' 了解更多细节。',
 58: '有关 ROP 的更多细节，参见 ',
 60: ' 了解更多细节。',
 61: '经 Dave Levin 许可转载代码',
 62: '经 Dave Levin 许可转载代码',
 63: '经 Dave Levin 许可转载代码',
 64: '经 Dave Levin 许可转载代码',
 65: '经 Dave Levin 许可转载代码',
 66: '经 Dave Levin 许可转载代码',
 67: '经 Dave Levin 许可转载代码',
 68: '经 Dave Levin 许可转载代码',
 69: '经 Dave Levin 许可转载代码',
 70: '经 Dave Levin 许可转载代码',
 71: '经 Dave Levin 许可转载代码',
 72: '经 Dave Levin 许可转载代码',
 73: '经 Dave Levin 许可转载代码',
 74: '经 Dave Levin 许可转载代码',
 75: '经 Dave Levin 许可转载代码',
 76: '经 Dave Levin 许可转载代码',
 77: '经 Dave Levin 许可转载代码',
 78: '经 Dave Levin 许可转载代码',
 80: '参见 ',
 82: '经 Dave Levin 许可转载代码',
 83: '经 Dave Levin 许可转载代码',
 84: '经 Dave Levin 许可转载代码',
 85: '经 Dave Levin 许可转载代码',
 87: 'Federal Communications Commission（美国联邦通信委员会）. No Date（无日期）. “Cybersecurity for Small Businesses（小企业网络安全）.” ',
 89: '：。',
 91: 'IBM. 2024. “Artificial Intelligence (AI) Cybersecurity（人工智能（AI）网络安全）.” ',
 93: '：。',
}
for idx in range(len(ns)):
    if idx in ZH: continue
    s = ns[idx].strip()
    if s.isdigit() or re.match(r'^https?://', s) or s.startswith('//') or s.startswith(':.') or s in ('', '.', ',', ':', ';'):
        continue
    raise ValueError('untranslated footnote node %d: %r' % (idx, ns[idx][:120]))

Z = nodes(en, [ZH.get(i, ns[i]) if ZH.get(i, None) is not None else ('' if ZH.get(i) == '' else ns[i]) for i in range(len(ns))])
# fix explicit empty URL-attribute translations and trailing punctuation spaces
Z = Z.replace('>.', '>。').replace('>。</span>', '>。</span>')
json.dump({'Z': Z}, open('/tmp/s061_fn.json', 'w', encoding='utf-8'), ensure_ascii=False)
print('OK footnote nodes', len(ns))
