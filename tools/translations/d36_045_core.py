# -*- coding: utf-8 -*-
"""D36-045 anatomy-and-physiology ch7-10 translation core."""
import json, re, html as htmllib

BOOK = 'anatomy-and-physiology'

TITLES = {
 '7-1-divisions-of-the-skeletal-system': '7.1 骨骼系统的分部',
 '7-2-the-skull': '7.2 颅骨', '7-3-the-vertebral-column': '7.3 脊柱',
 '7-4-the-thoracic-cage': '7.4 胸廓', '7-5-embryonic-development-of-the-axial-skeleton': '7.5 中轴骨骼的胚胎发育',
 '7-key-terms': '关键术语', '7-chapter-review': '本章小结', '7-interactive-link-questions': '互动链接题',
 '7-review-questions': '复习题', '7-critical-thinking-questions': '批判性思考题',
 '8-introduction': '引言', '8-1-the-pectoral-girdle': '8.1 肩带',
 '8-2-bones-of-the-upper-limb': '8.2 上肢骨', '8-3-the-pelvic-girdle-and-pelvis': '8.3 骨盆带与骨盆',
 '8-4-bones-of-the-lower-limb': '8.4 下肢骨', '8-5-development-of-the-appendicular-skeleton': '8.5 附肢骨骼的发育',
 '8-key-terms': '关键术语', '8-chapter-review': '本章小结', '8-interactive-link-questions': '互动链接题',
 '8-review-questions': '复习题', '8-critical-thinking-questions': '批判性思考题',
 '9-introduction': '引言', '9-1-classification-of-joints': '9.1 关节的分类',
 '9-2-fibrous-joints': '9.2 纤维关节', '9-3-cartilaginous-joints': '9.3 软骨关节',
 '9-4-synovial-joints': '9.4 滑膜关节', '9-5-types-of-body-movements': '9.5 身体运动的类型',
 '9-6-anatomy-of-selected-synovial-joints': '9.6 若干滑膜关节的解剖',
 '9-7-development-of-joints': '9.7 关节的发育', '9-key-terms': '关键术语',
 '9-chapter-review': '本章小结', '9-interactive-link-questions': '互动链接题',
 '9-review-questions': '复习题', '9-critical-thinking-questions': '批判性思考题',
 '10-introduction': '引言', '10-1-overview-of-muscle-tissues': '10.1 肌肉组织概述',
}

LABELS = {
 'Chapter Objectives': '本章目标', 'Learning Objectives': '学习目标', 'Interactive Link': '互动链接',
 'Everyday Connection': '生活联系', 'Career Connection': '职业联系', 'Homeostatic Imbalances': '稳态失衡',
 'Aging and the...': '衰老与……', 'Disorders of the...': '……的失调', 'Diseases of the...': '……的疾病',
 'Skeletal System': '骨骼系统', 'Joints': '关节', 'Vertebral Column': '脊柱',
 'Cleft Lip and Cleft Palate': '唇裂与腭裂', 'Chiropractor': '脊椎按摩师',
 'Craniosynostosis': '颅缝早闭', 'Appendicular System: Fractures of Upper Limb Bones': '附肢系统：上肢骨骨折',
 'Forensic Pathology and Forensic Anthropology': '法医病理学与法医人类学', 'Runner’s Knee': '跑步膝',
 'Appendicular System: Congenital Clubfoot': '附肢系统：先天性马蹄内翻足', 'Bursitis': '滑囊炎',
 'Key Terms': '关键术语', 'Chapter Review': '本章小结', 'Interactive Link Questions': '互动链接题',
 'Review Questions': '复习题', 'Critical Thinking Questions': '批判性思考题', 'Introduction': '引言',
}

