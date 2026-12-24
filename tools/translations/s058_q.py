# -*- coding: utf-8 -*-
import sys, re, json
sys.path.insert(0, 'tools/translations')
from s057_core import run2, pmap_full, block_map

BOOK = 'introduction-computer-science'

def qpage(slug, title_zh, h3_zh, items):
    bm = block_map(slug)
    Z = {}
    Z['title-' + slug] = bm['title-' + slug]['en'].replace('<span class="os-text">', '<span class="os-text">', 1)
    # title block
    t = bm['title-' + slug]['en']
    m = re.search(r'(<span class="os-text">)([^<]*)(</span>)', t)
    Z['title-' + slug] = t[:m.start(2)] + title_zh + t[m.end(2):]
    h = bm['blk-00001']['en']
    m = re.search(r'(<span class="os-text">)([^<]*)(</span>)', h)
    Z['blk-00001'] = h[:m.start(2)] + h3_zh + h[m.end(2):]
    ids = [b['id'] for b in bm.values() if b['id'].startswith('blk-') and b['id'] != 'blk-00001']
    assert len(ids) == len(items), (slug, len(ids), len(items))
    for bid, zh in zip(ids, items):
        Z[bid] = '<div data-type="question-stem">%s</div>' % zh
    run2(slug, title_zh, Z)

qpage('11-practice-exercises', '练习题', '练习题', [
 '说明服务器端渲染的工作原理。',
 '与传统服务器端渲染相比，单页应用（SPA）框架是如何工作的？',
 '对等（P2P）应用架构与去中心化应用架构有何区别？',
 '使用 Bootstrap 和 Django 创建 Todo 应用时，要让 Django 识别该 Todo 应用，必须将其作为已安装应用注册到 Django 项目中。具体如何操作？',
 '使用 Bootstrap 和 Django 时，构建 Todo Web 应用所需的 API 需要哪些内容？',
 '用户界面的作用是什么？使用 Bootstrap 和 Django 为 Todo 创建用户界面的第一步是什么？',
 '按照本小节提供的步骤，使用 Bootstrap、React 和 Node 构建一个响应式 Web 应用示例。说明每种技术在该应用中的用途。',
 '安装 Postman 并调用你的 API 以使用 Postman 进行测试。Postman 如何让你调用 API？',
 '按照本小节提供的步骤，使用 Bootstrap、React 和 Django 构建一个响应式 Web 应用示例。指出该响应式 Web 应用中使用了哪些技术。',
 '按照本小节提供的步骤，使用 React Native、Node 和 Django 构建一个原生应用示例。说明每种技术的用途。',
])

qpage('11-problem-set-a', '习题集 A', '习题集 A', [
 '按照本小节前面介绍的 Web 应用开发时间顺序，对<a href="https://openstax.org/r/76WebFrameTime" rel="noopener nofollow" target="_blank" aria-label="前往此时间线">这份时间线</a>中提到的 Web 应用框架进行分类。',
 '在互联网上做一些调研，按流行度列出排名前三的 Web 应用框架，并比较它们各自的优缺点。',
 '说明单页应用（SPA）是如何实现的。',
 '使用 Bootstrap 和 Django 安装 Todo Web 应用后，你发现没有用于存放可分配给待办任务的类别的物理表。应采取哪些步骤来纠正这一问题？',
 '使用 Bootstrap 和 Django 创建 Todo Web 应用时，如何允许访问管理界面？',
 '调研 REST 端点载荷的一些行业标准格式。至少给出 REST 支持的两种格式。',
 '在我们的示例 Web 应用中，我们在 React 中实现了 REST API。调研还可用哪些语言创建 REST 端点。用一到两句话总结所支持的语言。',
 '说明 React Native 与 React 的区别。',
 '说明 Truffle 框架与 Solidity 的区别。',
])

