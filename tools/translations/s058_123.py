# -*- coding: utf-8 -*-
import sys, re, json, html as H
sys.path.insert(0, 'tools/translations')
from s057_core import run2, pmap_full, listmap_full, figmap3, block_map
from s058_123_lists import L as ZH_LISTS
from s058_headings import translate_headings, T

slug = '12-3-example-paas-and-faas-deployments-of-cloud-native-applications'
title_zh, mapping = T[slug]
Z = translate_headings(slug, title_zh, mapping)

ATTR = '（来源：Copyright Rice University, OpenStax，CC BY-NC-SA 4.0 许可）'
CAP = {
 'fig-00001': '云原生应用部署在 Azure 中。',
 'fig-00015': 'Kubernetes 集群中已部署 Pod 的列表截图。',
 'fig-00016': 'Kuard 网站截图。',
 'fig-00017': 'Octant 网站截图。',
 'fig-00018': '云原生应用的 FaaS 函数部署在 Azure 中。',
 'fig-00020': '该应用映射将 FaaS 生产者函数显示为一个节点，连接到同样作为节点的 Azure 事件中心。',
}
ALT = {
 'fig-00001': '图示流程：应用 → Docker 构建 → 推送 → Azure 容器注册表 → 拉取 → Azure Kubernetes 服务（容器）。',
 'fig-00015': '截图显示按 NAMESPACE、NAME、READY、STATUS、RESTARTS、AGE 分类的多个列表项。',
 'fig-00016': '显示 Kuard 网站的截图。',
 'fig-00017': '显示 Octant 网站的截图。',
 'fig-00018': '图示流程：FaaS 生产者函数 → 事件总线 → FaaS 消费者函数 → Azure Cosmos DB。',
 'fig-00020': '图示流程：1 个实例 67.1ms 210 次调用 → ncafaas: AZURE EVENT HUBS ← 1 个实例 294.9ms 12 次调用。',
}
d = json.load(open('data/books/introduction-computer-science/pages/%s.json' % slug, encoding='utf-8'))
for b in d['blocks']:
    if b['tag'] == 'div' and 'os-figure' in b['en']:
        m = re.search(r'id="(fig-\d+)"', b['en'])
        fid = m.group(1)
        z = b['en'].replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
        z = re.sub(r'aria-label="Click to enlarge image of ([^"]+)"', r'aria-label="点击放大图片：\1"', z)
        cap = CAP[fid] + ' ' + ATTR
        m2 = re.search(r'(<span class="os-caption">)([\s\S]*?)(</span>)', z)
        assert m2, fid
        z = z[:m2.start(2)] + cap + z[m2.end(2):]
        ea = H.escape(ALT[fid], quote=True)
        for pat in [r'(data-alt=")[^"]*(")', r'(?<![a-zA-Z-])(alt=")[^"]*(")', r'(aria-label="点击放大图片：)[^"]*(")']:
            z = re.sub(pat, lambda m: m.group(1) + ea + m.group(2), z, count=1)
        Z[b['id']] = z

