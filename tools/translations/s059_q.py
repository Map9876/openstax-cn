# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, 'tools/translations')
from s059_parts import qpage, olmap
from s057_core import run2, block_map

qpage('12-conceptual-questions', '概念题', '概念题', [
 '为什么在云原生应用中高效分配资源服务很困难？',
 '为什么微服务架构更适应云架构？',
 '为什么云部署技术不断演进？请举例说明。',
 'BaaS 与 FaaS 有何区别？在 BaaS 语境下，FaaS 与无服务器是否等同？',
 '在我们构建的第一个示例云原生应用中，为每个微服务都创建了 Dockerfile 和 Kubernetes 清单文件。为什么这个应用需要这两个文件？各自用途是什么？',
 '聚焦 Kubernetes 清单文件，每个微服务有两个：部署清单文件和服务清单文件。这两类清单文件有何区别？各自用途是什么？',
 '在第二个示例中，配置了一台 AWS EC2 实例虚拟机，并执行了若干步骤来安装包管理工具（如 Homebrew、build-essentials）、Docker 引擎以及应用运行所需的其他依赖。为什么需要这些步骤？',
 '在第三个示例中，我们构建了两个 FaaS 函数并部署，组成云原生应用。将其与第一个示例对比：第一个示例构建了微服务并同样部署在 Azure 上。尽管云服务提供商在门户中提供编辑器，可直接在门户内实现和部署 FaaS 函数，但本例使用了构建工具 Maven 来构建 FaaS 函数代码并远程部署。这与第一个示例有何不同？第一个示例采用 PaaS 部署选项、第三个示例采用 FaaS 部署选项，这两种方法的主要差异是什么？',
])

qpage('12-practice-exercises', '练习题', '练习题', [
 '说明基于 Web 的云原生应用与传统 Web 应用的工作方式有何不同。',
 '给出一个实际解决方案实现的例子，以说明 SOA 与微服务之间的区别。',
 '说明 CI/CD 如何与其他 DevOps 工具结合，支持云原生应用的开发。',
 '说明 CaaS 部署的工作原理。',
 '给出一个实际解决方案部署的例子，以说明 PaaS 与 FaaS/无服务器之间的区别。',
 '说明 CI/CD 如何与其他 DevOps 工具结合，支持使用容器/CaaS、PaaS 或 FaaS 部署云原生应用。',
 'FaaS/无服务器被认为是一种部署技术；然而，由于似乎需要以不同方式编写代码以将服务指定为函数，为什么 FaaS/无服务器不被视为一种独立的架构风格？',
 '按照 AWS 教程，在 AWS 中<a href="https://openstax.org/r/76bldserapp" rel="noopener nofollow" target="_blank" aria-label="前往构建无服务器应用">构建一个无服务器应用</a>。',
 '按照 Google Cloud 教程，在 Google Cloud 中<a href="https://openstax.org/r/76bldservfunc" rel="noopener nofollow" target="_blank" aria-label="前往构建无服务器函数">构建无服务器函数</a>。',
 '按照 Google Cloud 教程，<a href="https://openstax.org/r/76bldcontapp" rel="noopener nofollow" target="_blank" aria-label="前往构建容器化应用">构建一个使用消息服务接收事件的容器化应用</a>。',
])

qpage('12-problem-set-a', '习题集 A', '习题集 A', [
 '阅读这篇<a href="https://openstax.org/r/76artmicroserv" rel="noopener nofollow" target="_blank" aria-label="前往关于微服务的开创性文章">关于微服务的开创性文章</a>，并根据其内容汇报其优缺点。',
 '演示如何运用<a href="https://openstax.org/r/7612factapp" rel="noopener nofollow" target="_blank" aria-label="前往十二要素应用原则">十二要素应用原则</a>来开发云原生应用。',
 '阅读这篇<a href="https://openstax.org/r/76artservnoarc" rel="noopener nofollow" target="_blank" aria-label="前往关于无服务器架构的文章">关于无服务器架构的文章</a>，并根据其内容汇报 FaaS/无服务器的优缺点。',
 '<p>阅读这篇<a href="https://openstax.org/r/76artdocFaaS" rel="noopener nofollow" target="_blank" aria-label="前往记录 FaaS/无服务器部署若干用例的文章">记录 FaaS/无服务器部署若干用例的文章</a>，思考何时使用该技术。在互联网上做一些调研，补充更多用例，论证为何选择 FaaS/无服务器部署技术，而非容器/CaaS 或 PaaS。</p>',
 '在第一个示例中，你使用了 Kubernetes，需要创建部署清单文件和服务清单文件。这些清单文件都是 YAML 文件。阅读这份<a href="https://openstax.org/r/76IBMtut" rel="noopener nofollow" target="_blank" aria-label="前往 IBM 教程">IBM 教程</a>，加深你对 YAML 文件结构的理解。',
 '按照这份<a href="https://openstax.org/r/76tut1kuber" rel="noopener nofollow" target="_blank" aria-label="前往 IBM 教程">IBM 教程</a>或这份<a href="https://openstax.org/r/76tut2kuber" rel="noopener nofollow" target="_blank" aria-label="前往 IBM 教程">IBM 教程</a>，在 Kubernetes 中创建并部署一个应用。',
])

