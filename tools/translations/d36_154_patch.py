# -*- coding: utf-8 -*-
"""D36-154: targeted QA patches on translated text (tags/math protected)."""
import json, os, re, sys
sys.path.insert(0, 'tools/translations')
import d36_154_engine as eng
import d36_154_lex as LEX

BOOK = 'calculus-volume-3'
PDIR = os.path.join('data/books', BOOK, 'pages')
TDIR = os.path.join('data/translations', BOOK)

# Exact whole-block overrides for structural/navigation blocks
EXACT = {
 '7-chapter-review': {},
}

# Ordered regex fixes applied to visible Chinese text outside math/tags
RULES = [
 # normalization of placeholders, punctuation, and leftover English glue
 (r'到求解到', '求解'),
 (r'到求', '求'),
 (r'求解到', '求解'),
 (r'是的系数', '的系数'),
 (r'的是', '是'),
 (r'的是的', '是的'),
 (r'（或', '（或'),
 (r'的的根', '的根'),
 (r'求的根特征方程', '求特征方程的根'),
 (r'的形式一般解', '通解的形式'),
 (r'的通解余方程', '余方程的通解'),
 (r'求特定解', '求一个特解'),
 (r'一般解', '通解'),
 (r'特定解', '特解'),
 (r'边界-值问题', '边值问题'),
 (r'初始-值问题', '初值问题'),
 (r'初始-值与边界-值问题', '初值问题与边值问题'),
 (r'弹簧-质量系', '弹簧—质量系统'),
 (r'弹簧-质量系统', '弹簧—质量系统'),
 (r'第二-阶', '二阶'),
 (r'第一-阶', '一阶'),
 (r'第 (\d+) 章引言', r'第 \1 章 引言'),
 (r'电流在 RLC 级数电路', 'RLC 串联电路中的电荷与电流'),
 (r'RLC 级数电路', 'RLC 串联电路'),
 (r'级数电路', '串联电路'),
 (r'指方向 C', '方向 C'),
 (r'“行列式。', '行列式'),
 (r'“outflowing-ness。', '外流性'),
 (r'“', ''),
 (r'”', ''),
 (r'做不', '不'),
 (r'此处是', '存在'),
 (r'此处存在', '存在'),
 (r'此处是无', '不存在'),
 (r'此处是无项', '不存在任何项'),
 (r'存在是无项', '不存在任何项'),
 (r'线性依赖', '线性相关'),
 (r'线性独立', '线性无关'),
 (r'一阶方程与', '一阶方程与'),
 (r'是称为到是', '称为'),
 (r'是称为到', '称为'),
 (r'称为到是', '称为'),
 (r'是成立', '成立'),
 (r'相同是成立的', '同样成立'),
 (r'取决于在', '取决于'),
 (r'取决于是否', '取决于是否'),
 (r'使用到', '用于'),
 (r'到模型', '建模'),
 (r'模型', '模型'),
 (r'可以是使用到', '可用于'),
 (r'可以是写成', '可写成'),
 (r'可以是分类', '可分为'),
 (r'可以是描述', '可描述'),
 (r'可以是表示', '可表示'),
 (r'可以是求值', '可求值'),
 (r'可以是', '可以'),
 (r'被使用到', '被用于'),
 (r'使用到', '用'),
 (r'在的形式', '的形式'),
 (r'在形式', '形式'),
 (r'写成在形式', '写成如下形式'),
 (r'使得', '使得'),
 (r'与令', '并令'),
 (r'与 f \( t \)', '与 f(t)'),
 (r'一些的', '一些'),
 (r'某些的', '某些'),
 (r'某些的这些', '其中一些'),
 (r'所有的项', '所有项'),
 (r'所有项在此', '此方程中所有项'),
 (r'两者之一', '要么'),
 (r'任一 y', 'y'),
 (r'或一的它的导数', '或其导数'),
 (r'它的任何导数', '它的任何导数'),
 (r'的它的导数', '的导数'),
 (r'的它的', '的'),
 (r'相等符号', '等号'),
 (r'等于符号', '等号'),
 (r'在右边', '在右边'),
 (r'右边的等于', '等号右边的'),
 (r'做不包含', '不包含'),
 (r'做不继续', '不再继续'),
 (r'做不', '不'),
 (r'有由于', '已经'),
 (r'有由于 scaled', '已扩展到'),
 (r'欢迎 到', '欢迎阅读'),
 (r'微积分体积 3', '《微积分（第 3 卷）》'),
 (r'微积分 体积 3', '《微积分（第 3 卷）》'),
 (r'高-quality', '高质量'),
 (r'high-quality', '高质量'),
 (r'low-cost', '低成本'),
 (r'低-成本', '低成本'),
 (r'openly licensed', '开放许可'),
 (r'短文', '短文'),
 (r'的系', '的系统'),
 (r'弹簧-质量系', '弹簧—质量系统'),
 (r'在不同次', '在不同时刻'),
 (r'在二不同次', '在两个不同时刻'),
 (r'在不同 times', '在不同时刻'),
 (r'这样的如', '例如'),
 (r'位置的弹簧—质量系统', '弹簧—质量系统的位置'),
 (r'条件的给出', '给出'),
 (r'条件该给出', '给出'),
 (r'方程如 此', '像这样的方程'),
 (r'方程如此', '像这样的方程'),
 (r'在其 每个项', '其中每一项'),
 (r'在其每个项', '其中每一项'),
 (r'每个项包含', '每一项都包含'),
 (r'是称为', '称为'),
 (r'是给出为', '给出为'),
 (r'是定义为', '定义为'),
 (r'是位于', '位于'),
 (r'是相对', '相对'),
 (r'是称为到是', '称为'),
 (r'是例的', '是一个例子'),
 (r'是第二常见应用', '是第二个常见应用'),
 (r'是写成', '旨在'),
 (r'是写成到增加', '旨在增加'),
 (r'是部分的 Rice', '是赖斯大学的一部分'),
 (r'是求得', '求得'),
 (r'是未定义', '未定义'),
 (r'等于到零当', '等于零当'),
 (r'等于到', '等于'),
 (r'临界点 \(', '临界点（'),
 (r'并且', '并且'),
 (r'以……为中心在', '以……为中心'),
 (r' \(\s*\)', ''),
 (r'(?<=\d)\.(?=\d)', '.'),
 (r'(?<=\d),(?=\d)', ','),
 (r' \( ?([A-Za-z0-9.,+\-−]+) ?\)', r'（\1）'),
 (r'(?<=[\u4e00-\u9fff]),(?=\s|$)', '，'),
 (r'([，。；：])\s+', r'\1'),
 (r'([一-鿿])\s+([一-鿿])', r'\1\2'),
 (r' {2,}', ' '),
]

