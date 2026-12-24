# -*- coding: utf-8 -*-
"""Translate the large section body nested inside fig-00003 of 12.1."""
import sys, re, json
sys.path.insert(0, 'tools/translations')
from s046_core import finish_one

BOOK = 'introduction-computer-science'
SLUG = '12-1-introduction-to-cloud-native-applications'
ATTR = '（来源：Copyright Rice University, OpenStax，CC BY-NC-SA 4.0 许可）'

# Paragraph translations keyed by para id (76 paragraphs)
P = {
'para-00010': '这些是高度相互依赖的软件组件，它们使用共享库。对任一组件的更改都需要了解其他组件对这些共享库的需求；随着时间推移，此类更改可能破坏组件之间的依赖关系。各组件还依赖于特定的编程语言与框架，新组件必须用与现有组件相同的语言和框架实现。',
'para-00011': '单体应用的其他挑战包括管理增长与确保可扩展性。随着时间推移，为满足最终用户需求而不断添加新功能，单体变得越来越大、越来越难管理；部署单体也变得困难，因为需要付出更多 effort 才能使其稳定并顺畅运行。随着规模增长，扩缩单体同样愈发困难。例如，在假日销售激增期间，若要在单体中增加支付系统处理能力，就必须部署整个应用的另一个实例，为此还要增加服务器与负载均衡器。',
'para-00012': '相比之下，微服务架构由小型、松耦合的服务组成，这些服务独立运行并通过网络连接。遵循微服务架构的应用包含一组模块化组件，它们独立运行并提供定义良好的 API 以促进与其他服务的通信。微服务不是让所有业务能力共享一个数据库，而是让每个微服务管理自己的数据存储，从而实现解耦与独立演进。',
'para-00013': '若把前面讨论的示例单体应用改用微服务架构实现，其每个组件（即库存系统、购物车服务、支付系统与报表系统）都将成为一个独立的微服务。这些微服务各自运行在独立容器中，并通过 API 通信。图 12.6 展示了采用微服务架构设计的应用。',
'para-00014': '微服务架构中的组件彼此独立。可更改单个微服务而不影响其他微服务；若某个微服务发生故障，应用其余部分不受影响。',
'para-00015': '微服务也与编程语言和框架无关。新微服务可采用不同的编程语言或框架。例如，负责库存系统的团队可以选择与支付系统实现不同的语言或框架。基于微服务架构也更容易扩展或扩缩。',
'para-00016': '可独立于其他微服务向单个微服务添加新功能，使团队能更快迭代并为最终用户创造价值。微服务也可独立扩缩，如图 12.7 所示。在销售快速增长的假日季，可迅速为支付系统微服务增加能力，而不影响购物车、库存或报表微服务。',
'para-00017': '总之，单体以高度依赖的方式将所有能力捆绑在一起，并要求它们使用相同的编程语言与框架。单体更难增长与扩展，因为必须将整个应用部署为第二个实例。相比之下，以微服务为中心的应用将各项能力置于独立的微服务中，这些微服务可独立部署、用不同语言与框架实现，并按需扩缩。',
'para-00018': '文章《Microservices》讨论了微服务架构相对于单体架构的特征。',
'para-00019': '使用组件构建应用是一种理想做法。对于单体而言，这通常通过把库作为组件并在编译/构建时组合来实现；而在微服务架构中，组件以独立服务形式实现并通过网络交互，如图 12.8 所示。',
'para-00020': '如前所述，以微服务为中心的应用所使用的服务可独立部署，因此对任一服务的更改不会影响其他服务。使用<span data-type="term" id="term-00018" group-by="W">Web 服务</span>（可通过互联网作为资源提供的软件单元）与<span data-type="term" id="term-00019" group-by="r">远程过程调用（RPC）</span>（程序通过网络访问其他程序服务所用的请求—响应协议）可以更容易实现这一点。',
'para-00021': '使用服务的一个挑战是改变组件之间的职责分配。当服务由多个组件共享，或某个服务包含需要拆分的业务逻辑时，这一点尤其困难。',
'para-00022': '微服务架构并非首个利用自包含组件实现独立业务功能的架构风格。<span data-type="term" id="term-00020" group-by="s">面向服务的架构（SOA）</span>要求符合规范的应用构造为离散、可复用且可互操作的服务，并通过<span data-type="term" id="term-00021" group-by="e">企业服务总线（ESB）</span>通信。服务、ESB 与应用服务器发布并消费由契约定义的服务。',
'para-00023': '企业服务总线（ESB）在交互的服务提供者与服务消费者之间实现类似总线的通信系统。服务、ESB 与业务流程通过共享通信基础设施集成，使不同系统能够互操作。',
'para-00024': '与 SOA 中的服务不同，微服务通常通过 HTTP 实现的轻量级 REST 协议以无状态方式相互通信。此外，每个微服务拥有自己的数据存储，而 SOA 常共享集中式数据层。',
'para-00025': '如第 9 章《软件工程》与第 10 章《企业架构与解决方案架构管理》所述，架构风格、架构模式与设计原则为构建满足业务与技术需求的系统提供了结构化方法。',
'para-00026': '微服务设计模式的一个例子是“前端后端（BFF）微服务设计模式”。4 该模式为不同客户端（如 Web 与移动应用）提供专门的后端服务，以优化各自的数据聚合与 API 调用。',
'para-00027': '除优化<span data-type="term" id="term-00022" group-by="A">API 网关</span>外，所采用的微服务架构还能为云原生应用的每项服务高效分配资源。API 网关在客户端应用与微服务之间路由流量，并常负责认证、限流与监控。',
'para-00028': '微服务增强了开发团队利用分布式开发的能力。由于微服务可并行开发，开发时间得以缩短；不同团队可独立负责各自服务，并使用最适合该服务功能的技术栈。',
'para-00029': '某些微服务可能需要访问其他微服务才能提供特定应用功能，这会在微服务之间产生依赖。必须仔细管理这些依赖，以避免紧密耦合削弱微服务架构的优势。',
'para-00030': '另一类依赖是数据共享：某个微服务可能需要访问另一个微服务管理的数据。数据共享带来的问题包括数据一致性、所有权与并发更新；通常更推荐让每个微服务拥有自己的数据，并通过 API 暴露所需操作。',
'para-00031': '基于微服务的应用由若干需要相互通信的微服务组成。微服务运行在容器化环境中，常由编排平台调度。服务之间通过定义良好的 API 与消息机制交互，以支持独立部署与扩缩。',
'para-00032': '微服务可能为满足新需求或解决设计问题而更新。依赖旧版本微服务的其他微服务可能受到影响，因此必须采用版本管理策略并保持向后兼容，例如同时运行多个版本并逐步迁移调用方。',
'para-00033': '测试微服务可能更具挑战性，尤其是集成测试与端到端测试。应用中单笔事务可能跨越多个微服务与数据存储，需要专门的环境、契约测试与分布式追踪来定位问题。',
'para-00034': '各种工具与/或框架可帮助实现微服务测试自动化，例如 Selenium 自动化测试，以及针对 API 契约与服务间交互的测试工具。',
'para-00035': '微服务是分布式系统，因此传统日志记录在确定哪个微服务发生故障时往往无效。随着微服务数量增加，需要集中式、结构化的日志记录，并为请求附加关联标识以便跨服务追踪。',
'para-00036': '通过本地集成开发环境（IDE）进行远程调试无法轻松跨多个微服务工作。IDE 为开发者提供源代码编辑器、构建自动化工具与调试器等资源，但在分布式环境中还需配合日志、指标与追踪工具。',
'para-00037': '单体应用的部署看似不那么复杂，因为它仅限于单一部署单元。相比之下，基于微服务的应用由许多独立部署的单元组成，需要自动化部署、服务发现与编排工具来管理各微服务实例。',
'para-00038': '由于微服务之间存在相互依赖，某个微服务因更新或故障产生的停机可能引发对其他微服务的级联故障。因此必须设计容错机制，如超时、熔断、重试与降级，并借助监控快速发现问题。',
'para-00039': '云原生应用利用云计算框架在云端实现一组松耦合的微服务。云原生架构通常包含云基础设施、调度与编排层，以及运行云原生应用与服务的运行时环境。',
'para-00040': '图 12.11 所示的云基础设施由云计算平台提供。云计算平台还提供调度与编排层，负责管理云资源的分配、容器部署与微服务扩缩。',
'para-00041': '最后是云原生应用与运行时环境，云原生应用在其中运行。云原生架构利用商品化基础设施，通过容器化、微服务、API 与 DevOps 实践，实现快速交付与弹性扩展。',
'para-00042': '云原生应用应设计为包含标准化日志记录，并支持可与标准日志目录关联的事件。通过标准化日志与指标，运维团队能够监控各微服务的运行状况并快速扩展或恢复服务。',
'para-00043': '图 12.12 展示了一个基于 Web 的云原生“Web 原生”架构示例。该云原生应用由若干微服务组成，这些微服务部署在容器中，并由 Kubernetes 等编排平台管理。',
'para-00044': '其中一个微服务将其状态存储在分布式 Redis 缓存中；API 网关用于在客户端应用与微服务之间路由流量。最重要的是，该架构能够随需求变化独立扩缩各微服务，并利用云平台提供的弹性能力。',
'para-00045': '云原生应用如今在业界得到广泛应用。尤其是 Netflix、Uber 与微信等公司，通过云原生系统向大量用户提供服务，展示了微服务、容器与自动化交付带来的可扩展性与韧性。',
'para-00046': '如前所述，与基于云的应用相比，云原生应用充分利用云的固有特性，如资源池化、按需自助服务、自动化、可扩展性与快速弹性，从而实现更高的敏捷性与效率。',
'para-00047': '如前所述，微服务基于一种软件架构模式：将对应单体应用的每项功能放入各自独立的服务中。每个服务可独立开发、部署与扩缩，并通过 API 通信。',
'para-00048': '当某项能力承受过高负载时，微服务也可独立于其他微服务进行扩缩。这降低了与扩展整个单体应用相关的时间与成本。',
'para-00049': '微服务还是分布式的且松耦合，因而更易于迭代。由于微服务相互独立、仅通过 API 通信，一个服务的技术选择与发布节奏不会直接束缚其他服务。',
'para-00050': '编程语言与框架的选择基于最适合该微服务所提供功能的技术方案。云原生应用具有可移植性，可跨不同云平台与本地环境部署，前提是采用容器与标准化接口。',
'para-00051': '容器是标准化的软件单元，在逻辑上隔离应用，使其能够独立于物理资源运行。将软件打包为容器的过程称为<span data-type="term" id="term-00023" group-by="c">容器化</span>，它把应用代码、运行时、库与依赖封装在一起。',
'para-00052': '容器通过简化构建、测试与部署来提升 DevOps 的效率与成效；它们还提供一致的生产环境，减少“在我机器上能运行”式问题，并加快从开发到上线的交付速度。',
'para-00053': '图 12.13 展示了生产环境中的容器如何运行在具备容器化平台的任意计算资源上。容器体积小、启动快，因此具备良好的可扩展性，可在不同环境之间快速迁移。',
'para-00054': '容器是<span data-type="term" id="term-00024" group-by="c">容器镜像</span>的实例。容器镜像表示一种二进制状态，通过将应用及其依赖“分层”叠加在操作系统所需二进制文件与库“层”之上构建而成，镜像各层之间为父子关系。',
'para-00055': '这种分层结构的一个优势是可在不同层级共享镜像。例如，若要运行 Django Web 应用，可在通用操作系统层之上叠加 Python 运行时层与应用层，多个应用复用相同基础层可节省存储与下载时间。',
'para-00056': '相互依赖的微服务使用定义良好的 API 通信。这些 API 帮助配置基础设施层，促进跨服务与跨环境资源共享，同时保持各服务的封装性。',
'para-00057': '如前所述，云计算框架的调度与编排层管理部署微服务的容器。随着应用增长，编排工具自动决定容器在哪些节点上运行，并在节点故障时重新调度。',
'para-00058': '随着微服务对计算资源的消耗增加，系统会添加更多资源，编排工具开始调度并扩展额外容器实例；当需求下降时，则回收多余实例以优化成本。',
'para-00059': '<span data-type="term" id="term-00025" group-by="D">DevOps</span> 是将敏捷软件开发与 IT 运营相结合的方法论，以更快交付更高质量的软件。由于 DevOps 与云原生应用都强调自动化、协作与持续交付，二者天然契合。',
'para-00060': '使用 DevOps 流水线将应用迁移到微服务架构，可实现自动化、规范性与可重复性，同时缩短变更从提交到上线的周期并降低人为错误。',
'para-00061': '图 12.17 展示了<span data-type="term" id="term-00026" group-by="c">持续集成与持续交付（CI/CD）</span>：一组 DevOps 运营原则，使开发团队能专注于快速、频繁地将新代码集成进开发中的应用，并快速、频繁地交付或部署新迭代。',
'para-00062': '云原生应用通过扩缩微服务来利用云的弹性。需要更多资源的微服务可按需扩展，需求回落后再缩减；编排平台自动完成资源分配与实例增减。',
'para-00063': '云原生应用的设计与构建旨在利用云的速度与效率。它们高度可扩展、易于管理、具备韧性，并支持频繁可靠的发布。',
'para-00064': '设计云原生应用的最佳实践基于 DevOps 的卓越运营原则，以确保及时交付高质量软件，包括自动化部署、全面监控、标准化日志、可回滚的增量发布以及基础设施即代码。',
'para-00065': '所有云原生应用设计都应考虑应用如何构建、如何衡量性能，以及团队如何培育持续改进文化；同时应把安全、合规与成本纳入设计与运维全过程。',
'para-00066': '虽然云原生应用在全球范围内部署使用，但仍必须遵守特定的国际化（I18N）与本地化（L10N）要求，以支持不同语言、区域格式、时区与数据驻留法规，从而促进全球可用性与合规。',
'para-00068': '云原生应用开发过程会使用多种工具，它们共同构成开发技术栈。以下工具通常出现在云原生应用开发环境中：',
'para-00069': '<span data-type="term" id="term-00027" group-by="D">Docker</span> 是开源平台，使用通用操作系统创建、部署和管理容器；它隔离资源，使多个容器能够无争用共享同一操作系统。',
'para-00070': '要使用 Docker 部署应用，典型的第一步是创建 Dockerfile。Dockerfile 是包含构建 Docker 镜像指令的文本文档，指定基础镜像、依赖安装、文件复制与启动命令。',
'para-00071': '<span data-type="term" id="term-00028" group-by="K">Kubernetes</span> 是开源编排平台，用于自动部署、扩缩和管理基于容器的工作负载。Kubernetes 集群由控制平面与若干工作节点组成。',
'para-00072': '工作负载指运行在 Kubernetes 上的应用。Kubernetes 主节点包含控制平面，其中包括 API 服务器、调度器、控制器管理器与 etcd 等关键组件，负责维护集群期望状态。',
'para-00073': 'Kubernetes 主节点由多个组件构成，其中 Kubernetes API 服务器在管理基于容器的工作负载方面发挥关键作用；它暴露集群 API，供kubectl、控制器与各节点通信。',
'para-00074': '要在 Kubernetes 环境中部署云原生应用，需从注册表拉取微服务容器镜像并部署到 Pod 中。<span data-type="term" id="term-00029" group-by="P">Pod</span> 是在 Kubernetes 集群工作节点中运行容器的小型逻辑单元，同一 Pod 中的容器共享网络与存储卷。',
'para-00075': '服务发现是 Kubernetes 平台提供的另一项重要服务。随着 Pod 的添加与复制，系统为其提供内部 IP 地址，并通过 Kubernetes Service 为一组 Pod 提供稳定访问入口与负载均衡。',
'para-00076': '鉴于容器化与容器编排工具众多，是什么让 Docker 与 Kubernetes 获得广泛采用？原因在于二者提供了开放标准、庞大生态、良好可移植性以及自动化部署与扩缩能力，成为云原生基础设施的事实标准。',
'para-00078': '<span data-type="term" id="term-00030" group-by="T">Terraform</span> 是开源基础设施即代码（IaC）工具，用于构建、更新和版本化云端与本地资源。其用例包括管理 Kubernetes 集群、网络、存储与访问权限。',
'para-00079': '<span data-type="term" id="term-00031" group-by="G">GitLab</span> 是基于云的 DevOps 平台，用于监控、测试与部署应用代码；它包含云端 Git 仓库以及 CI/CD、问题跟踪与安全管理等功能。',
'para-00080': 'OpenShift 是 Red Hat 的云应用平台，包含若干容器化软件产品，其中 OpenShift Container Platform 基于 Kubernetes 运行，并提供开发者工具、内置 CI/CD 与企业级安全特性。',
'para-00081': 'VMWare 的云应用软件 <span data-type="term" id="term-00032" group-by="T">Tanzu</span>（前身为 Cloud Foundry）是模块化应用平台，提供丰富的开发者工具与预铺好的生产路径，以便在任意合规公有云或本地 Kubernetes 集群上快速安全地构建与部署应用。',
'para-00082': 'Node 是开源、跨平台的服务器端 JavaScript 运行时环境，可用于用 JavaScript 开发服务器端工具与应用，在云原生开发中常用于构建微服务与 API 网关。',
'para-00083': '这份云原生技术路线图（Cloud Native Trail Map）展示了如何使用各种开源工具开发云原生应用。',
'para-00084': '近年来云原生应用的使用不断增加，并被视为软件开发的未来。云原生计算基金会（CNCF）等组织维护着丰富的开源工具生态，推动云原生实践标准化。',
'para-00085': '云原生应用解决了云计算的一些固有问题。云原生方法已成为企业架构的新标准：它以微服务、容器、动态编排与 DevOps 自动化为核心，使组织能够更快、更可靠地交付软件。',
'para-00086': '尽管如此，上云以提升运营效率也带来一系列挑战，包括架构改造、安全与合规、成本控制、运维复杂度以及组织文化转型。我们前面也指出了云原生应用开发面临的部分挑战。',
'para-00087': '人们每天都使用大量基于微服务的 Web 应用。例如，天气应用通常调用若干 Web 服务，这些服务再访问分布在不同云区域的微服务与数据源，组合出完整的用户界面与数据。',
}
for k in P:
    P[k] = P[k].replace(' effort ', ' 工作量 ')
    P[k] = re.sub(r'>Figure (12\.\d+)', r'>图 \1', P[k])
    P[k] = re.sub(r'(<a[^>]*aria-label=")View Figure (12\.\d+)([^"]*")', r'\1查看图 \2\3', P[k])
    P[k] = re.sub(r'Figure (12\.\d+)', r'图 \1', P[k])
    P[k] = re.sub(r'>Table (12\.\d+)', r'>表 \1', P[k])

