# -*- coding: utf-8 -*-
"""D36-142: curated high-quality Chinese for preface (and other prose-heavy pages)."""
import json, os, re, sys
sys.path.insert(0, 'tools/translations')
from d36_142_core import BOOK, PDIR, TDIR

CLEAN = lambda h: re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h.replace('\xa0', ' '))).strip()

PREFACE = {
 'delete_me': '<p id="delete_me">欢迎使用 <em data-effect="italics">《微积分 第 2 卷》</em>，这是 OpenStax 的一项资源。编写本教材的目的是扩大学生获取高质量学习材料的机会，同时以低成本或免费的方式保持最高的学术严谨标准。</p>',
 'eip-320': '<p id="eip-320">OpenStax 是总部设在莱斯大学（Rice University）的非营利组织。我们的使命是让更多学生获得教育机会。我们于 2012 年出版了第一本开放许可的大学教科书；此后，馆藏已扩展到 20 多本大学课程及大学先修课程（Advanced Placement, AP）教材，每年有数十万学生使用。我们为提升学习效果而设计的自适应学习技术，通过个性化学习路径正在全国大学课程中试用。通过与慈善基金会及其他教育资源组织的合作与联盟，OpenStax 打破最常见的学习障碍，帮助学生和教师取得成功。</p>',
 'eip-463': '<p id="eip-463"><em data-effect="italics">《微积分 第 2 卷》</em>采用知识共享署名—非商业性使用—相同方式共享 4.0 国际许可协议（CC BY-NC-SA），这意味着您可以在注明 OpenStax 及其内容贡献者署名的前提下分发、混合和基于本内容创作，不得将内容用于商业目的，并须按相同的 CC BY-NC-SA 许可分发派生内容。</p>',
 'eip-626': '<p id="eip-626">由于我们的图书采用开放许可，您可以自由使用整本书，或选择最适合您课程需要的章节。您可自由重新编排内容，为学生指定教学大纲中的特定章节和节次，并按您偏好的顺序安排；甚至可以在教学大纲中直接提供本书网页版相应节次的链接。</p>',
 'eip-19': '<p id="eip-19">教师还可以选择创建 OpenStax 图书的定制版本。定制版本可通过校园书店以低成本的纸质版或电子版提供给学生。请访问 openstax.org 上的图书页面了解更多信息。</p>',
 'eip-459': '<p id="eip-459">所有 OpenStax 教材都经过严格的评审流程。然而，与任何专业级教科书一样，有时仍会出现错误。由于我们的图书在线发布，我们可以在教学上认为必要时定期更新。如您有勘误建议，请通过 openstax.org 上图书页面的链接提交。学科专家会审阅所有勘误建议。OpenStax 承诺对所有更新保持透明，因此您还可在图书页面查看以往勘误变更清单。</p>',
 'eip-643': '<p id="eip-643">您可以通过 openStax.org 免费在线阅读或下载 PDF 版，也可低价购买纸质版。</p>',
 'eip-35': '<p id="eip-35"><em data-effect="italics">微积分</em>面向典型的两至三学期普通微积分课程，融入创新特色以提升学生学习效果。本书引导学生掌握微积分的基本概念，并帮助他们理解这些概念如何应用于生活与周围世界。由于内容全面，我们分为三卷出版，以兼顾灵活性与教学实效。第 2 卷涵盖积分、微分方程、序列与级数、参数方程与极坐标。</p>',
 'eip-21': '<p id="eip-21">我们的<em data-effect="italics">《微积分 第 2 卷》</em>遵循全国大多数普通微积分课程的内容范围与顺序。我们努力使微积分对学生既有趣又易于理解，同时保持本学科固有的数学严谨性。基于这一目标，<em data-effect="italics">微积分</em>三卷内容经过精心编排，从基础概念到进阶主题形成合乎逻辑的递进，依托学生已有知识，并强调各主题之间以及理论与运用之间的联系。每一节的目标不仅是让学生识别概念，还能运用这些概念解决后续课程与未来职业中有用的问题。各章节的组织与教学特色是在 dedicate 的数学教育工作者共同贡献下开发与检验的。</p>',
 'blk-00019': '<ul><li>第 1 章：参数方程与极坐标</li><li>第 2 章：空间向量</li><li>第 3 章：多变量函数</li><li>第 4 章：多元函数求导</li><li>第 5 章：多重积分</li><li>第 6 章：向量微积分</li><li>第 7 章：二阶微分方程</li></ul>',
 'eip-377': '<p id="eip-377">在<em data-effect="italics">《微积分 第 2 卷》</em>中，您将看到呈现经典思想与方法的例题和习题，以及现代应用与方法。推导与解释基于经验丰富的微积分教师多年的课堂经验，力求在清晰与严谨之间取得经实践检验的平衡。激发学习兴趣的应用涵盖概率、生物学、生态学、商学、经济学，以及物理学、化学、工程学和计算机科学等重要领域。每章的<strong>学生项目</strong>为学生提供探索纯数学与应用数学有趣旁支的机会：从证明无理数的存在，到计算大峡谷天桥的质心，或跳伞者的极限速度。各章<strong>章首应用</strong>提出将在后文用本章思想解决的问题，包括胡佛大坝承受的水压力以及两次地震相对强度的比较。全书中以<strong>定义、法则</strong>与<strong>定理</strong>突出显示关键内容，并包含 60 余个<strong>证明</strong>。</p>',
 'eip-136': '<p id="eip-136">本章中的<strong>例题</strong>通过提出问题、给出解答，再让学生用“检查所学”环节练习相应技能来引导学习。本书还在每章末设置测评，让学生通过练习题应用所学。许多习题标有 <strong>[T]</strong>，表示可借助技术工具求解，包括计算器或计算机代数系统（Computer Algebra Systems, CAS）。部分习题的答案见书末<strong>答案键</strong>。本书还包含供教师使用的额外资源。</p>',
 'blk-00025': '<h4 data-type="title">超越函数的早期或晚期引入</h4>',
 'eip-963': '<p id="eip-963"><em data-effect="italics">《微积分 第 2 卷》</em>兼顾超越函数早期引入与晚期引入两种教学方案。指数函数与对数函数在第 2 章介绍；第 1 章也讨论这些函数的积分，供希望与其他函数类型一并讲授的教师选用。这些讨论放在独立小节中，偏好等到给出积分定义后再讲授指数与对数求导推导的教师可以跳过。</p>',
 'eip-683': '<p id="eip-683">我们的美术设计旨在通过清晰有效的插图、图表和照片帮助学生理解概念。</p>',
 'eip-id1170035136121': '<p id="eip-id1170035136121">我们为学生和教师收集了额外资源，包括入门指南、教师解答手册和 PowerPoint 幻灯片。教师资源需要经认证的教师账户，可在 openstax.org 登录页面申请。欢迎利用这些资源补充您的 OpenStax 教材。</p>',
 'eip-id1473113': '<p id="eip-id1473113">OpenStax 的合作伙伴是我们在全世界范围内向学生与教师提供价格合理、易于获取的高质量学习材料这一使命中的盟友。其工具以低成本与我们的 OpenStax 书目无缝集成。如需获取您所用教材的合作伙伴资源，请访问 openstax.org 上的图书页面。</p>',
 'fs-id1169977081770': '<p id="fs-id1169977081770"><strong>Gilbert Strang，麻省理工学院</strong><span data-type="newline"><br></span> Strang 博士 1959 年获加州大学洛杉矶分校（UCLA）博士学位，此后一直在麻省理工学院（MIT）讲授数学。他的在线微积分教科书是他出版的十一部著作之一，也是我们最终成果的基础；我们针对当今学生对其进行了更新。Strang 是屡获荣誉的数学家，曾任牛津大学罗德学者。</p>',
 'eip-175': '<p id="eip-175"><strong>Edwin "Jed" Herman，威斯康星大学史蒂文斯角分校</strong><span data-type="newline"><br></span> Herman 博士 1985 年获哈维穆德学院数学学士学位，1987 年获 UCLA 数学硕士学位，1997 年获俄勒冈大学数学博士学位。现任威斯康星大学史蒂文斯角分校教授。他有 20 余年大学数学教学经验，担任学生研究导师，具有课程开发与设计经验，同时也是桌游设计与爱好者。</p>',
 'eip-377b': '',
}

