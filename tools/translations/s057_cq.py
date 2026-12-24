# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, 'tools/translations')
from s057_core import run2, hmap, pmap_full

slug = '11-conceptual-questions'
Z = {}
Z.update(hmap(slug, {'Conceptual Questions': '概念题'}))
Z.update(pmap_full(slug, {
 'blk-00003': '为什么创建能够强制实现良好架构、能随 Web 标准演进而保持运行稳定性与可扩展性的 Web 框架耗费了很长时间？请举例说明你的观点。',
 'blk-00005': '如何利用 Web 3.0 应用保障数据隐私与软件开放性？请举例说明你的观点。',
 'blk-00007': '为什么需要混合式 Web 2.0/3.0 应用？',
 'blk-00009': '以太坊区块链依赖以太币（ether），它是该网络中的关键货币。在以太坊区块链上每执行一次交易，都需要支付少量以太币作为费用。为何需要这种成本？',
 'blk-00011': '解释 Django 项目与 Django Web 应用之间的区别。',
 'blk-00013': '解释 Delete 按钮与 Put 按钮之间的区别。',
 'blk-00015': '解释 React 与 Node 之间的区别。',
 'blk-00017': '说明如何使用 React 与 Node 创建 Todo Web 应用。',
 'blk-00019': '在使用 Bootstrap、React 与 Django 更新 Todo Web 应用时，说明 React 与 Django 各自的作用。',
 'blk-00021': '原生应用开发有哪些优点与缺点？',
}))
run2(slug, '概念题', Z)