def patch(s):
    protected = []
    def stash(m):
        protected.append(m.group(0))
        return f'\x01{len(protected)-1}\x02'
    s = eng.PROTECT.sub(stash, s)
    for pat, repl in RULES:
        s = re.sub(pat, repl, s)
    s = re.sub(r'\x01(\d+)\x02', lambda m: protected[int(m.group(1))], s)
    return s

def main():
    quota = set('''6-key-terms 6-key-equations 6-key-concepts 6-review-exercises 7-introduction 7-1-second-order-linear-equations 7-2-nonhomogeneous-linear-equations 7-3-applications 7-4-series-solutions-of-differential-equations 7-chapter-review 7-key-terms 7-key-equations 7-key-concepts 7-review-exercises a-table-of-integrals b-table-of-derivatives c-review-of-pre-calculus answer-key chapter-1 chapter-2 chapter-3 chapter-4 chapter-5 chapter-6 chapter-7 index preface 1-introduction 1-1-parametric-equations 1-2-calculus-of-parametric-curves 1-3-polar-coordinates 1-4-area-and-arc-length-in-polar-coordinates 1-5-conic-sections 1-chapter-review 1-key-terms 1-key-equations'''.split())
    for slug in sorted(quota):
        pp = os.path.join(PDIR, slug + '.json')
        tp = os.path.join(TDIR, slug + '.json')
        if not os.path.exists(tp): continue
        page = json.load(open(pp, encoding='utf-8'))
        tr = json.load(open(tp, encoding='utf-8'))
        if page.get('status') != 'translated': continue
        changed = False
        for b in page['blocks']:
            bid = b['id']
            zh = tr['blocks'].get(bid, b.get('zh', ''))
            nz = patch(zh)
            if nz != zh:
                tr['blocks'][bid] = nz
                b['zh'] = nz
                b['text_zh'] = eng.clean_text(nz)
                changed = True
        if changed:
            json.dump(page, open(pp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
            json.dump(tr, open(tp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
            print('patched', slug)

if __name__ == '__main__':
    main()