P = {
 'para-00001': '学完本节后，你将能够：',
 'para-00002': '本模块重点构建示例应用，演示使用各种云部署技术部署示例应用的步骤。第一节重点介绍如何在 PaaS 平台上构建示例云原生应用，所提供的示例展示了微服务、Docker 容器与 Kubernetes 编排的使用。第二节重点介绍如何搭建一套产品，用于管理 Kubernetes 集群并监控部署在 Kubernetes 集群中的应用。最后，第三节重点介绍如何在无服务器平台上部署作为分布式应用组成部分的 FaaS 函数，所提供的示例展示了用于监控分布式应用的各种指标与性能仪表板。在完成这些示例时，请记住它们基于云服务提供商提供的教程。随着这些教程所用技术的演进，教程内容可能发生变化，因此云服务提供商控制台中的配置选项或某些步骤可能有所不同。无论如何，这些示例的基本目标应仍可实现。这些示例还需要订阅 AWS 与 Microsoft Azure。所有云服务提供商都提供免费试用额度；本示例在尽量使用免费层级服务的前提下完成，未超出免费试用额度。',
 'para-00003': '本节示例演示在 Microsoft Azure 上以 PaaS 方式部署云原生应用。Azure 是微软的子公司提供的云计算平台，提供广泛的服务，使客户能够在云端构建、部署和管理应用与服务。该示例云原生应用 13 包含两个微服务，二者均与同一个数据存储通信。每个微服务都经过容器化并部署在 Kubernetes 环境中，以演示 Kubernetes 编排。图 12.36 展示了该示例云原生应用在 Azure 中的 PaaS 部署。',
 'para-00004': '其中一个微服务使用 JavaScript 与 Node 实现 Web 服务，并使用 Express.js 实现该 Web 服务的 REST API。Express.js 是用于实现 RESTful API 的后端 Node Web 应用框架。该微服务通过 REST API 将数据更新推送到数据存储。另一个微服务使用 Next.js 实现 Web 服务。Next.js 是用于创建全栈 Web 应用的开源 React 框架。React 是用于创建组件以渲染到包括 Web 与移动应用在内的特定环境的库。该微服务从同一数据存储读取数据。',
 'para-00005': '为每个微服务创建 Docker 镜像并推送到镜像注册表，此处使用 Azure 容器注册表服务（ACR）。每个微服务都是自包含的，封装为 Docker 容器，从 ACR 拉取并部署到 Kubernetes 集群的工作节点中。微服务的扩缩由 Kubernetes 管理，此处使用 Azure Kubernetes 服务（AKS）。两个微服务均与同一个数据存储通信，该数据存储是托管在 Azure 中的 PostgreSQL 数据库。',
 'para-00006': '先决条件：',
 'para-00007': '第一步是创建两个微服务都要通信的数据存储，此处使用 Azure Database for PostgreSQL 资源。以下步骤将创建一个关系数据库管理服务（RDBMS）。RDBMS 创建完成后，将创建 PostgreSQL 数据库及用于存储数据的表，最后向数据库插入数据。',
 'para-00008': '需要添加安全策略，以允许包括所有微服务在内的资源安全连接到数据存储。此步骤配置连接安全设置，使微服务能够安全连接；该配置在数据存储资源的“连接安全性”页面上完成。',
 'para-00009': '此时数据存储已配置有效主机名与用户账户。下一步是创建数据库和表以存储数据。数据库与表创建完成后，插入初始数据。',
 'para-00010': '云原生应用的数据存储已成功创建并配置，下一步是创建云原生应用的两个微服务。如前所述，该云原生应用由两个微服务组成：一个使用 Node / Express.js 实现，作为后端服务；另一个使用 Next.js 实现，作为前端 Web 服务。尽管这两个微服务不直接相互通信，但二者都与数据存储通信。',
 'para-00011': '首先创建的微服务是后端服务。该服务暴露一组函数，可通过 REST API 接收请求，将库存数据插入数据存储。',
 'para-00012': '后端服务成功创建后，下一步是向 Express.js 应用添加代码，使其能够连接到数据存储。对象关系映射（ORM）技术将 Express.js 代码中的数据对象转换为 PostgreSQL 关系数据库中的表，此处使用 Sequelize。',
 'para-00013': 'Express.js 应用已配置为访问 PostgreSQL 数据库，下一步是创建 REST API 以接受客户端请求。这些 REST 路由调用对 PostgreSQL 数据库执行读写操作的函数。代码中添加了两条 Express.js 路由：第一条在收到 HTTP GET 请求时从数据库读取数据；第二条在收到 HTTP POST 请求时向数据库写入数据。',
 'para-00014': '创建的第二个微服务是前端 Web 服务。该 Web 服务提供基于 Web 的用户界面以获取库存数据。',
 'para-00015': '云原生应用的两个微服务已成功创建，下一步是创建 Azure 容器注册表（ACR）来存储这些微服务的 Docker 镜像。云原生应用的每个微服务都经过容器化，其镜像从 ACR 拉取并部署到云端托管的 Kubernetes 环境中。',
 'para-00016': '容器注册表已成功创建，下一步是为每个微服务构建 Docker 镜像，然后将其推送到容器注册表。',
 'para-00017': '要对后端服务进行容器化，必须创建一个 Dockerfile，其中包含构建 Docker 镜像的指令列表。',
 'para-00018': '要对前端服务进行容器化，也必须创建一个 Dockerfile，其中包含构建 Docker 镜像的指令列表。',
 'para-00019': '两个微服务的 Docker 镜像已创建并推送到各自的仓库，下一步是创建 Kubernetes 集群。',
 'para-00020': 'Kubernetes 集群预置成功后，下一步是将容器化微服务部署到其中。这些微服务的镜像从注册表拉取，并部署到 Kubernetes 集群的 Pod 中。',
 'para-00021': '部署清单文件用于将微服务的 Docker 镜像部署到 Kubernetes 集群，它为微服务的 Kubernetes Pod 与 ReplicaSet 提供声明式更新。最初，每个微服务仅提供一个实例；之后每个微服务可按需扩缩。',
 'para-00022': '两个微服务现已部署在 Kubernetes 集群中。系统为每个微服务创建 Kubernetes Service，以便它们接收客户端请求。Kubernetes 为部署微服务的 Pod 提供 IP 地址，并为一组 Pod 提供单一完全限定域名（FQDN）。此外，Service 会向运行微服务的容器暴露 TCP 端口。',
 'para-00023': '服务已创建并分配 IP 地址、暴露端口，接下来使用 Ingress 控制器定义已部署微服务如何向外部请求开放。',
 'para-00024': '本节演示如何使用 VMWare Tanzu 部署技术在 AWS 上启动一个仪表板，用于监控 Kuard（Kubernetes Up and Running Demo）应用暴露的应用指标。Amazon Web Services（AWS）是亚马逊云计算平台，提供广泛的服务，使客户能够在云端构建、部署和管理应用与服务，本示例将使用该平台。',
 'para-00025': '第一步是创建 AWS EC2 实例，即托管在云中的虚拟机。EC2 实例预置完成后，需要安装一组工具，包括 Docker、Kubernetes 命令行工具及其他相关包管理器。',
 'para-00026': 'Homebrew 是开源包管理系统，用于在 MacOS 与 Linux 操作系统上安装和管理软件包。Homebrew 也称“brew”，稍后将用于安装 Octant。',
 'para-00027': 'Tanzu 要求 Docker 引擎已启动并运行。Docker Engine 是用于构建 Docker 镜像并管理 Docker 容器的开源容器化平台。安装 Docker 引擎时使用高级打包工具（apt），apt 是用于安装新软件包与更新现有软件包的打包工具。',
 'para-00028': 'Tanzu 需要 kubectl。Kubernetes 命令行工具 kubectl 用于与 Tanzu Kubernetes 集群交互。',
 'para-00029': 'Docker 引擎、Docker Compose、Kubectl 与 Tanzu 均已安装，下一步是安装 Kuard 演示应用。',
 'para-00030': 'AWS 密钥用于通过 AWS CLI 管理 AWS 资源。AWS CLI 是用于管理亚马逊云服务的命令行界面。访问密钥用于 Tanzu 配置中预置与配置 Tanzu 管理集群；Tanzu 配置中还使用 RSA 密钥对与 Tanzu 管理集群通信。',
 'para-00031': '运行 Tanzu 管理集群的环境已搭好，下一步是创建 Tanzu 管理集群。需要一个管理集群配置文件。创建管理集群配置文件的一种方法是使用 Tanzu 安装程序——一个用于生成配置文件的网页。14',
 'para-00032': 'Kuard（Kubernetes Up and Running Demo）是一个演示应用，提供有关正在运行的 Kubernetes 环境的信息。Kuard 演示应用以容器化应用的形式部署在 Tanzu 管理集群中。',
 'para-00033': 'Octant 是 Kubernetes 的开源 Web 界面，用于检查 Kubernetes 集群及其中部署的应用。',
 'para-00034': '以下示例 15 演示云原生应用的 FaaS 部署，该应用由两个事件驱动的工作负载组成。第一个作为模拟器，向事件中心发送数据，即 Azure FaaS 生产者函数；第二个连接到该事件中心，触发将事件存储到数据存储，即 Azure FaaS 消费者函数。两个 FaaS 函数均部署为 Azure 函数应用。',
 'para-00035': 'Azure 函数应用是事件驱动的无服务器计算平台，无需预置或管理基础设施。所使用的数据存储是 Azure Cosmos 数据库。随后使用仪表板监控 Azure FaaS 函数的性能。图 12.40 展示了该云原生应用 FaaS 部署的架构。',
 'para-00036': '设置特定环境变量可简化这些命令的运行。运行以下命令以设置环境变量。本示例使用 rg-atafunctions-westus2 作为资源组，ncafaaseventhub 作为事件中心命名空间，ncafaaseventhub 作为事件中心名称，ncafaasauth 作为事件中心授权规则，ncafaasdbusr 作为 Cosmos 数据库账户用户名，ncafaasstor 作为存储账户名称，ncafaasapp 作为 FaaS 函数名称（第一个 Azure 函数），westus2 作为位置。',
 'para-00037': '生产者函数模拟数据并发送到 Azure 事件中心。消费者函数监听 Azure 事件中心中特定命名空间的事件，对其进行处理并存储到 Azure Cosmos 数据库。第一步是创建 Azure Cosmos DB 数据存储；数据存储创建完成后，下一步是创建并配置 Azure 事件中心。',
 'para-00038': 'FaaS 生产者函数需要创建若干资源。首先创建存储账户；FaaS 生产者函数需要连接到 Azure 事件中心，为此需要生成连接字符串。最后，FaaS 生产者函数作为 Maven 项目构建，然后部署为 Azure 函数应用。',
 'para-00039': 'Azure 资源（如事件中心、Azure 函数应用与存储账户）已创建并配置，下一步是为 FaaS 生产者函数创建 Azure FaaS 函数项目。使用 Maven 构建该项目。',
 'para-00040': 'FaaS 生产者函数已构建并部署，下一步是为 FaaS 消费者函数创建 Azure FaaS 函数项目。与 FaaS 生产者函数一样，需要为 FaaS 消费者函数创建若干资源：创建存储账户；FaaS 消费者函数需要连接到 Azure 事件中心，也需要连接到 Azure Cosmos DB 数据存储。FaaS 消费者函数作为 Maven 项目构建，然后部署为 Azure 函数应用。',
 'para-00041': 'Azure 资源（如事件中心、Azure 函数应用、存储账户与 Azure Cosmos DB）已创建并配置，下一步是为 FaaS 生产者函数创建 Azure FaaS 函数项目。使用 Maven 构建该项目。',
 'para-00042': 'FaaS 生产者与消费者函数均已成功部署为 Azure 函数应用，数据持续被模拟、推送到事件中心，再存储到数据存储。下一步是测试它们并评估其性能。FaaS 生产者函数持续向 Azure 事件中心发送遥测数据，而 FaaS 消费者函数持续处理来自 Azure 事件中心的事件并将其存储到 Azure Cosmos DB 数据存储。可在 Azure 门户的 Application Insights 中查看这两个函数的活动与性能。',
 'para-00043': '第一步是检查两个 FaaS 函数的应用映射。应用映射表示分布式应用的逻辑结构。应用的各个组件通过其“roleName”属性标识，并独立部署。这些组件在映射中以圆形表示，称为“节点”。节点之间的 HTTP 调用以连接源节点与目标节点的箭头表示。应用映射有助于通过告警识别所有组件中的性能瓶颈或故障热点。',
 'para-00044': '应用映射（图 12.41）显示 FaaS 生产者函数与 Azure 事件总线的逻辑结构。它将 FaaS 生产者函数显示为一个节点，连接到同样作为节点的 Azure 事件中心。FaaS 生产者函数的应用映射表明，该函数与 Azure 事件中心之间存在依赖关系；同时也表明 FaaS 生产者函数既不依赖 FaaS 消费者函数，也不依赖 Azure Cosmos DB 数据存储。',
}
for k in P:
    P[k] = re.sub(r'>Figure (12\.\d+)', r'>图 \1', P[k])
    P[k] = re.sub(r'(<a[^>]*aria-label=")View Figure (12\.\d+)([^"]*")', r'\1查看图 \2\3', P[k])
    P[k] = re.sub(r'Figure (12\.\d+)', r'图 \1', P[k])
    P[k] = re.sub(r'>Table (12\.\d+)', r'>表 \1', P[k])
    P[k] = re.sub(r'(<a[^>]*aria-label=")View Table (12\.\d+)([^"]*")', r'\1查看表 \2\3', P[k])