qpage('12-problem-set-b', '习题集 B', '习题集 B', [
 '任选一个单体应用，将其改造为微服务架构。',
 '实际演示如何使用 <a href="https://openstax.org/r/76chaosmonk" rel="noopener nofollow" target="_blank" aria-label="前往 Chaos Monkey">Chaos Monkey</a> 测试你选择的一个云原生应用。按照 <a href="https://openstax.org/r/76chaosmtut" rel="noopener nofollow" target="_blank" aria-label="前往 Chaos Monkey 安装教程">Chaos Monkey 安装教程</a>操作，并参考 <a href="https://openstax.org/r/76chaosmdoc" rel="noopener nofollow" target="_blank" aria-label="前往 Chaos Monkey 文档">Chaos Monkey 文档</a>完成本题。',
 '说明 IaC 在实际云原生应用开发场景中如何使用。',
 '使用 VMWare Tanzu 部署一个简单的云原生应用。记录你的步骤，并将其与前面某题中不使用 VMWare Tanzu、通过 PaaS 部署简单应用的步骤进行比较。',
 '获取这个面向订单资源的 <a href="https://openstax.org/r/76RESTmicro" rel="noopener nofollow" target="_blank" aria-label="前往 RESTful 微服务">RESTful 微服务</a>的后端实现代码（Python），并将该云原生应用部署到你选择的公有云（即 AWS、GCP、IBM Cloud 或 Microsoft Azure 之一）上。',
 '按照这份 IBM 教程<a href="https://openstax.org/r/76kubclust" rel="noopener nofollow" target="_blank" aria-label="前往了解 Kubernetes 集群工作原理">了解 Kubernetes 集群的工作原理</a>，对部署在 Kubernetes 中的应用进行调试和日志记录。',
 '微服务常利用消息流与消息代理在系统中实时共享数据。调研并解释此类工具的基本操作，以及它们如何应用于微服务应用。',
])

qpage('12-thought-provokers', '思考题', '思考题', [
 '假设我们是一家初创公司，100% 致力于利用创新技术促进业务增长。请描述它如何最好地利用云原生应用开发来创造能够带来收益的产品或服务。给出具体示例，并说明该初创公司如何确保所形成业务的可扩展性（即在客户数量增长的同时，持续维持经营成本）。',
 '假设我们是一家初创公司，100% 致力于利用创新技术促进业务增长。请描述它如何最好地利用云部署技术来创造能够带来收益的产品或服务。给出具体示例，并说明该初创公司如何确保所形成业务的可扩展性（即在客户数量增长的同时，持续维持经营成本）。',
])

qpage('12-labs', '实验', '实验', [])

# 12-review-questions: mixed stems and answer lists
slug = '12-review-questions'
Z = {}
t = block_map(slug)['title-' + slug]['en']
Z[slug and 'title-' + slug] = t.replace('Review Questions', '复习题')
Z['blk-00001'] = '<h3 data-type="title"><span class="os-text">复习题</span></h3>'
stems = {
 'blk-00003': '云原生开发的四项关键原则中，应采用哪种架构？',
 'blk-00007': '云原生开发的四项关键原则之一是什么？',
 'blk-00011': '单体架构与微服务架构有何区别？',
 'blk-00015': '单体中的组件与微服务中的组件有何区别？',
 'blk-00019': '“为资源之间提供标准，使其能够通过 Web 相互通信的架构风格”定义的是哪个术语？',
 'blk-00023': 'SOA 与微服务有何区别？',
 'blk-00025': '云原生应用有哪些特征？',
 'blk-00027': '云原生应用有哪些优势？',
 'blk-00029': '云原生应用开发有哪些最佳实践？',
 'blk-00031': '用于开发云原生应用的工具分为哪些类别？',
 'blk-00033': 'NIST 定义的云服务模型的一个例子是什么？',
 'blk-00037': 'NIST 定义的云部署模型的一个例子是什么？',
 'blk-00041': '哪种服务通过将中间件、语言运行时和工具预打包为容器，提供对云托管平台的按需访问，以开发、运行和管理应用？',
 'blk-00045': '专门面向使用基于容器的虚拟化高效部署、运行、扩缩和管理单个应用的一类 IaaS，其术语是什么？',
 'blk-00049': '什么是高性能计算？',
 'blk-00053': '云服务模型、云部署模型与云部署技术之间有何关系？',
 'blk-00055': '指出并说明当前使用的四种 IaaS 部署选项。',
 'blk-00057': 'Unikernel 与虚拟机有何区别？',
 'blk-00059': 'PaaS 与 FaaS 部署选项有何区别？',
 'blk-00061': '可用于部署云原生应用的四种部署选项是什么？',
 'blk-00063': 'IaaS、PaaS 和 FaaS 部署的哪些方面可以自动化，以及如何自动化？',
 'blk-00065': '列出五类用于自动化云部署的工具。',
 'blk-00067': '有哪些用于自动化云部署的 DevOps 工具？',
 'blk-00069': '选择云部署技术时的关键考量是什么？',
 'blk-00071': '什么是云混搭，部署云混搭时需要考虑哪些具体问题？',
 'blk-00073': '什么是对象关系映射？',
 'blk-00077': '如果微服务已经有主机名和端口，为什么还需要入口控制器（ingress controller）？',
 'blk-00081': '什么是 AWS 门户？',
 'blk-00085': '什么是 Kubectl，它用于做什么？',
 'blk-00089': '哪个应用是用于生成容器的工具？',
 'blk-00093': 'Kuard 应用提供什么信息？',
 'blk-00095': '在我们构建的 FaaS 示例中，事件总线的作用是什么？为什么需要创建它？',
 'blk-00097': '应用映射（application map）的作用是什么？',
}
for bid, zh in stems.items():
    Z[bid] = '<div data-type="question-stem">%s</div>' % zh
