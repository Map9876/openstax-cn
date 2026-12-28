# -*- coding: utf-8 -*-
"""D36-114 学习目标/复习题/关键术语常见句型人工精译表（最长优先匹配）。"""
import re, html as H

QA = [
 ('How are life history patterns influenced by natural selection?', '生活史格局如何受到自然选择的影响？'),
 ('What are different life history patterns, and how do different reproductive strategies affect species survival?',
  '有哪些不同的生活史格局？不同的繁殖策略如何影响物种的存活？'),
 ('How do population growth and carrying capacity affect the evolution of life history traits?',
  '种群增长与环境容纳量如何影响生活史性状的演化？'),
 ('What are the characteristics of and differences between exponential and logistic growth patterns?',
  '指数增长与逻辑斯谛增长格局各有哪些特征，二者有何差异？'),
 ('What are examples of exponential and logistic growth in natural populations?',
  '自然种群中指数增长与逻辑斯谛增长有哪些实例？'),
 ('What factors limit population growth, and how do they operate?',
  '哪些因素限制种群增长，它们如何发挥作用？'),
 ('How do density-dependent and density-independent factors regulate population size?',
  '密度依赖因素与非密度依赖因素如何调节种群大小？'),
 ('What are the basic stages in the biogeochemical cycles of water, nitrogen, phosphorus, and sulfur?',
  '水、氮、磷和硫的生物地球化学循环有哪些基本阶段？'),
 ('How have human activities impacted these biogeochemical cycles, and what are the potential consequences for Earth?',
  '人类活动如何影响这些生物地球化学循环？对地球可能产生哪些后果？'),
 ('What are the different types of biodiversity?', '生物多样性有哪些不同类型？'),
 ('Why can biodiversity be described as the equilibrium of naturally fluctuating rates of extinction and speciation?',
  '为什么生物多样性可被描述为自然波动的灭绝速率与物种形成速率之间的平衡？'),
 ('What are examples of historical causes of mass extinctions?', '历史上大灭绝的原因有哪些实例？'),
 ('What is the difference between innate and learned behaviors?', '先天行为与学习行为有何区别？'),
 ('What is innate behavior?', '什么是先天行为？'),
 ('What is a pheromone?', '什么是信息素？'),
 ('What survivorship pattern can be used to describe humans?', '哪种存活曲线可用来描述人类？'),
 ('Which type of dispersal pattern is characterized by even spacing between individuals in the population?',
  '哪种分布格局的特征是种群中个体间距均匀？'),
 ('Which of the following statements can be made about the mark and recapture method of counting population numbers?',
  '关于标志重捕法统计种群数量，以下哪项说法是正确的？'),
 ('Which of the following is associated with long-term parental care?', '以下哪项与长期亲代抚育相关？'),
 ('Which of the following conditions is inversely related with fecundity?', '以下哪项条件与生育力呈负相关？'),
 ('What is the process of nitrogen fixation and how does it relate to crop rotation in agriculture?',
  '固氮作用的过程是什么？它与农业中的轮作有何关系？'),
 ('How did fertilizer runoff produce a dead zone in the Chesapeake Bay?',
  '肥料径流如何在切萨皮克湾形成死亡区？'),
 ('What are the differences and similarities between food chains and food webs?',
  '食物链与食物网有何异同？'),
 ('Why is long-term parental care not associated with having many offspring during a reproductive episode?',
  '为什么长期亲代抚育与一次繁殖中产生大量后代不相关？'),
 ('If the type of organism and the type of the habitat are known, what would be easiest to predict?',
  '如果已知生物类型和栖息地类型，最容易预测的是什么？'),
]

CD = {k: H.escape(v, quote=True) for k, v in QA}

def apply(h):
    """Replace known English question strings inside HTML text/attribute nodes."""
    parts = re.split(r'(<[^>]+>)', h)
    out = []
    for p in parts:
        if not p: continue
        if p.startswith('<'):
            def repl(m):
                name, val = m.group(1), m.group(2)
                if name in ('alt','data-alt','data-summary','aria-label') and val in CD:
                    return f'{name}="{CD[val]}"'
                return m.group(0)
            out.append(re.sub(r'\b(alt|data-alt|data-summary|aria-label)="([^"]*)"', repl, p))
        else:
            s = p.strip()
            if s in CD:
                out.append(p.replace(s, CD[s]))
            else:
                out.append(p)
    return ''.join(out)