H = {
 'Link to Learning': '拓展学习',
 'Components vs. Services': '组件与服务的对比',
 'SOA vs. Microservices': 'SOA 与微服务的对比',
 'Microservices Architecture and Cloud-Native Applications': '微服务架构与云原生应用',
 'Microservices Challenges': '微服务面临的挑战',
 'Building Microservices': '构建微服务',
 'Microservices Connectivity': '微服务连接',
 'Versioning of Microservices': '微服务的版本管理',
 'Testing Microservices': '测试微服务',
 'Logging Microservices': '微服务日志记录',
 'Debugging Microservices': '微服务调试',
 'Deployment of Microservices': '微服务部署',
 'Monitoring Microservices': '微服务监控',
 'Cloud-Native Application Architecture': '云原生应用架构',
 'Sample Web-Native Architecture': 'Web 原生架构示例',
 'Industry Spotlight': '行业聚焦',
 'Cloud-Native Application in Industry': '行业中的云原生应用',
 'Features of Cloud-Native Applications': '云原生应用的特征',
 'Microservices-Based Applications': '基于微服务的应用',
 'Best-Suited Languages and Frameworks for Microservices': '最适合微服务的语言与框架',
 'Container-Based Framework': '基于容器的框架',
 'API-Based Framework': '基于 API 的框架',
 'Dynamically Orchestrated Framework': '动态编排框架',
 'Agile DevOps and Automation using CI/CD': '使用 CI/CD 实现敏捷 DevOps 与自动化',
 'Elastic–Dynamic Scale-Up/Down': '弹性动态扩缩',
 'Benefits of Cloud-Native Applications': '云原生应用的优势',
 'Best Practices for Cloud-Native Application Development': '云原生应用开发的最佳实践',
 'Global Issues in Technology': '技术中的全球议题',
 'Local and International Implications of Cloud Applications': '云应用的本地与国际影响',
 'Tools for Cloud-Native Application Development': '云原生应用开发工具',
 'Are Docker and Kubernetes Too Broad?': 'Docker 与 Kubernetes 是否过于宽泛？',
 'Terraform': 'Terraform',
 'GitLab and GitHub CI/CD': 'GitLab 与 GitHub CI/CD',
 'Red Hat OpenShift': 'Red Hat OpenShift',
 'Tanzu': 'Tanzu',
 'Node': 'Node',
 'The Future of Cloud-Native Applications': '云原生应用的未来',
 'Everyday Life and Microservices': '日常生活与微服务',
 'Footnotes': '脚注',
 'Link to Learning': '拓展学习',
}
CAP = {
 'fig-00004': '采用单体架构设计的应用在用户量增长时进行扩缩。',
 'fig-00005': '采用微服务架构设计的应用。',
 'fig-00006': '微服务架构中的组件彼此独立。可更改单个微服务而不影响其他微服务。',
 'fig-00007': '可独立于其他微服务向单个微服务添加功能并按需扩缩。',
 'fig-00008': '单体架构中的组件通过共享库访问，而微服务架构中的组件通过 API 访问。',
 'fig-00009': '云原生应用架构包括云基础设施、调度与编排层，以及云原生应用与运行时环境。',
 'fig-00010': '基于 Web 的云原生“Web 原生”架构示例。',
 'fig-00011': '容器化、编排与 DevOps 协同支撑云原生应用。',
 'fig-00012': '容器镜像的分层结构。',
 'fig-00013': '生产环境中的容器可运行在具备容器化平台的任意计算资源上。',
 'fig-00014': '持续集成与持续交付（CI/CD）流水线。',
 'fig-00015': 'Kubernetes 集群的架构。',
 'fig-00016': '云原生技术路线图。',
 'fig-00017': '云原生应用的未来发展方向。',
}
ALT = {
 'fig-00004': '显示单体应用随负载增长而扩展为多个实例的图示。',
 'fig-00005': '显示用户界面、业务逻辑（库存系统、购物车服务、支付系统、报表系统）与数据访问层的图示。',
 'fig-00006': '显示微服务架构中各组件相互独立的图示。',
 'fig-00007': '显示单个微服务可独立添加功能与扩缩的图示。',
 'fig-00008': '对比单体架构共享库访问与微服务架构 API 访问的图示。',
 'fig-00009': '显示云基础设施、编排层与云原生应用运行时环境的分层图示。',
 'fig-00010': '显示 Web 原生云原生架构中微服务、API 网关与缓存的图示。',
 'fig-00011': '显示容器、编排与 DevOps 关系的图示。',
 'fig-00012': '显示容器镜像父子层级结构的图示。',
 'fig-00013': '显示容器在任意具备容器化平台的计算资源上运行的图示。',
 'fig-00014': '显示 CI/CD 各阶段的图示。',
 'fig-00015': '显示 Kubernetes 主节点与工作节点组件的图示。',
 'fig-00016': '显示云原生技术路线图各工具的图示。',
 'fig-00017': '显示云原生应用未来发展方向的图示。',
}