HEADING_MAP = {
 'Acerca de OpenStax': '关于 OpenStax',
 'Sobre los recursos de OpenStax': '关于 OpenStax 资源',
 'Personalización': '个性化',
 'Acceso gratuito': '免费获取',
 'Apoyo a los estudiantes': '学生支持',
 'Para los instructores': '教师资源',
 'Revisión por pares': '同行评审',
 'Características': '特色',
 'Licencia': '许可',
 'Erratas': '勘误',
 'Personalización y重新mezcla': '定制与重组',
 'Momentos trascendentales tempranos o tardíos': '超越函数的早期或晚期引入',
}

def apply():
    slug = 'prefacio'
    pp = os.path.join(PDIR, slug + '.json')
    tp = os.path.join(TDIR, slug + '.json')
    page = json.load(open(pp, encoding='utf-8'))
    tr = json.load(open(tp, encoding='utf-8'))
    for blk in page['blocks']:
        bid = blk['id']
        if bid in PREFACE:
            zh = PREFACE[bid]
        else:
            txt = CLEAN(blk['zh'])
            if txt in HEADING_MAP:
                tag = re.match(r'<(h[1-6])', blk['en'])
                t = tag.group(1) if tag else 'h3'
                zh = f'<{t} data-type="title">{HEADING_MAP[txt]}</{t}>'
            else:
                continue
        blk['zh'] = zh
        blk['text_zh'] = CLEAN(zh)
        tr['blocks'][bid] = zh
    with open(pp, 'w', encoding='utf-8') as f:
        json.dump(page, f, ensure_ascii=False, indent=2)
    with open(tp, 'w', encoding='utf-8') as f:
        json.dump(tr, f, ensure_ascii=False, indent=2)
    print('prefacio curated:', len(PREFACE))

if __name__ == '__main__':
    apply()