Z.update(olmap(slug, {
 'blk-00005': ['单体程序', '模型—视图—控制器（MVC）', '微服务', '事件驱动'],
 'blk-00009': ['采用单体架构，确保所有业务功能都包含在软件中。',
               '采用瀑布式方法论，确保应用在初次部署前满足所有系统需求。',
               '使用容器封装并隔离微服务以便部署。',
               '使用可同时在 Windows 和 Linux 环境中运行的语言。'],
 'blk-00013': ['在单体架构中，能力是松耦合的，而在微服务架构中，组件是紧耦合的。',
               '在单体架构中采用瀑布式软件方法论，而微服务采用敏捷软件方法论。',
               '单体架构是最流行的云应用架构，而微服务是最流行的桌面应用架构。',
               '在单体架构中，应用被构建为统一单元以执行多项业务功能且自包含；而在微服务架构中，应用被拆分为执行单一业务功能的小型独立组件或服务。'],
 'blk-00017': ['单体中的组件通常是编译并链接进单个程序或进程的库；微服务组件是“进程外”组件，通过 Web 服务请求或 RPC 进行通信。',
               '单体中的组件是单独的类；微服务中的组件是系统资源。',
               '单体中的组件是在后台运行的小型独立可执行文件，主程序可调用它们；微服务中的组件是主程序在构建时编译并链接的库。',
               '单体中的组件是静态库，总是在构建时链接；微服务中的组件是动态库，总是在运行时链接。'],
 'blk-00021': ['远程过程调用（RPC）', '表述性状态转移（REST）', '面向服务的架构（SOA）', '企业服务总线（ESB）'],
 'blk-00035': ['基础设施即服务（IaaS）', '单体服务', '微服务', '函数即服务（FaaS）'],
 'blk-00039': ['家庭云', '私有云', '商业云', 'AWS 云'],
 'blk-00043': ['基础设施即服务（IaaS）', '平台即服务（PaaS）', '软件即服务（SaaS）', '函数即服务（FaaS）'],
 'blk-00047': ['容器即服务（CaaS）', '后端即服务（BaaS）', '无服务器计算', '云混搭'],
 'blk-00051': ['采用先进尖端硬件技术的超级计算机', '具有多个处理器的计算机', '计算与内存密集型的程序或工作负载',
               '采用多线程执行并行计算以更快运行的程序'],
 'blk-00075': ['容纳云解决方案中相关资源的容器', '将编程语言中的数据对象转换为数据库中表的技术',
               '使数据对象能够绘制在前端地图上进行展示的工具',
               '允许使用散列表查找哪个微服务包含哪些函数调用的软件资源'],
 'blk-00079': ['入口控制器将微服务暴露给外部世界，使其能够接收来自客户端的请求。',
               '入口控制器负责报告系统健康状况以及哪些微服务正在运行。',
               '入口控制器负责确保客户端调用正确的微服务。',
               '入口控制器负责执行进出微服务的数据传输。'],
 'blk-00083': ['亚马逊云计算平台，提供广泛的服务，使客户能够在云端构建、部署和管理应用与服务',
               '用于在 MacOS 和 Linux 操作系统上安装和管理软件包的开源包管理系统',
               '用于管理亚马逊云服务的命令行界面',
               '基于 Web 的控制台，客户可借此管理云服务与订阅'],
 'blk-00087': ['它是一个命令行界面工具，用于与 Kubernetes 集群交互。',
               '它是用于在 MacOS 和 Linux 操作系统上安装和管理软件包的开源包管理系统。',
               '它是突出展示已公开应用指标的基础仪表板。',
               '它是 Kubernetes 的开源 Web 界面，用于检查 Kubernetes 集群及其中部署的应用。'],
 'blk-00091': ['Homebrew', 'Octant', 'Docker Engine', 'Function App'],
}))
run2(slug, '复习题', Z)