HEADINGS = {
 'The Axial Skeleton': '中轴骨骼', 'The Appendicular Skeleton': '附肢骨骼',
 'Anterior View of Skull': '颅骨前面观', 'Lateral View of Skull': '颅骨侧面观',
 'Posterior View of Skull': '颅骨后面观', 'Bones of the Brain Case': '脑颅骨',
 'Parietal Bone': '顶骨', 'Temporal Bone': '颞骨', 'Frontal Bone': '额骨',
 'Occipital Bone': '枕骨', 'Sphenoid Bone': '蝶骨', 'Ethmoid Bone': '筛骨',
 'Sutures of the Skull': '颅缝', 'Facial Bones of the Skull': '面颅骨',
 'Maxillary Bone': '上颌骨', 'Palatine Bone': '腭骨', 'Zygomatic Bone': '颧骨',
 'Nasal Bone': '鼻骨', 'Lacrimal Bone': '泪骨', 'Inferior Nasal Conchae': '下鼻甲',
 'Vomer Bone': '犁骨', 'Mandible': '下颌骨', 'The Orbit': '眶',
 'The Nasal Septum and Nasal Conchae': '鼻中隔与鼻甲', 'Cranial Fossae': '颅窝',
 'Anterior Cranial Fossa': '颅前窝', 'Middle Cranial Fossa': '颅中窝',
 'Posterior Cranial Fossa': '颅后窝', 'Paranasal Sinuses': '鼻旁窦', 'Hyoid Bone': '舌骨',
 'Regions of the Vertebral Column': '脊柱的分段', 'Curvatures of the Vertebral Column': '脊柱的弯曲',
 'Abnormal Curvatures of the Vertebral Column': '脊柱的异常弯曲',
 'General Structure of a Vertebra': '椎骨的一般结构', 'Regional Modifications of Vertebrae': '各段椎骨的特点',
 'Cervical Vertebrae': '颈椎', 'Thoracic Vertebrae': '胸椎', 'Lumbar Vertebrae': '腰椎',
 'Sacrum and Coccyx': '骶骨与尾骨', 'Intervertebral Discs and Ligaments of the Vertebral Column': '椎间盘与脊柱韧带',
 'Intervertebral Disc': '椎间盘', 'Ligaments of the Vertebral Column': '脊柱的韧带',
 'Sternum': '胸骨', 'Ribs': '肋', 'Parts of a Typical Rib': '典型肋的结构', 'Rib Classifications': '肋的分类',
 'Development of the Skull': '颅骨的发育', 'Development of the Vertebral Column and Thoracic cage': '脊柱与胸廓的发育',
 'Clavicle': '锁骨', 'Scapula': '肩胛骨', 'Humerus': '肱骨', 'Ulna': '尺骨', 'Radius': '桡骨',
 'Carpal Bones': '腕骨', 'Metacarpal Bones': '掌骨', 'Phalanx Bones': '指骨',
 'Hip Bone': '髋骨', 'Ilium': '髂骨', 'Ischium': '坐骨', 'Pubis': '耻骨', 'Pelvis': '骨盆',
 'Comparison of the Female and Male Pelvis': '女性与男性骨盆的比较',
 'Femur': '股骨', 'Patella': '髌骨', 'Tibia': '胫骨', 'Fibula': '腓骨',
 'Tarsal Bones': '跗骨', 'Metatarsal Bones': '跖骨', 'Phalanges': '趾骨', 'Arches of the Foot': '足弓',
 'Limb Growth': '肢体的生长', 'Ossification of Appendicular Bones': '附肢骨的骨化',
 'Structural Classification of Joints': '关节的结构分类', 'Functional Classification of Joints': '关节的功能分类',
 'Synarthrosis': '不动关节', 'Amphiarthrosis': '微动关节', 'Diarthrosis': '动关节',
 'Suture': '缝', 'Syndesmosis': '韧带联合', 'Gomphosis': '钉嵌关节',
 'Synchondrosis': '软骨结合', 'Symphysis': '联合',
 'Structural Features of Synovial Joints': '滑膜关节的结构特征',
 'Additional Structures Associated with Synovial Joints': '滑膜关节的附属结构',
 'Types of Synovial Joints': '滑膜关节的类型', 'Pivot Joint': '车轴关节', 'Hinge Joint': '滑车关节',
 'Condyloid Joint': '髁状关节', 'Saddle Joint': '鞍状关节', 'Plane Joint': '平面关节',
 'Ball-and-Socket Joint': '球窝关节', 'Flexion and Extension': '屈与伸',
 'Abduction and Adduction': '外展与内收', 'Circumduction': '环转', 'Rotation': '旋转',
 'Supination and Pronation': '旋后与旋前', 'Dorsiflexion and Plantar Flexion': '背屈与跖屈',
 'Inversion and Eversion': '内翻与外翻', 'Protraction and Retraction': '前伸与后缩',
 'Depression and Elevation': '下降与上提', 'Excursion': '侧方移动',
 'Superior Rotation and Inferior Rotation': '上回旋与下回旋', 'Opposition and Reposition': '对掌与复位',
 'Articulations of the Vertebral Column': '脊柱的关节', 'Temporomandibular Joint': '颞下颌关节',
 'Shoulder Joint': '肩关节', 'Elbow Joint': '肘关节', 'Hip Joint': '髋关节',
 'Knee Joint': '膝关节', 'Ankle and Foot Joints': '踝关节与足部关节',
 'The Three Types of Muscle Tissue': '三种肌肉组织',
}
HEADINGS.update(LABELS)

