# -*- coding: utf-8 -*-
import json, re, sys
sys.path.insert(0, 'tools/translations')
from s047_core import save2

BOOK = 'introduction-computer-science'
T = {
 '12-1-introduction-to-cloud-native-applications': ('12.1 云原生应用导论', {
  'Introduction to Cloud-Native Applications': '云原生应用导论',
  'Learning Objectives': '学习目标',
  'Monolithic vs. Microservices Architecture': '单体架构与微服务架构对比',
  'Features of Cloud-Native Applications': '云原生应用的特征',
  'Benefits of Cloud-Native Applications': '云原生应用的优势',
  'Best Practices and Tools for Cloud-Native Application Development': '云原生应用开发的最佳实践与工具',
  'The Road Ahead for Cloud-Native Applications': '云原生应用的未来展望',
 }),
 '12-2-cloud-based-and-cloud-native-applications-deployment-technologies': ('12.2 基于云与云原生应用的部署技术', {
  'Cloud-Based and Cloud-Native Applications Deployment Technologies': '基于云与云原生应用的部署技术',
  'Learning Objectives': '学习目标',
  'Introduction to Cloud Deployment Technology': '云部署技术导论',
  'Cloud Service Models': '云服务模型',
  'Cloud Deployment Models': '云部署模型',
  'Cloud Deployment Technology Options': '云部署技术选项',
  'IaaS Deployment Options': 'IaaS 部署选项',
  'PaaS Deployment Options': 'PaaS 部署选项',
  'FaaS Deployment Options': 'FaaS 部署选项',
  'PaaS and FaaS Comparison': 'PaaS 与 FaaS 对比',
  'CaaS, PaaS, or FaaS?': '选择 CaaS、PaaS 还是 FaaS？',
  'Cloud Deployment Technology Use Cases and Implementation': '云部署技术的用例与实现',
  'Cloud Deployment Technology Use Cases': '云部署技术用例',
  'Cloud Deployment Technology Implementation': '云部署技术实现',
  'DevOps Across the Globe': '全球范围的 DevOps',
  'PaaS Cloud Deployment Implementation': 'PaaS 云部署实现',
  'Selection of Cloud Deployment Technologies': '云部署技术的选择',
  'Fit to Business Needs': '契合业务需求',
  'Understanding Workload/Service Requirements': '理解工作负载/服务需求',
  'Selecting Application/Service Cloud Deployment Technology': '选择应用/服务的云部署技术',
  'Real Life and Technology': '现实生活与技术',
  'Key to Success Summary': '成功要点小结',
  'Which Solution to Select?': '应选择哪种方案？',
 }),
 '12-3-example-paas-and-faas-deployments-of-cloud-native-applications': ('12.3 云原生应用的 PaaS 与 FaaS 部署示例', {
  'Example PaaS and FaaS Deployments of Cloud-Native Applications': '云原生应用的 PaaS 与 FaaS 部署示例',
  'Learning Objectives': '学习目标',
  'PaaS Deployment of a Sample Cloud-Native Application': '示例云原生应用的 PaaS 部署',
  'Set Up a Postgres Database in Azure': '在 Azure 中设置 Postgres 数据库',
  'Create and Deploy a Cloud-Native Application': '创建并部署云原生应用',
  'Build and Store Microservices Images in an Azure Container Registry': '在 Azure 容器注册表中构建并存储微服务镜像',
  'Build the Docker Images': '构建 Docker 镜像',
  'Create an Azure Kubernetes Service Instance': '创建 Azure Kubernetes 服务实例',
  'Deploy Microservices to the Kubernetes Cluster': '将微服务部署到 Kubernetes 集群',
  'PaaS Deployment of a Sample Cloud-Native Application Using VMWare Tanzu': '使用 VMWare Tanzu 进行示例云原生应用的 PaaS 部署',
  'Set Up an Environment for VMWare Tanzu': '搭建 VMWare Tanzu 环境',
  'Install and Test the Kuard Demo Application': '安装并测试 Kuard 演示应用',
  'FaaS Deployment of a Sample Cloud-Native Application': '示例云原生应用的 FaaS 部署',
  'FaaS Environment Setup': 'FaaS 环境设置',
  'Create a Datastore for the Event-Driven FaaS Cloud-Native Application': '为事件驱动的 FaaS 云原生应用创建数据存储',
  'Create and Configure an Event Hub': '创建并配置事件中心',
  'Create, Build, and Deploy the FaaS Producer Function': '创建、构建并部署 FaaS 生产者函数',
  'Create, Build, and Deploy the FaaS Consumer Function': '创建、构建并部署 FaaS 消费者函数',
  'Test the Deployed FaaS Producer and Consumer Functions': '测试已部署的 FaaS 生产者与消费者函数',
  'Footnotes': '脚注',
 }),
}

def translate_headings(slug, title_zh, mapping, extra=None):
    d = json.load(open('data/books/%s/pages/%s.json' % (BOOK, slug), encoding='utf-8'))
    Z = dict(extra or {})
    for b in d['blocks']:
        if b['tag'] not in ('h2', 'h3', 'h4'):
            continue
        txt = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', b['en'])).strip()
        mnum = re.search(r'<span class="os-number">([^<]+)</span>', b['en'])
        key = txt[len(mnum.group(1)):].strip() if (mnum and txt.startswith(mnum.group(1))) else txt
        if key not in mapping and txt in mapping:
            key = txt
        if key not in mapping and re.match(r'^12\.\d+\s', txt):
            key = re.sub(r'^12\.\d+\s+', '', txt)
        if key not in mapping and ('Introduction to Cloud-Native Applications' in txt):
            key = 'Introduction to Cloud-Native Applications'
        if key not in mapping and ('Example PaaS and FaaS Deployments' in txt):
            key = 'Example PaaS and FaaS Deployments of Cloud-Native Applications'
        if key in mapping:
            z = b['en'].replace('<span class="os-title-label">', '<span class="os-title-label">')
            z = re.sub(r'(<span[^>]*class="os-text"[^>]*>)[^<]*(</span>)',
                       lambda m: m.group(1) + mapping[key] + m.group(2), z, count=1)
            if 'class="os-text"' not in z:
                z = re.sub(r'(<h[234][^>]*>)[^<]*(</h[234]>)',
                           lambda m: m.group(1) + mapping[key] + m.group(2), z, count=1)
            Z[b['id']] = z
        else:
            raise AssertionError('unmapped heading %s %s %r' % (slug, b['id'], txt))
    return Z

if __name__ == '__main__':
    for slug, (title_zh, mapping) in T.items():
        Z = translate_headings(slug, title_zh, mapping)
        ids = [b['id'] for b in json.load(open('data/books/%s/pages/%s.json' % (BOOK, slug), encoding='utf-8'))['blocks']]
        print(slug, 'headings', len(Z))
