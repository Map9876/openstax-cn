# -*- coding: utf-8 -*-
"""S062: Appendix A translation for introduction-computer-science."""
import json
import os
import re

ROOT = '/workspace'
BOOK = 'introduction-computer-science'
SLUG = 'a-appendix-a-network-design-application-of-algorithms'

TITLE_ZH = '附录 A：算法在网络设计中的应用'

BLOCKS = {
    'title-a-appendix-a-network-design-application-of-algorithms':
        '<h2 data-type="document-title"><span class="os-number"></span> <span class="os-text">附录 A：算法在网络设计中的应用</span></h2>',
    'blk-00001': '<h2 data-type="title">数据通信与网络导论</h2>',
    'para-00001':
        '<p id="para-00001">在计算机科学中，网络是由相互连接以存储和共享信息的计算机及其他技术组成的系统。网络实现数据通信，使用户能够在计算机和其他技术设备（如手机）上进行交互。这使用户能够在社交媒体、电子邮件和视频聊天等应用中聊天并交换信息。有关上述主题的更多资料，建议通过此处提供的链接访问 Larry Peterson 与 Bruce Davie 所著的 <em data-effect="italics">《计算机网络：自顶向下系统方法》（Computer Networks: A Systems Approach）</em>。</p>',
    'blk-00003': '<h3 data-type="title">网络组件</h3>',
    'para-00002':
        '<p id="para-00002">网络由各种组件构成。应用程序是使我们能够使用网络的计算机程序与软件（<a href="https://book.systemsapproach.org/foundation/applications.html" aria-label="转至 https://book.systemsapproach.org/foundation/applications.html" data-bare-link="true">https://book.systemsapproach.org/foundation/applications.html</a>）。应用程序的示例包括万维网、即时通信、电影与音乐流媒体服务、文件共享、社交媒体和电子邮件。</p>',
    'para-00003':
        '<p id="para-00003">要构建健壮的网络，计算机科学家必须考虑网络的需求（<a href="https://book.systemsapproach.org/foundation/requirements.html" aria-label="转至 https://book.systemsapproach.org/foundation/requirements.html" data-bare-link="true">https://book.systemsapproach.org/foundation/requirements.html</a>）。这些需求包括开发网络的利益相关者，以及管理和运营网络的人员。可扩展的连接能力是一项关键需求，既要理解网络当前必须满足的需要，也要考虑随着组织发展与变化网络未来必须满足的需要。其他需求还包括网络的成本效益、网络对常用服务（如组织的电子邮件应用）的支持，以及网络的可管理性。</p>',
    'para-00004':
        '<p id="para-00004">正如建造楼宇需要蓝图一样，计算机网络也需要架构，以确保各组成部分得到恰当的安排与组织，从而保证网络按预期运行（<a href="https://book.systemsapproach.org/foundation/architecture.html" aria-label="转至 https://book.systemsapproach.org/foundation/architecture.html" data-bare-link="true">https://book.systemsapproach.org/foundation/architecture.html</a>）。</p>',
    'blk-00005': '<h3 data-type="title">通信链路</h3>',
    'blk-00007': '<h3 data-type="title">互联网</h3>',
    'para-00007':
        '<p id="para-00007">要理解计算机网络的概念，可以考察互联网：它是一个连接数百万人的全球性网络，使人们能够通信并共享信息（<a href="https://book.systemsapproach.org/scaling/global.html" aria-label="转至 https://book.systemsapproach.org/scaling/global.html" data-bare-link="true">https://book.systemsapproach.org/scaling/global.html</a>）。</p>',
    'para-00008':
        '<p id="para-00008">互联网是“网络之网络”的典型例子，因为它实际上由许多相互连接的较小网络组成（<a href="https://book.systemsapproach.org/internetworking/basic-ip.html" aria-label="转至 https://book.systemsapproach.org/internetworking/basic-ip.html" data-bare-link="true">https://book.systemsapproach.org/internetworking/basic-ip.html</a>）。</p>',
    'blk-00009': '<h2 data-type="title">网络边缘与网络核心</h2>',
    'para-00010':
        '<p id="para-00010">要使用互联网这样的网络，用户依赖于终端系统，例如个人计算机、平板电脑和手机。终端系统还包括电子邮件服务器等组件，甚至包括连接到互联网的游戏主机。终端设备位于互联网边缘，即这些设备接入网络的连接点（<a href="https://book.systemsapproach.org/direct/trend.html" aria-label="转至 https://book.systemsapproach.org/direct/trend.html" data-bare-link="true">https://book.systemsapproach.org/direct/trend.html</a>）。</p>',
    'blk-00011': '<h3 data-type="title">作为客户端与服务器的主机</h3>',
    'para-00011':
        '<p id="para-00011">为实现通信，网络依赖客户端（发出请求以获取网络文件访问权限）和服务器（通过提供访问使文件可用）（<a href="https://book.systemsapproach.org/foundation/requirements.html#support-for-common-services" aria-label="转至 https://book.systemsapproach.org/foundation/requirements.html#support-for-common-services" data-bare-link="true">https://book.systemsapproach.org/foundation/requirements.html#support-for-common-services</a>）。</p>',
    'para-00012':
        '<p id="para-00012">接入网络是网络中客户端—服务器关系的一个例子（<a href="https://book.systemsapproach.org/direct/access.html" aria-label="转至 https://book.systemsapproach.org/direct/access.html" data-bare-link="true">https://book.systemsapproach.org/direct/access.html</a>）。互联网服务提供商和有线电视服务都是接入网络的实例，它们使用户能够通过计算机、手机和电视等个人设备接入网络。</p>',
    'blk-00013': '<h3 data-type="title">网络核心</h3>',
    'para-00014':
        '<p id="para-00014">网络要发挥作用，必须具备可扩展的连接能力，即网络中的计算机相互连通，且网络能够扩展到更大的规模（<a href="https://book.systemsapproach.org/foundation/requirements.html#scalable-connectivity" aria-label="转至 https://book.systemsapproach.org/foundation/requirements.html#scalable-connectivity" data-bare-link="true">https://book.systemsapproach.org/foundation/requirements.html#scalable-connectivity</a>）。这是通过交换式网络实现的：交换式网络拥有硬件组件，通过这些设备互连，使它们能够共享数据包。</p>',
    'para-00015':
        '<p id="para-00015">交换式网络主要分为分组交换和电路交换两类。分组交换网络常用于计算机网络，它将数据处理成分组，再通过网络发送至各节点。采用分组交换时，数据可以被拆分成更小的分组，各自沿网络中不同的路径独立传输。电路交换网络常用于电话系统，消息沿着一条专用路径到达目的地。</p>',
    'blk-00015': '<h4 data-type="title">网络核心功能</h4>',
    'blk-00017': '<h4 data-type="title">网络性能</h4>',
    'blk-00019': '<h4 data-type="title">网络安全</h4>',
    'blk-00021': '<h2 data-type="title">网络层次与服务模型</h2>',
    'para-00019':
        '<p id="para-00019">网络功能的一个重要组成部分是抽象。抽象是一种基础工具，使网络设计者能够通过简化计算机代码来管理系统的复杂性。借助抽象，代码被组织成函数，底层复杂性被隐藏起来。这使程序员更容易理解代码，能够更高效地开展工作，更快地编写代码并减少错误。</p>',
    'para-00020':
        '<p id="para-00020">抽象是分层的基础。分层是将网络划分为若干层次的过程，使信息更容易在网络中传输（<a href="https://book.systemsapproach.org/foundation/architecture.html#layering-and-protocols" aria-label="转至 https://book.systemsapproach.org/foundation/architecture.html#layering-and-protocols" data-bare-link="true">https://book.systemsapproach.org/foundation/architecture.html#layering-and-protocols</a>）。每一层承担不同的职责，例如提供主机到主机的连通性或支持应用程序。</p>',
    'para-00021':
        '<p id="para-00021">最早的分层协议之一是 OSI 模型，其架构采用七个层次（<a href="https://book.systemsapproach.org/foundation/architecture.html#osi-model" aria-label="转至 https://book.systemsapproach.org/foundation/architecture.html#osi-model" data-bare-link="true">https://book.systemsapproach.org/foundation/architecture.html#osi-model</a>）。</p>',
    'blk-00023': '<h2 data-type="title">互联网网络协议</h2>',
    'para-00023':
        '<p id="para-00023">互联网的网络架构包含传输控制协议（TCP）、网际协议（IP）以及用户数据报协议（UDP）等主要协议（<a href="https://book.systemsapproach.org/foundation/architecture.html#internet-architecture" aria-label="转至 https://book.systemsapproach.org/foundation/architecture.html#internet-architecture" data-bare-link="true">https://book.systemsapproach.org/foundation/architecture.html#internet-architecture</a>）。对互联网运行同样重要的协议还包括应用层协议（<a href="https://book.systemsapproach.org/applications/traditional.html" aria-label="转至 https://book.systemsapproach.org/applications/traditional.html" data-bare-link="true">https://book.systemsapproach.org/applications/traditional.html</a>）、Web 应用、文件传输（<a href="https://book.systemsapproach.org/foundation/requirements.html#identify-common-communication-patterns" aria-label="转至 https://book.systemsapproach.org/foundation/requirements.html#identify-common-communication-patterns" data-bare-link="true">https://book.systemsapproach.org/foundation/requirements.html#identify-common-communication-patterns</a>）、电子邮件（<a href="https://book.systemsapproach.org/applications/traditional.html#electronic-mail-smtp-mime-imap" aria-label="转至 https://book.systemsapproach.org/applications/traditional.html#electronic-mail-smtp-mime-imap" data-bare-link="true">https://book.systemsapproach.org/applications/traditional.html#electronic-mail-smtp-mime-imap</a>）、视频流以及传输层协议（<a href="https://book.systemsapproach.org/security/systems.html#secure-shell-ssh" aria-label="转至 https://book.systemsapproach.org/security/systems.html#secure-shell-ssh" data-bare-link="true">https://book.systemsapproach.org/security/systems.html#secure-shell-ssh</a>）。此外，成帧协议也很重要，包括面向字节的协议（<a href="https://book.systemsapproach.org/direct/framing.html#byte-oriented-protocols-ppp" aria-label="转至 https://book.systemsapproach.org/direct/framing.html#byte-oriented-protocols-ppp" data-bare-link="true">https://book.systemsapproach.org/direct/framing.html#byte-oriented-protocols-ppp</a>）、面向比特的协议（<a href="https://book.systemsapproach.org/direct/framing.html#bit-oriented-protocols-hdlc" aria-label="转至 https://book.systemsapproach.org/direct/framing.html#bit-oriented-protocols-hdlc" data-bare-link="true">https://book.systemsapproach.org/direct/framing.html#bit-oriented-protocols-hdlc</a>）以及基于时钟的成帧（<a href="https://book.systemsapproach.org/direct/framing.html#clock-based-framing-sonet" aria-label="转至 https://book.systemsapproach.org/direct/framing.html#clock-based-framing-sonet" data-bare-link="true">https://book.systemsapproach.org/direct/framing.html#clock-based-framing-sonet</a>）。对于主机到主机的交付服务，简单的多路分解器（UDP）十分有用（<a href="https://book.systemsapproach.org/e2e/udp.html" aria-label="转至 https://book.systemsapproach.org/e2e/udp.html" data-bare-link="true">https://book.systemsapproach.org/e2e/udp.html</a>）。</p>',
    'blk-00025': '<h3 data-type="title">路由器的转发功能</h3>',
    'para-00024':
        '<p id="para-00024">路由器也有自己的协议，理解路由器架构（包括交换与输入端口功能）十分重要。路由选择使用图论和算法，以确保分组沿合适的路径到达预定目的地（<a href="https://book.systemsapproach.org/internetworking/routing.html" aria-label="转至 https://book.systemsapproach.org/internetworking/routing.html" data-bare-link="true">https://book.systemsapproach.org/internetworking/routing.html</a>）。路由信息协议（RIP）（<a href="https://book.systemsapproach.org/internetworking/routing.html#routing-information-protocol-rip" aria-label="转至 https://book.systemsapproach.org/internetworking/routing.html#routing-information-protocol-rip" data-bare-link="true">https://book.systemsapproach.org/internetworking/routing.html#routing-information-protocol-rip</a>）和链路状态路由（<a href="https://book.systemsapproach.org/internetworking/routing.html#link-state-ospf" aria-label="转至 https://book.systemsapproach.org/internetworking/routing.html#link-state-ospf" data-bare-link="true">https://book.systemsapproach.org/internetworking/routing.html#link-state-ospf</a>）等协议有助于保障路由功能。</p>',
    'blk-00027': '<h3 data-type="title">互联网控制报文协议</h3>',
    'blk-00029': '<h3 data-type="title">编码</h3>',
    'blk-00031': '<h2 data-type="title">无线与移动网络</h2>',
    'para-00028':
        '<p id="para-00028">无线网络的工作方式类似于有线网络，区别在于所有无线链路都使用同一传输介质。为确保该介质被高效共享，需要按频率和空间两个维度对其进行划分。美国联邦通信委员会等政府机构负责作出许多关于哪些网络可以使用该介质的决定，包括为电视和手机等特定用途分配频段（<a href="https://book.systemsapproach.org/direct/wireless.html#basic-issues" aria-label="转至 https://book.systemsapproach.org/direct/wireless.html#basic-issues" data-bare-link="true">https://book.systemsapproach.org/direct/wireless.html#basic-issues</a>）。无线网络的物理特性包括带宽（<a href="https://book.systemsapproach.org/direct/wireless.html#physical-properties" aria-label="转至 https://book.systemsapproach.org/direct/wireless.html#physical-properties" data-bare-link="true">https://book.systemsapproach.org/direct/wireless.html#physical-properties</a>）。冲突避免是无线协议关注的重点（<a href="https://book.systemsapproach.org/direct/wireless.html#collision-avoidance" aria-label="转至 https://book.systemsapproach.org/direct/wireless.html#collision-avoidance" data-bare-link="true">https://book.systemsapproach.org/direct/wireless.html#collision-avoidance</a>），无线分发网络使用链路层进行操作（<a href="https://book.systemsapproach.org/direct/wireless.html#distribution-system" aria-label="转至 https://book.systemsapproach.org/direct/wireless.html#distribution-system" data-bare-link="true">https://book.systemsapproach.org/direct/wireless.html#distribution-system</a>）。与所有网络一样，安全性也是无线系统的首要关切（<a href="https://book.systemsapproach.org/direct/wireless.html#security-of-wireless-links" aria-label="转至 https://book.systemsapproach.org/direct/wireless.html#security-of-wireless-links" data-bare-link="true">https://book.systemsapproach.org/direct/wireless.html#security-of-wireless-links</a>）。蓝牙是一种广泛使用的无线网络（<a href="https://book.systemsapproach.org/direct/wireless.html#bluetooth-802-15-1" aria-label="转至 https://book.systemsapproach.org/direct/wireless.html#bluetooth-802-15-1" data-bare-link="true">https://book.systemsapproach.org/direct/wireless.html#bluetooth-802-15-1</a>）。</p>',
    'blk-00033': '<h2 data-type="title">分布式与去中心化系统</h2>',
    'para-00030':
        '<p id="para-00030">某些网络使用虚电路交换作为分组交换的替代技术（<a href="https://book.systemsapproach.org/internetworking/switching.html#virtual-circuit-switching" aria-label="转至 https://book.systemsapproach.org/internetworking/switching.html#virtual-circuit-switching" data-bare-link="true">https://book.systemsapproach.org/internetworking/switching.html#virtual-circuit-switching</a>）。异步传输模式（ATM）是依赖虚电路交换的著名网络技术实例（<a href="https://book.systemsapproach.org/internetworking/switching.html#asynchronous-transfer-mode-atm" aria-label="转至 https://book.systemsapproach.org/internetworking/switching.html#asynchronous-transfer-mode-atm" data-bare-link="true">https://book.systemsapproach.org/internetworking/switching.html#asynchronous-transfer-mode-atm</a>）。另一种选择是多协议标签交换，它结合了数据报的健壮性与灵活性以及虚电路交换的特性（<a href="https://book.systemsapproach.org/scaling/mpls.html" aria-label="转至 https://book.systemsapproach.org/scaling/mpls.html" data-bare-link="true">https://book.systemsapproach.org/scaling/mpls.html</a>）。</p>',
    'blk-00035': '<h2 data-type="title">互联网的发展史与内部机制</h2>',
    'para-00032':
        '<p id="para-00032">从历史上看，互联网一直依赖采用专用集成电路（ASIC）制造的专用设备，这使得网络开发十分耗时。硬件交换机改善了这一状况（<a href="https://book.systemsapproach.org/internetworking/impl.html#hardware-switch" aria-label="转至 https://book.systemsapproach.org/internetworking/impl.html#hardware-switch" data-bare-link="true">https://book.systemsapproach.org/internetworking/impl.html#hardware-switch</a>）。随着这一变化，软件定义网络变得更加普遍（<a href="https://book.systemsapproach.org/internetworking/impl.html#software-defined-networks" aria-label="转至 https://book.systemsapproach.org/internetworking/impl.html#software-defined-networks" data-bare-link="true">https://book.systemsapproach.org/internetworking/impl.html#software-defined-networks</a>）。</p>',
    'para-00033':
        '<p id="para-00033">度量（即链路开销）是路由选择以及选取合适算法处理该过程时需考虑的重要因素。ARPANET 为开发链路开销计算方法提供了试验平台（<a href="https://book.systemsapproach.org/internetworking/routing.html#metrics" aria-label="转至 https://book.systemsapproach.org/internetworking/routing.html#metrics" data-bare-link="true">https://book.systemsapproach.org/internetworking/routing.html#metrics</a>）。</p>',
}


def main():
    page_path = os.path.join(ROOT, 'data/books', BOOK, 'pages', SLUG + '.json')
    tr_path = os.path.join(ROOT, 'data/translations', BOOK, SLUG + '.json')
    page = json.load(open(page_path, encoding='utf-8'))
    ids = [b['id'] for b in page['blocks']]
    assert set(ids) == set(BLOCKS), (set(ids) - set(BLOCKS), set(BLOCKS) - set(ids))
    for b in page['blocks']:
        zh = BLOCKS[b['id']]
        b['zh'] = zh
        b['text_zh'] = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', zh)).strip()
        assert set(re.findall(r'href="([^"]+)"', b['en'])) == set(re.findall(r'href="([^"]+)"', zh)), b['id']
    page['title']['zh'] = TITLE_ZH
    page['status'] = 'translated'
    tr = {'title_zh': TITLE_ZH, 'blocks': {b['id']: b['zh'] for b in page['blocks']}}
    json.dump(page, open(page_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    json.dump(tr, open(tr_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print('appendix:', len(page['blocks']), 'blocks translated')


if __name__ == '__main__':
    main()