Z.update(pmap_full(slug, P))
Z.update(listmap_full(slug, {
 'list-00001': [
  '理解如何在 PaaS 平台上部署云原生应用',
  '理解如何使用 VMWare Tanzu 部署云原生应用',
  '理解如何在无服务器平台上部署 FaaS 函数',
 ],
 'list-00002': [
  '打开 Web 浏览器并登录 Azure 门户。Azure 门户是基于 Web 的控制台，客户可借此管理云服务与 Azure 订阅。',
  '一个 Azure 资源组。Azure 资源组是容纳云解决方案中相关资源的容器。本示例使用资源组 rg-nativeapps-eastus。',
 ],
}))
# footnote block: replace only the text nodes inside footnote-ref-content spans
fb = next(b for b in d['blocks'] if b['id'] == 'blk-00020')
fn = [
 '示例基于以下教程：',
 '参见 VMware Tanzu Kubernetes Grid 文档：',
 '。',
 '示例基于教程 ',
]
# simpler: rebuild spans with translated text preserving links
zs = fb['en']
zs = zs.replace('Sample based off tutorials: ', '示例基于以下教程：')
zs = zs.replace('See VMware Tanzu Kubernetes Grid documentation at ', '参见 VMware Tanzu Kubernetes Grid 文档：')
zs = zs.replace('Sample based off tutorial ', '示例基于教程 ')
zs = zs.replace('aria-label="Go to ', 'aria-label="前往 ')
zs = zs.replace('/ and ', '/ 与 ')
zs = zs.replace('.html".', '.html》。')
Z['blk-00020'] = zs
Z.update(listmap_full(slug, ZH_LISTS))
run2(slug, title_zh, Z)