qpage('11-problem-set-b', '习题集 B', '习题集 B', [
 '<p>使用 Flask 框架实现一个简单的网站。与最新的 Web 及 Web 应用框架相比，Flask 的表现如何？</p>\n<p>更多信息请参见<a href="https://openstax.org/r/76Flask" rel="noopener nofollow" target="_blank" aria-label="前往 Flask 文档">Flask 文档</a>。</p>',
 '按照<a href="https://openstax.org/r/76DjangoTutor" rel="noopener nofollow" target="_blank" aria-label="前往 Django 教程">Django 教程</a>构建一个简单的 Django 应用。',
 '使用 Bootstrap 和 Django 时，如果 Todo Web 应用中的类别无法更新或删除，最可能的问题是什么？',
 '使用 Bootstrap 和 Django 时，为什么 View 函数对 Todo Web 应用至关重要？',
 '常与 Postman 搭配使用的另一项技术是 OpenAPI 的 Swagger UI。调研 OpenAPI 的 Swagger 能做什么，以及它可以如何与 Postman 配合使用。',
 '调研如何使用 Postman 实现 API 自动化测试。说明自动化 API 测试为何有用。',
 '说明如何使用 React Native 和 Node 构建一个 Todo 移动应用。',
 '开发一个简单的 hello world Web 3.0 应用并将其部署到以太坊。按照本小节前面描述的步骤，在标准区块链平台之外，使用所建议的各种技术对你的应用进行优化。',
])

qpage('11-thought-provokers', '思考题', '思考题', [
 '假设我们是一家初创公司，正计划开发一款移动应用，利用用户手机麦克风监测睡眠中断（如打鼾、睡眠不安）。系统每天早上和晚上提示用户在手机上填写一份正念问卷，以便将睡眠中断与情绪关联起来。用户还可以在网站上查看报告。这家初创公司希望利用用户数据为用户推荐支持服务，并寻求与健康公司合作。基于此，你会如何建议该解决方案的架构设计？请绘制架构草图，列出你会考虑使用的技术、它们各自用在何处，以及选择这些技术的理由。',
 '你的同事需要一种有条理的方式来为团队任务排定优先级，希望安装一个 Todo Web 应用，但担心所需工作量。结合你使用 Bootstrap 和 Django 安装该 Todo Web 应用的经验，你会给他们什么建议？',
 '假设我们是一家初创公司，希望创建一组 Web 应用，并用一个可扩展的后端应用支撑多个前端应用。我们该如何设计自动化测试，以帮助后端应用实现可扩展？',
 '假设我们是一家以增长为目标的初创公司。新客户表示他们只使用苹果设备。我们该如何加快其前端 Web 应用的开发？',
 '假设我们是一家以增长为目标的初创公司。客户表示其业务涉及大量国际交易。我们如何利用以太坊区块链为客户节省交易费用？',
])

qpage('11-labs', '实验', '实验', [])

# 12-chapter-review (not on OpenStax live site; same sub-book-tree structure as other chapters)
slug = '12-chapter-review'
Z = {}
Z['title-' + slug] = '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">章节复习</span></h2>'
Z['blk-00001'] = '<h2 data-type="title">章节复习</h2>'
Z['blk-00002'] = ('<ul><li><a href="12-summary">小结</a></li><li><a href="12-key-terms">关键术语</a></li>'
 '<li><a href="12-review-questions">复习题</a></li><li><a href="12-conceptual-questions">概念题</a></li>'
 '<li><a href="12-practice-exercises">练习题</a></li><li><a href="12-problem-set-a">习题集 A</a></li>'
 '<li><a href="12-problem-set-b">习题集 B</a></li><li><a href="12-thought-provokers">思考题</a></li>'
 '<li><a href="12-labs">实验</a></li></ul>')
from s047_core import save2
en = json.load(open('data/books/%s/pages/%s.json' % (BOOK, slug), encoding='utf-8'))
for b in en['blocks']:
    assert b['id'] in Z, (slug, b['id'])
assert len(Z) == len(en['blocks'])
save2(slug, '章节复习', Z)