def translate_body():
    p = 'data/books/%s/pages/%s.json' % (BOOK, SLUG)
    d = json.load(open(p, encoding='utf-8'))
    b = next(x for x in d['blocks'] if x['id'] == 'fig-00003')
    z = b['zh']
    # 1. paragraph translations by <p id="para-NNNNN">...</p>
    for m in re.finditer(r'<p id="(para-\d+)"[^>]*>([\s\S]*?)</p>', z):
        pid = m.group(1)
        if pid in P:
            z = z.replace(m.group(0), '<p id="%s">%s</p>' % (pid, P[pid]), 1)
    # 2. headings
    def tr_heading(m):
        tag, inner = m.group(1), m.group(2)
        txt = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', inner)).strip()
        if txt in H:
            z = re.sub(r'(<span[^>]*class="os-text"[^>]*>)[^<]*(</span>)',
                       lambda mm: mm.group(1) + H[txt] + mm.group(2), m.group(0), count=1)
            z = re.sub(r'(<span[^>]*class="os-subtitle-label"[^>]*>)[^<]*(</span>)',
                       lambda mm: mm.group(1) + H[txt] + mm.group(2), z, count=1)
            return z
        if txt in H:
            z = re.sub(r'(<span[^>]*class="os-text"[^>]*>)[^<]*(</span>)',
                       lambda mm: mm.group(1) + H[txt] + mm.group(2), m.group(0), count=1)
            z = re.sub(r'(<span[^>]*class="os-subtitle-label"[^>]*>)[^<]*(</span>)',
                       lambda mm: mm.group(1) + H[txt] + mm.group(2), z, count=1)
            z = re.sub(r'(<span[^>]*class="os-title-label"[^>]*>)[^<]*(</span>)',
                       lambda mm: mm.group(1) + H[txt] + mm.group(2), z, count=1)
            if z == m.group(0):
                z = re.sub(r'(<h[345][^>]*>)[^<]*(</h[345]>)', lambda mm: mm.group(1) + H[txt] + mm.group(2), z, count=1)
            return z
        return m.group(0)
    def tr_heading2(m):
        tag, inner = m.group(1), m.group(2)
        txt = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', inner)).strip()
        if txt in H:
            return re.sub(r'(<h[345][^>]*>)[\s\S]*?(</h[345]>)',
                          lambda mm: mm.group(1) + H[txt] + mm.group(2), m.group(0), count=1)
        return m.group(0)
    z = re.sub(r'<(h[345])[^>]*>([\s\S]*?)</\1>', tr_heading2, z)
    # 3. figure captions & alt text for embedded figures
    for fid in CAP:
        if fid not in ALT: continue
        fm = re.search(r'<figure data-id="%s"[\s\S]*?</figure>' % fid, z)
        if not fm: continue
        frag = fm.group(0)
        frag = frag.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
        frag = re.sub(r'aria-label="Click to enlarge image of ([^"]+)"', r'aria-label="点击放大图片：\1"', frag)
        mc = re.search(r'(<span class="os-caption">)([\s\S]*?)(</span>)', frag)
        if mc:
            frag = frag[:mc.start(2)] + CAP[fid] + ' ' + ATTR + frag[mc.end(2):]
        ea = __import__('html').escape(ALT[fid], quote=True)
        for pat in [r'(data-alt=")[^"]*(")', r'(?<![a-zA-Z-])(alt=")[^"]*(")', r'(aria-label="点击放大图片：)[^"]*(")']:
            frag = re.sub(pat, lambda mm: mm.group(1) + ea + mm.group(2), frag, count=1)
        z = z[:fm.start()] + frag + z[fm.end():]
    # 4. list items (footnotes & other short lists) - translate any remaining English prose text nodes
    #    that are not code/URL/attribute fragments
    import html as H_mod
    parts = re.split(r'(<[^>]+>)', z)
    in_img = False
    for i, part in enumerate(parts):
        if part.startswith('<img'): in_img = True
        if part.startswith('</'): in_img = False
    b['zh'] = finish_one(z)
    b['text_zh'] = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', b['zh'])).strip()
    json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    tr = {'title_zh': d['title']['zh'], 'blocks': {x['id']: x['zh'] for x in d['blocks']}}
    json.dump(tr, open('data/translations/%s/%s.json' % (BOOK, SLUG), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print('OK', SLUG, 'fig-00003 body translated', len(P), 'paragraphs')

if __name__ == '__main__':
    translate_body()