FIGURE_TITLES = {
 'Axial and Appendicular Skeleton': '中轴骨骼与附肢骨骼',
 'Axial and Appendicular Skeletons': '中轴骨骼与附肢骨骼',
 'Bones of the Orbit': '眶的构成骨', 'Bones of the Hand': '手骨', 'Bones of the Foot': '足骨',
 'Bones of the Upper Limb': '上肢骨', 'Bones of the Lower Limb': '下肢骨',
 'Bones of the Wrist and Hand': '腕骨与手骨', 'The Skull': '颅骨', 'The Thoracic Cage': '胸廓',
 'The Vertebral Column': '脊柱', 'The Pectoral Girdle': '肩带', 'The Pelvic Girdle and Pelvis': '骨盆带与骨盆',
 'The Hip Bone': '髋骨', 'The Newborn Skull': '新生儿颅骨', 'Newborn Skull': '新生儿颅骨',
 'The mandible is the only moveable bone of the skull.': '下颌骨是颅骨中唯一可活动的骨',
 'This midline view of the sagittally sectioned skull shows the nasal septum.': '矢状切面的正中观显示鼻中隔',
 'Parts of the Skull': '颅骨的各部', 'Parts of a Typical Vertebra': '典型椎骨的结构',
 'Parts of a Typical Rib': '典型肋的结构', 'Anterior View of Skull': '颅骨前面观',
 'Lateral View of Skull': '颅骨侧面观', 'Posterior View of Skull': '颅骨后面观',
 'Sagittal Section of Skull': '颅骨矢状切面', 'External and Internal Views of Base of Skull': '颅底外面观与内面观',
 'Cranial Fossae': '颅窝', 'Paranasal Sinuses': '鼻旁窦', 'Hyoid Bone': '舌骨',
 'Isolated Mandible': '分离的下颌骨', 'Lateral Wall of Nasal Cavity': '鼻腔外侧壁', 'Nasal Septum': '鼻中隔',
 'Suture Joints of Skull': '颅骨缝连接', 'Atlantoaxial Joint': '寰枢关节',
 'Ligaments of Vertebral Column': '脊柱的韧带', 'Herniated Intervertebral Disc': '椎间盘突出',
 'Vertebral Column': '脊柱', 'Sacrum and Coccyx': '骶骨与尾骨',
 'Male and Female Pelvis': '男性与女性骨盆', 'Ligaments of the Pelvis': '骨盆的韧带',
 'Pelvic inlet shape': '骨盆入口形状', 'Pelvic outlet shape': '骨盆出口形状',
 'Pelvic weight': '骨盆负重', 'Lesser pelvic cavity shape': '小骨盆腔形状', 'Subpubic angle': '耻骨下角',
 'Femur and Patella': '股骨与髌骨', 'Tibia and Fibula': '胫骨与腓骨', 'Ulna and Radius': '尺骨与桡骨',
 'Humerus and Elbow Joint': '肱骨与肘关节', 'Fractures of the Humerus and Radius': '肱骨与桡骨骨折',
 'Glenohumeral Joint': '盂肱关节', 'Elbow Joint': '肘关节', 'Hip Joint': '髋关节', 'Knee Joint': '膝关节',
 'Ankle Joint': '踝关节', 'Temporomandibular Joint': '颞下颌关节',
 'Types of Synovial Joints': '滑膜关节的类型', 'Synovial Joints': '滑膜关节',
 'Rib Articulation in Thoracic Vertebrae': '肋与胸椎的连接', 'Intervertebral Disc': '椎间盘',
 'Embryo at Seven Weeks': '七周胚胎', 'Clubfoot': '马蹄内翻足', 'Osteoarthritis': '骨关节炎',
 'Osteoporosis': '骨质疏松症', 'Bursitis': '滑囊炎', 'Knee Injury': '膝关节损伤',
 'Carpal Tunnel': '腕管', 'The Q-Angle': 'Q 角', 'Scapula': '肩胛骨',
 'Tennis Player': '网球运动员', 'Girl Kayaking': '划皮划艇的女孩', 'Dancer': '舞者',
 'Hand During Gripping': '抓握中的手', 'Movements of the Body, Part 1': '身体运动（第一部分）',
 'Movements of the Body, Part 2': '身体运动（第二部分）',
 'The Three Types of Muscle Tissue': '三种肌肉组织', 'Overview of Muscle Tissues': '肌肉组织概述',
 'Synovial Joints': '滑膜关节', 'Joints': '关节', 'Skeletal System': '骨骼系统', 'Vertebral Column': '脊柱',
}

