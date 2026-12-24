# -*- coding: utf-8 -*-
import sys, re
sys.path.insert(0, 'tools/translations')
from s057_core import run2, hmap, pmap_full, listmap_full, block_map

slug = '11-review-questions'
Z = {}
Z.update(hmap(slug, {'Review Questions': '复习题'}))
Q = [
 ('blk-00003', '什么是 MVC？', [
  'SPA 应用使用的主要设计模式',
  '将系统的表示层、业务逻辑层与数据分离的软件架构模式',
  '用于松耦合与高内聚的软件模式',
  '代表多向量链（Multi-Vector Chain），是 Web 3.0 区块链应用中的一项主要技术',
 ]),
 ('blk-00007', '什么是 Web 应用框架？', [
  '为辅助开发 Web 应用而设计的软件',
  '限制应用网络边界与外围的软件',
  '为 Web 应用提供网络安全的软件',
  '在网络流量繁重时提升 Web 应用性能的软件',
 ]),
 ('blk-00011', '什么是原生应用框架？', [
  '为支持面向特定平台（如 Android、iOS）的开发与运行而设计的软件',
  '为给定设备编写汇编语言的程序',
  '由同时制造目标设备的公司所创建的软件工具',
  '为响应式 Web 2.0 SPA 应用设计的软件',
 ]),
 ('blk-00015', '列举 Web 应用框架与原生应用框架的例子。', None),
 ('blk-00017', '为什么使用 MVC 实现服务器端渲染较为困难？', None),
 ('blk-00019', '什么是响应式 Web 应用？', [
  '运行速度非常快的 Web 应用',
  '以 SPA 形式运行的 Web 应用',
  '根据用户凭据改变外观与体验的 Web 应用',
  '不受用户设备限制（如屏幕尺寸或方向）影响、均能良好呈现的 Web 应用',
 ]),
 ('blk-00023', '什么是 jQuery？', [
  '类似 Angular 的 Web 应用框架',
  'JavaScript 的正式名称',
  '用于浏览器端功能的开源 JavaScript 库',
  '用于服务器端渲染的基于 Java 的实现',
 ]),
 ('blk-00027', '第一代 Web 框架与当前 Web 框架有何区别？', [
  '只是名称改变，没有区别',
  '当前的 Web 框架需要区块链，而早期版本不需要',
  '第一代 Web 框架只使用 HTML 和 CSS，而当前版本使用 JavaScript',
  '当前一代 Web 框架遵循更新后的 Web 标准，并解决了早期实现中的问题',
 ]),
 ('blk-00031', 'Web 2.0 应用与 Web 3.0 应用有哪些区别？', None),
 ('blk-00033', '什么是 Bootstrap？', [
  '基于 Python 的 Web 应用开发框架',
  '控制响应输出并将复杂数据转换为 JSON 等内容的工具',
  '开源的响应式 Web 应用框架',
  '用于容纳运行 Django Web 应用所需目录与文件的高层目录',
 ]),
 ('blk-00037', '使用 Bootstrap 和 Django 时，应如何定义 Todo 模型？', [
  '创建序列化器',
  '使用默认的 Django 管理界面对数据库执行 CRUD 操作',
  '输入分类名称并点击 Post 按钮',
  '安装 Bootstrap',
 ]),
 ('blk-00041', 'View 函数为何重要？', [
  'View 函数使用户能够创建用户界面',
  'View 函数创建用于容纳目录与文件的 Django 项目',
  'View 函数用于生成 todo/ 目录',
  'View 函数需要与数据库交互以创建和删除待办事项',
 ]),
 ('blk-00045', '为 todos 模型定义 Mongoose 模式时会发生什么？', [
  '在 MongoDB 数据库中创建 todos 集合',
  '在 MongoDB 数据库中构建 REST API',
  '在 Express Web 服务器中创建 todos 集合',
  '在 Express Web 服务器中创建 REST API',
 ]),
 ('blk-00049', '控制器（controller）的作用是什么？', [
  '控制器包含配置 MongoDB 数据库与 Mongoose 的代码',
  '控制器包含构建 REST API 的代码',
  '控制器包含创建 React 组件的代码',
  '控制器包含调用 Mongoose CRUD 函数与 MongoDB 数据库交互的代码',
 ]),
 ('blk-00053', '什么是 Postman？', [
  '运行 Express Web 服务器的端口',
  'API 平台测试工具',
  '连接 MongoDB 数据库的 URL',
  '使 CRUD 函数能够与 Express Web 服务器交互的连接',
 ]),
 ('blk-00057', 'Axios 的用途是什么？', [
  'Axios 运行 Express Web 服务器',
  'Node 应用使用 Axios 向给定端点请求数据',
  'Axios 运行 MongoDB 数据库',
  'React 应用使用 Axios 向给定端点请求数据',
 ]),
 ('blk-00061', '使用 Bootstrap、React 和 Django 更新 Todo Web 应用时，React 应用使用什么向给定端点请求数据？', [
  'Node', 'Axios', 'Postman', 'Django API',
 ]),
 ('blk-00065', '需要如何配置 Django 应用，才允许其接受来自 React 的浏览器内请求？', [
  'CORS', 'Node', 'Axios', '代理（Proxy）',
 ]),
 ('blk-00069', '使用 Bootstrap、React 和 Django 构建 Todo Web 应用时，API 请求如何通过代理隧道转发到 http://localhost:8000 供 Django 应用接收与处理？', [
  '通过 Express Web 服务器', '通过 Node', '通过 Postman', '通过代理（proxy）',
 ]),
 ('blk-00073', '为苹果平台开发 Todo 应用时，应使用什么 IDE？', [
  'Android Studio', 'Django 项目', 'Xcode', 'Axios',
 ]),
 ('blk-00077', '什么是 Metro bundler？', [
  '将代码打包为单个 JavaScript 文件的 JavaScript 打包器',
  '将代码打包为单个 Django 文件的 Django 打包器',
  '将代码打包为单个 Express Web 文件的 Express Web 打包器',
  '将代码打包为单个 Postman 文件的 Postman 打包器',
 ]),
 ('blk-00081', '要运行哪些命令才能将前端应用与后端应用连接以创建移动 Todo 应用？', [
  'React Native 应用', 'Node 应用', 'Express Web 服务器', 'Mongo DB',
 ]),
 ('blk-00085', '什么是智能合约？', [
  'Bootstrap 与以太坊区块链之间共享信息的协议',
  '使应用能在移动设备与计算机上使用的安全数字协议',
  'React 与 Node 之间共享信息的协议',
  '使用户能够通过 Web 直接相互交易的安全数字协议',
 ]),
 ('blk-00089', '构建 Todo 以太坊区块链 Web 3.0 应用时，Ganache 的用途是什么？', [
  'Ganache 使 Truffle 与 Solidity 能够交互',
  'Ganache 用作开发用的个人区块链',
  'Ganache 是开发智能合约的工具',
  'Ganache 创建前端 React 组件',
 ]),
 ('blk-00093', '以太坊区块链的作用是什么？', [
  '借助智能合约创建安全的对等网络',
  '提供实现智能合约所需的高级面向对象语言',
  '将 React 连接到 MetaMask 插件以创建智能合约',
  '创建迁移脚本以将智能合约部署到 Ganache',
 ]),
]

ANS_KEYS = ['blk-%05d' % n for n in range(5, 96, 2)]
stems = {}
ans = {}
for bid, q, choices in Q:
    stems[bid] = q
    if choices:
        abid = 'blk-%05d' % (int(bid.split('-')[1]) + 2)
        assert len(choices) == 4
        ans[abid] = choices
assert len(stems) == 25, len(stems)
assert len(ans) == 22, len(ans)
Z.update(pmap_full(slug, stems))
Z.update(listmap_full(slug, ans))
run2(slug, '复习题', Z)
