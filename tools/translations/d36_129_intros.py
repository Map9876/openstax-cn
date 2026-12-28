# -*- coding: utf-8 -*-
"""D36-129 三章导论与开篇图精译。"""
import json, re, sys
sys.path.insert(0, 'tools/translations')
from d36_129_apply import apply, BOOK
from d36_129_short import TITLES
from d36_129_helper import fig_zh, wrap, p_zh

INTRO = {
 '9-introduction': {
  'OSX_Ethics_09_00_Opener': (
   '本图以创业、广告、保险与医疗照护四个场景呈现商业伦理议题：创业者权衡利润与责任，广告商面对说服与操纵的界限，保险业在风险定价与公平之间取舍，医疗机构则思考可及性与成本。',
   '一幅由四个场景组成的拼图，分别表现创业、广告、保险与医疗照护中的商业伦理抉择。'),
  'fs-idm372986336':
   '作为消费者、员工和社区成员，我们随处可见商业对社会福祉或伤害的影响。有些职业路径因其社会影响力以及对商科学生的吸引力而受到格外审视。这些职业的支持者与批评者都研究了它们所引发的独特伦理议题；有意进入这些领域的人，应当认真考量这些研究成果，以判断收益是否超过潜在风险。',
  'fs-idm361003152':
   '例如，创业让人有机会亲手创建企业、追求利润，但也要付出个人与财务代价。如果大多数创业企业最终失败，那么潜在回报是否被过度渲染？广告驱动销售，但其主张是否诚实，包括社交媒体在内的投放平台是否善意行事？它们是否对易受骗者和年轻人施加不当或有偏见的影响？保险固然必要，但面对日益危险的自然灾害，财产保险公司应承担怎样恰当且合乎伦理的角色？美国医疗支出极其高昂，尤其与其他工业化国家相比，而医疗服务往往只有有能力支付者才能获得。优质医疗应当是所有人的权利，而非少数人的特权吗？',
 },
 '10-introduction': {
  'OSX_Ethics_10_00_RobotHand': (
   '机械手与数字网络象征新技术正在重塑工作场所：远程办公、园区式办公、弹性用工以及机器人与人工智能，共同带来效率与伦理上的双重课题。',
   '一只机器人手臂与代表数字连接的图形，象征技术与自动化对未来工作场所的影响。'),
  'fs-idm230191200':
   '自十八世纪起，在西方世界的大部分地区，工业革命把工作从家庭与手工工场转移到工厂和办公室，塑造了此后数百年的劳动组织方式。而如今，信息技术、全球竞争与自动化正在再次改变工作的地点、时间与形态。',
  'fs-idm202173712':
   '岗位共享与弹性工时作为传统工作模式的替代方案应运而生，远程办公、压缩工作周以及零工经济与共享获取经济也日益普遍。这些安排既可能提升自主性与效率，也可能带来公平、保障与监督方面的新问题。',
  'fs-idm212209984':
   '你将如何帮助员工应对机器人进入工作场所带来的影响（⟦0⟧图 10.1⟦1⟧），或管理外包与独立承包团队？本章将考察这些变化背后的伦理责任，并探讨管理者如何在创新与人的尊严之间取得平衡。',
 },
 '11-introduction': {
  'OSX_Ethics_11_00_RoadAhead': (
   '一条向前延伸的道路象征职业伦理之旅：商业伦理从你当下的位置出发，伴随一套价值与责任，引领你走向人生与职业生涯的下一程。',
   '一条延伸向远方的道路图形，象征以伦理价值为指引的职业与人生旅程。'),
  'fs-idm231541056':
   '尽管这些属于商业决策，我们在工作中作出的选择却带有个人色彩，因为它们反映了我们的价值观，也影响身边人的生活质量。',
  'fs-idm226981584':
   '起初要找准方向或许不易，但每作出一次趋于完整的决定，道路便会更清晰一分（⟦0⟧）。本书以商业伦理的诸多议题收束，意在提醒我们：职业成功与合乎伦理地生活并不矛盾，二者可以彼此成就。',
 },
}

OUTLINE = {
 '9-introduction': ['9.1 创业与初创文化', '9.2 广告的影响', '9.3 保险业', '9.4 医疗服务提供中的伦理议题'],
 '10-introduction': ['10.1 远程办公多一点还是少一点？', '10.2 工作场所园区', '10.3 传统工作模式的替代方案', '10.4 机器人、人工智能与未来工作场所'],
 '11-introduction': ['11.1 不断演变环境中的商业伦理', '11.2 恪守伦理观', '11.3 成为合乎伦理的职业人', '11.4 在商业世界中有所作为'],
}

TITLE_HEAD = {'Chapter Outline': '本章大纲', 'Introduction': '导论'}

def build():
    out = {}
    for slug, data in INTRO.items():
        d = json.load(open(f'data/books/{BOOK}/pages/{slug}.json'))
        m = {}
        for b in d['blocks']:
            bid, tag, en = b['id'], b['tag'], b['en']
            if bid.startswith('title-'):
                z = re.sub(r'>([^<]*)<', lambda x: '>' + TITLE_HEAD.get(x.group(1).strip(), x.group(1)) + '<', en)
                m[bid] = z
            elif bid == 'blk-00001' and tag == 'h2':
                m[bid] = '<h2 class="os-title">本章大纲</h2>'
            elif bid == 'blk-00003' and tag == 'ul':
                z = en
                for t in OUTLINE[slug]:
                    z = re.sub(r'(<span data-type="" itemprop="" class="os-text">)[^<]*(</span>)',
                               lambda mm: mm.group(1) + t + mm.group(2), z, count=1)
                it = iter(OUTLINE[slug])
                z = re.sub(r'aria-label="Go to Section [^"]*"', lambda mm: 'aria-label="前往' + next(it) + '"', z)
                m[bid] = z
            elif tag == 'h2' and 'titlecreatedbycookbook' in bid:
                m[bid] = re.sub(r'<span data-type="" itemprop="" class="os-text">Introduction</span>',
                                '<span data-type="" itemprop="" class="os-text">导论</span>', en)
            elif tag == 'div' and 'os-figure' in en:
                cap, alt = data[bid]
                m[bid] = fig_zh(en, cap, alt)
            elif tag == 'p':
                txt = data[bid]
                m[bid] = p_zh(en, txt) if '⟦' in txt else wrap(en, txt)
            else:
                raise RuntimeError(f'unexpected {slug}/{bid}/{tag}')
        out[slug] = m
    return out

if __name__ == '__main__':
    apply(build(), TITLES)