def clean(h):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h)).strip()

def unescape(s):
    return htmllib.unescape(s)

ARIA = [
 (r'aria-label="Go to Section ([\d.]+)"', lambda m: 'aria-label="转至 ' + m.group(1) + '"'),
 (r'aria-label="Go to video"', 'aria-label="观看视频"'),
 (r'aria-label="Go to slideshow"', 'aria-label="查看幻灯片"'),
 (r'aria-label="Go to the animation"', 'aria-label="观看动画"'),
 (r'aria-label="Go to (\d+)"', r'aria-label="转至第 \1 题"'),
 (r'aria-label="View Figure ([\d.]+)"', r'aria-label="查看图 \1"'),
 (r'aria-label="View Table ([\d.]+)"', r'aria-label="查看表 \1"'),
 (r'aria-label="Click to enlarge image of ', 'aria-label="点击放大图片：'),
 (r'aria-label="Go to ([^"]+)"', lambda m: 'aria-label="转至 ' + m.group(1) + '"'),
]

def cite_aria(z):
    for pat, rep in ARIA:
        z = re.sub(pat, rep, z)
    return z

def text_node(h, zh):
    return re.sub(r'(<h[234][^>]*>)([\s\S]*?)(</h[234]>)', lambda m: m.group(1) + zh + m.group(3), h, count=1)

def html_para(bid, zh):
    return '<p id="' + bid + '">' + cite_aria(zh) + '</p>'

def html_ul(bid, items):
    return '<ul id="' + bid + '">\n' + ''.join('<li>' + cite_aria(x) + '</li>' for x in items) + '</ul>'

def fig_localize(en, title_zh=None, caption_zh=None, alt_zh=None):
    z = en
    z = z.replace('<span class="os-title-label">Figure </span>', '<span class="os-title-label">图 </span>')
    z = z.replace('<span class="os-title-label">Table </span>', '<span class="os-title-label">表 </span>')
    if title_zh:
        z = re.sub(r'(<span class="os-title" data-type="title">)([\s\S]*?)(</span>)',
                   lambda m: m.group(1) + title_zh + m.group(3), z, count=1)
    if caption_zh is not None:
        z = re.sub(r'(<span class="os-caption">)([\s\S]*?)(</span>\s*</figcaption>)',
                   lambda m: m.group(1) + caption_zh + m.group(3), z, count=1)
    if alt_zh:
        for key in ('data-alt', 'alt', 'aria-label'):
            z = re.sub(r'\b' + key + r'="([^"]*)"',
                       lambda m: key + '="' + alt_zh.replace('"', '&quot;') + '"', z)
    return cite_aria(z)

from d36_045_terms import TERM_ZH, LINK_ZH

def inline_tokens(en):
    pat = re.compile(r'<(a|em|strong|span)\b([^>]*)>([\s\S]*?)</\1>')
    out = []
    for m in pat.finditer(en):
        tag, attrs, inner = m.group(1), m.group(2), m.group(3)
        if tag == 'span' and any(k in attrs for k in ('os-number','os-divider','os-title-label','os-caption','os-text',
                                                      'os-reference-link-separator','os-subtitle-label')):
            continue
        out.append((tag, attrs, re.sub(r'<[^>]+>', '', inner), m.start(), m.end()))
    return out

