# -*- coding: utf-8 -*-
"""D36-055 问句与习题模板。"""
import re
from d36_055_zh import cleanup, translate_tokens as tt
from d36_055_fix import np, clause

QA = [
 (r'^Which of the following is not (.+?)\?$', lambda m: '以下哪项不是' + np(m.group(1)) + '？'),
 (r'^Which of the following is (.+?)\?$', lambda m: '以下哪项是' + np(m.group(1)) + '？'),
 (r'^Which of the following (.+?)\?$', lambda m: '以下哪项' + tt(m.group(1)) + '？'),
 (r'^Which of these (.+?)\?$', lambda m: '以下哪项' + tt(m.group(1)) + '？'),
 (r'^Which (.+?)\?$', lambda m: '哪项' + tt(m.group(1)) + '？'),
 (r'^What is the (.+?)\?$', lambda m: np(m.group(1)) + '是什么？'),
 (r'^What are the (.+?)\?$', lambda m: np(m.group(1)) + '有哪些？'),
 (r'^What is (.+?)\?$', lambda m: np(m.group(1)) + '是什么？'),
 (r'^What are (.+?)\?$', lambda m: np(m.group(1)) + '有哪些？'),
 (r'^Why is (.+?)\?$', lambda m: '为什么' + clause(m.group(1)) + '？'),
 (r'^Why does (.+?)\?$', lambda m: '为什么' + clause(m.group(1)) + '？'),
 (r'^How does (.+?)\?$', lambda m: clause(m.group(1)) + '如何发生？'),
 (r'^How is (.+?)\?$', lambda m: clause(m.group(1)) + '如何？'),
 (r'^Where is (.+?)\?$', lambda m: np(m.group(1)) + '位于何处？'),
 (r'^Compare and contrast (.+?) and (.+?)\.$', lambda m: '比较' + np(m.group(1)) + '与' + np(m.group(2)) + '的异同。'),
 (r'^Compare (.+?) with (.+?)\.$', lambda m: '比较' + np(m.group(1)) + '与' + np(m.group(2)) + '。'),
 (r'^Distinguish between (.+?) and (.+?)\.$', lambda m: '区分' + np(m.group(1)) + '与' + np(m.group(2)) + '。'),
 (r'^Explain why (.+?)\.$', lambda m: '解释为何' + clause(m.group(1)) + '。'),
 (r'^Explain how (.+?)\.$', lambda m: '解释' + clause(m.group(1)) + '如何发生。'),
 (r'^Explain (.+?)\.$', lambda m: '解释' + clause(m.group(1)) + '。'),
 (r'^Describe how (.+?)\.$', lambda m: '描述' + clause(m.group(1)) + '如何发生。'),
 (r'^Describe the (.+?) of (.+?)\.$', lambda m: '描述' + np(m.group(2)) + '的' + np(m.group(1)) + '。'),
 (r'^Describe (.+?)\.$', lambda m: '描述' + np(m.group(1)) + '。'),
 (r'^Discuss the role of (.+?) in (.+?)\.$', lambda m: '讨论' + np(m.group(1)) + '在' + np(m.group(2)) + '中的作用。'),
 (r'^Discuss (.+?)\.$', lambda m: '讨论' + np(m.group(1)) + '。'),
 (r'^Define (.+?)\.$', lambda m: '定义' + np(m.group(1)) + '。'),
 (r'^Identify (.+?)\.$', lambda m: '指出' + np(m.group(1)) + '。'),
 (r'^List (.+?)\.$', lambda m: '列出' + np(m.group(1)) + '。'),
 (r'^Outline (.+?)\.$', lambda m: '概述' + np(m.group(1)) + '。'),
 (r'^Summarize (.+?)\.$', lambda m: '概述' + np(m.group(1)) + '。'),
 (r'^(.+?) is (?:also )?(?:called|known as) (.+?)\.$', lambda m: np(m.group(1)) + '称为' + np(m.group(2)) + '。'),
 (r'^(.+?) is (?:a|an) (.+?) (?:that|which) (.+?)\.$', lambda m: np(m.group(1)) + '是一种' + np(m.group(2)) + '，其' + clause(m.group(3)) + '。'),
 (r'^(.+?) is (?:a|an) (.+?)\.$', lambda m: np(m.group(1)) + '是一种' + np(m.group(2)) + '。'),
 (r'^(.+?) are (.+?)\.$', lambda m: np(m.group(1)) + '是' + np(m.group(2)) + '。'),
 (r'^(.+?) consists of (.+?)\.$', lambda m: np(m.group(1)) + '由' + np(m.group(2)) + '组成。'),
 (r'^(.+?) includes (.+?)\.$', lambda m: np(m.group(1)) + '包括' + np(m.group(2)) + '。'),
 (r'^(.+?) forms (.+?)\.$', lambda m: np(m.group(1)) + '构成' + np(m.group(2)) + '。'),
 (r'^(.+?) is located (?:in|on|at|between|within) (?:the )?(.+?)\.$', lambda m: np(m.group(1)) + '位于' + np(m.group(2)) + '。'),
 (r'^(.+?) attaches to (?:the )?(.+?)\.$', lambda m: np(m.group(1)) + '附着于' + np(m.group(2)) + '。'),
 (r'^(.+?) articulates with (?:the )?(.+?)\.$', lambda m: np(m.group(1)) + '与' + np(m.group(2)) + '构成关节。'),
 (r'^(.+?) protects (.+?)\.$', lambda m: np(m.group(1)) + '保护' + np(m.group(2)) + '。'),
 (r'^(.+?) supports (.+?)\.$', lambda m: np(m.group(1)) + '支持' + np(m.group(2)) + '。'),
 (r'^(.+?) allows (.+?) to (.+?)\.$', lambda m: np(m.group(1)) + '使' + np(m.group(2)) + '能够' + clause(m.group(3)) + '。'),
 (r'^(.+?) ________\.$', lambda m: np(m.group(1)) + '________。'),
]

def translate(s):
    t = s.strip()
    for pat, fn in QA:
        m = re.match(pat, t, flags=re.I)
        if m:
            return cleanup(fn(m))
    return None
