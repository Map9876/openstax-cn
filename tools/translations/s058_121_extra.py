# -*- coding: utf-8 -*-
"""Translate the remaining English prose text nodes inside fig-00003 of 12.1."""
import sys, re, json
sys.path.insert(0, 'tools/translations')
from s046_core import finish_one

SLUG = '12-1-introduction-to-cloud-native-applications'

# Exact English node -> Chinese (prefix/suffix preserved for inline tag boundaries)
N = {
'Cost-effectiveness: Orchestration tools can help scale a cloud-native application by automating the allocation of resources to the microservices as needed without having to duplicate the entire application. This eliminates the overprovisioning of hardware and the need for load balancing. Containers can also be used to reduce the complexity of managing the many microservices that make up a cloud-native application as well as maximize the number of microservices that run on a host, saving time, resources, and money.':
 '成本效益：编排工具可通过按需自动为微服务分配资源来扩缩云原生应用，而无需复制整个应用。这消除了硬件过度预置与负载均衡的需求。容器还可降低管理云原生应用中众多微服务的复杂性，并最大化单台主机上运行的微服务数量，从而节省时间、资源与成本。',
'Scalability: Each microservice is logically isolated and can scale independently without停机。': '',
'Scalability: Each microservice is logically isolated and can scale independently without downtime. Microservices can scale up or down by allocating more or fewer resources to in-demand services in response to a change in user traffic. If one microservice is changed to scale, the others are not affected. Independent scalability also makes it easier to deploy or update any part of the cloud-native application without affecting the entire application.':
 '可扩展性：每个微服务在逻辑上相互隔离，可在不停机的情况下独立扩缩。微服务可根据用户流量变化，为高需求服务分配更多或更少资源，从而向上或向下扩展。若某个微服务更改扩缩配置，其他微服务不受影响。独立扩缩也使部署或更新云原生应用的任意部分而不影响整个应用变得更加容易。',
'Portability: Cloud-native applications are vendor neutral because the containers microservices run in can be deployed anywhere, thereby avoiding vendor lock-in.':
 '可移植性：云原生应用与供应商无关，因为运行微服务的容器可部署在任何地方，从而避免供应商锁定。',
'__REMOVE__':
 '可靠性与韧性：若某个微服务发生故障，相邻微服务不受影响，因为云原生应用被设计为具备韧性。',
'。 The goal of resiliency is to return the application to a fully functioning state following a failure minimizing downtime and data loss. An application is resilient if it (1) has ':
 '。韧性的目标是在故障后使应用恢复至完全正常状态，并最大限度减少停机与数据丢失。若应用具备以下特征，则它具有韧性：（1）支持',
'， which is the ability for an application to continue running in a healthy state without significant downtime; and (2) supports ':
 '，即应用持续以健康状态运行而不出现显著停机的能力；以及（2）支持',
'， which is the ability of the application to recover from rare but major incidents: nontransient, wide-scale failures, such as service disruption that affects an entire region. Applications can be made resilient by increasing redundancy with multinode clusters, multiregion deployments, and data replication. Other strategies for implementing resiliency include retries to handle transient network failures, adding more nodes to a cluster and load balance across them, throttling high-volume users, and applying circuit breakers to prevent an application from repeatedly trying an operation that is likely to fail.':
 '，即应用从罕见但重大事件中恢复的能力：非瞬时、大范围故障，例如影响整个区域的服务中断。可通过多节点集群、多区域部署与数据复制增加冗余，使应用具备韧性。实现韧性的其他策略包括：重试以应对瞬时网络故障、向集群添加更多节点并进行负载均衡、对高流量用户限流，以及使用熔断器防止应用反复尝试很可能失败的操作。',
'\n Testing for resiliency requires testing how the end-to-end ':
 '\n 韧性测试需要检验端到端',
' performs under failure conditions that only occur intermittently—for example, injecting failures by crashing processes, including expired certificates, making dependent services unavailable, and so on. Resiliency tools and frameworks like Chaos Monkey can be used for such chaos testing. For example, Netflix uses Chaos Monkey for resiliency testing to simulate failures and address them.':
 ' 在仅间歇出现的故障条件下如何表现——例如通过使进程崩溃、引入过期证书、令依赖服务不可用等方式注入故障。可使用 Chaos Monkey 等韧性工具与框架进行此类混沌测试。例如，Netflix 使用 Chaos Monkey 进行韧性测试，以模拟并应对故障。',
'Ease of management: Cloud-native application updates and added features are automated as they move through a DevOps pipeline using CI/CD. This reduces the manual effort required for deployment and improves release reliability.':
 '易管理性：云原生应用的更新与新功能通过采用 CI/CD 的 DevOps 流水线实现自动化，减少了部署所需的手工工作并提高了发布可靠性。',
'Visibility: Because a microservices architecture isolates services, it makes it easier for teams to learn how the microservices function together and to monitor each service independently.':
 '可观测性：由于微服务架构将服务隔离，团队更容易了解各微服务如何协同工作，并可独立监控每个服务。',
'Automation: A development team should automate as much of the cloud-native application development life cycle as possible. Automation helps reduce manual errors, accelerates feedback, and improves consistency across environments.':
 '自动化：开发团队应尽可能自动化云原生应用开发生命周期的各个环节。自动化有助于减少人工错误、加快反馈并提升各环境间的一致性。',
'Monitoring: Teams should monitor the development environment, as well as how the application is being used. Monitoring ensures the cloud-native application remains healthy, performant, and available.':
 '监控：团队应监控开发环境以及应用的使用情况。监控确保云原生应用保持健康、高性能与可用。',
'Documentation: Many teams build cloud-native applications with limited to no visibility into what other teams are doing. Teams with specific domain expertise should document the services making it easier to integrate with them.':
 '文档：许多团队构建云原生应用时，对其他团队的工作了解有限甚至毫无了解。具备特定领域专长的团队应为服务编写文档，以便其他团队更容易与其集成。',
'Incremental releases: Changes made to the cloud-native application or the underlying architecture should be incremental and reversible. With incremental releases, teams can quickly detect and roll back problematic changes.':
 '增量发布：对云原生应用或底层架构所做的更改应增量且可逆。借助增量发布，团队能够快速发现问题并回滚有问题的更改。',
'Design for failure: Processes should be designed for the possibility of failures in a cloud environment. Implementing resilience patterns enables applications to continue functioning when individual components fail.':
 '面向失败设计：流程的设计应考虑到云环境中故障发生的可能性。实现韧性模式使应用能够在单个组件故障时继续运行。',
'[Answer: Student answers may vary, but should include a reference to comparative studies between Docker and Kubernetes and other tools performing similar functions.]':
 '［答案：学生回答可能各不相同，但应提及 Docker 与 Kubernetes 以及实现类似功能的其他工具之间的比较研究。］',
'reducing IT overhead and management costs by providing a streamlined software delivery process and on-demand consumption of resources':
 '通过简化的软件交付流程与按需资源消费，降低 IT 开销与管理成本',
'reducing time to market and reducing the risk of deployments by enabling developers to rapidly build, test, and deploy applications':
 '使开发者能够快速构建、测试与部署应用，从而缩短上市时间并降低部署风险',
'ability to react faster in the market due to constant availability of resources':
 '由于资源持续可用而能够更快响应市场变化',
'less coupling between the services in an application':
 '应用中各服务之间的耦合度更低',
'For information on the SOAP Messaging Protocol, see ':
 '有关 SOAP 消息传递协议的更多信息，请参见 ',
'For information on Apache Thrift, see ':
 '有关 Apache Thrift 的更多信息，请参见 ',
'For information about Helios, see ':
 '有关 Helios 的更多信息，请参见 ',
'For information about Rookout, see ':
 '有关 Rookout 的更多信息，请参见 ',
'For information about Lightrun, see ':
 '有关 Lightrun 的更多信息，请参见 ',
'Diagram is modernized by writer and based off ':
 '本图由作者现代化重绘，基于 ',
'Reliability and resiliency: If a failure occurs in one microservice, there is no effect on adjacent microservices because cloud-native applications use containers. Resiliency is provided at the core of the architecture. As with any software system, failure can also occur in distributed systems and hardware. Transient failures can also occur in networks. The ability of a system to recover from failures and continue to function is called ':
 '可靠性与韧性：若某个微服务发生故障，相邻微服务不受影响，因为云原生应用使用容器，韧性内建于架构核心。与任何软件系统一样，分布式系统与硬件也可能发生故障，网络中还可能出现瞬时故障。系统从故障中恢复并继续运行的能力称为',
'Ease of management: Cloud-native application updates and added features are automated as they move through a DevOps pipeline using CI/CD. This makes it easier for developers to track the microservices as they are being updated. Development teams can focus on managing specific microservices without worrying about how it will interact with other microservices. This architecture allows teams to be chosen to manage specific microservices based on the skill sets of their members.':
 '易管理性：云原生应用的更新与新功能通过采用 CI/CD 的 DevOps 流水线实现自动化，使开发者更容易在更新过程中跟踪各微服务。开发团队可专注于管理特定微服务，而不必担心其与其他微服务的交互。这种架构还可根据成员技能组合安排团队管理特定微服务。',
'Visibility: Because a microservices architecture isolates services, it makes it easier for teams to learn how the microservices function together and have a better understanding of the cloud-native application as a whole.':
 '可观测性：由于微服务架构将服务相互隔离，团队更容易了解各微服务如何协同工作，并从整体上更好理解云原生应用。',
'Automation: A development team should automate as much of the cloud-native application development life cycle as possible. Automation helps reduce human errors and increase team productivity. It also allows for the consistent provisioning of cloud application environments across multiple cloud vendors. With automation, infrastructure as code (IaC) is used as a DevOps practice that uses versioning and a declarative language to automate the provisioning of infrastructure resources such as compute services, networks, and storage.':
 '自动化：开发团队应尽可能自动化云原生应用开发生命周期的各个环节。自动化有助于减少人为错误、提高团队生产力，并支持跨多个云供应商一致地预置云应用环境。借助自动化，基础设施即代码（IaC）作为一种 DevOps 实践，使用版本控制与声明式语言自动预置计算服务、网络与存储等基础设施资源。',
'Monitoring: Teams should monitor the development environment, as well as how the application is being used. Monitoring ensures the cloud-native application performs without issues. Teams can also bolster the CI/CD pipeline with continuous monitoring of the application, logs, and supporting infrastructure. Continuous monitoring can also be used to identify productivity issues that may slow down the CI/CD pipeline.':
 '监控：团队应监控开发环境以及应用的使用情况。监控确保云原生应用无故障运行。团队还可通过持续监控应用、日志与支撑基础设施来强化 CI/CD 流水线；持续监控也可用于识别可能拖慢 CI/CD 流水线效率的问题。',
'Documentation: Many teams build cloud-native applications with limited to no visibility into what other teams are doing. Teams with specific skills are likely to manage certain aspects of the cloud-native application because microservices are built with different programming languages and frameworks that team members specialize in. It is important to document the specifics of the microservices they manage, track changes, and monitor team contributions to the cloud-native application.':
 '文档：许多团队构建云原生应用时，对其他团队的工作了解有限甚至毫无了解。由于微服务采用团队成员擅长的不同编程语言与框架构建，具备特定技能的团队往往负责管理云原生应用的特定部分。记录所管理微服务的细节、跟踪变更并监控团队对云原生应用的贡献十分重要。',
'Incremental releases: Changes made to the cloud-native application or the underlying architecture should be incremental and reversible. With IaC, developers can track changes in a source repository. Updates should be released as often as possible. Incremental releases reduce the possibility of errors and incompatibility issues.':
 '增量发布：对云原生应用或底层架构所做的更改应增量且可逆。借助 IaC，开发者可在源代码仓库中跟踪变更。更新应尽可能频繁发布；增量发布可降低出错与不兼容问题的可能性。',
'Design for failure: Processes should be designed for the possibility of failures in a cloud environment. Implementing test frameworks to simulate failures can mitigate risks. They can also be used to learn from failures and to improve the overall functionality of the cloud-native application.':
 '面向失败设计：流程设计应考虑云环境中故障发生的可能性。实施用于模拟故障的测试框架可以缓解风险，也可用于从故障中学习并改进云原生应用的整体功能。',
'reducing time to market and reducing the risk of deployments by enabling developers to rapidly build, test, and deploy new and updated services':
 '使开发者能够快速构建、测试与部署新建及更新的服务，从而缩短上市时间并降低部署风险',
}

def run():
    p = 'data/books/introduction-computer-science/pages/%s.json' % SLUG
    d = json.load(open(p, encoding='utf-8'))
    b = next(x for x in d['blocks'] if x['id'] == 'fig-00003')
    z = b['zh']
    parts = re.split(r'(<[^>]+>)', z)
    count = 0
    for i, part in enumerate(parts):
        if part.startswith('<') or not part.strip(): continue
        if part in N and N[part]:
            parts[i] = N[part]; count += 1
    z = finish_one(''.join(parts))
    b['zh'] = z
    b['text_zh'] = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', z)).strip()
    json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    json.dump({'title_zh': d['title']['zh'], 'blocks': {x['id']: x['zh'] for x in d['blocks']}},
              open('data/translations/introduction-computer-science/%s.json' % SLUG, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print('OK translated', count, 'nodes')

if __name__ == '__main__':
    run()