def zh_inline(s):
    s = re.sub(r'^Figure (\d+(?:\.\d+)?)$', r'图 \1', s)
    s = re.sub(r'^Table (\d+(?:\.\d+)?)$', r'表 \1', s)
    s = LINK_ZH.get(s, TERM_ZH.get(s, s))
    return s

def render_token(tok):
    tag, attrs, inner, _, _ = tok
    if tag == 'a':
        return '<a' + attrs + '>' + zh_inline(inner) + '</a>'
    if tag == 'em':
        return '<em data-effect="italics">' + zh_inline(inner) + '</em>'
    if tag == 'strong':
        return '<strong>' + zh_inline(inner) + '</strong>'
    return '<' + tag + attrs + '>' + zh_inline(inner) + '</' + tag + '>'

def inline_fill(en, zh):
    toks = inline_tokens(en)
    segs = re.split(r'\{\{(\d+)\}\}', zh)
    assert len(segs) == 2 * len(toks) + 1, (len(segs), len(toks), zh[:120], [t[2] for t in toks])
    out = [segs[0]]
    for i, t in enumerate(toks):
        inner = t[2]
        out.append('' if inner == 's' or not inner.strip() else render_token(t))
        out.append(segs[2 * i + 2])
    return cite_aria(''.join(out))

def load(slug):
    return json.load(open(f'data/books/{BOOK}/pages/{slug}.json'))

def setup(d, slug, title_zh=None):
    title_zh = title_zh or TITLES[slug]
    for b in d['blocks']:
        i, h = b['id'], b['en']
        if i.startswith('title-'):
            b['zh'] = text_node(h, title_zh)
        elif i.startswith('page_') and i.endswith('_titlecreatedbycookbook'):
            b['zh'] = re.sub(r'(<span[^>]*class="os-text"[^>]*>)([\s\S]*?)(</span>)',
                             lambda x: x.group(1) + (title_zh.split(' ', 1)[-1] if ' ' in title_zh else title_zh) + x.group(3), h)
            b['zh'] = cite_aria(b['zh'])
        elif b['tag'] in ('h2','h3','h4'):
            txt = clean(h)
            if txt in HEADINGS:
                b['zh'] = text_node(h, HEADINGS[txt])
            else:
                lab = re.search(r'<span class="os-(?:title-label|subtitle-label)">([\s\S]*?)</span>', h)
                if lab and lab.group(1) in LABELS:
                    b['zh'] = h.replace(lab.group(0), lab.group(0).replace(lab.group(1), LABELS[lab.group(1)]))
            if b['zh']: b['zh'] = cite_aria(b['zh'])
        elif b['tag'] == 'p' and clean(h) == 'By the end of this section, you will be able to:':
            b['zh'] = html_para(i, '学完本节后，你将能够：')
        elif b['tag'] == 'p' and clean(h) == 'After studying this chapter, you will be able to:':
            b['zh'] = html_para(i, '学完本章后，你将能够：')
    return d

def put(d, bid, zh):
    B = {b['id']: b for b in d['blocks']}
    assert bid in B, (bid, 'missing')
    B[bid]['zh'] = zh if B[bid]['tag'] == 'table' else cite_aria(zh)

def finish(d, slug):
    tr = {'title_zh': TITLES[slug], 'blocks': {}}
    for b in d['blocks']:
        if not b['zh']:
            raise ValueError(f'{slug}/{b["id"]} missing zh')
        tr['blocks'][b['id']] = b['zh']
        b['text_zh'] = clean(b['zh'])
    d['title']['zh'] = TITLES[slug]
    d['status'] = 'translated'
    json.dump(d, open(f'data/books/{BOOK}/pages/{slug}.json', 'w'), ensure_ascii=False, indent=2)
    json.dump(tr, open(f'data/translations/{BOOK}/{slug}.json', 'w'), ensure_ascii=False, indent=2)
    print(f'✓ {slug}: {len(d["blocks"])} blocks')

if __name__ == '__main__':
    import sys
    sys.path.insert(0, 'tools/translations')
