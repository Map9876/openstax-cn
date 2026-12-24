# -*- coding: utf-8 -*-
from b105_core import *

def h3_head(en, zh):
    return re.sub(r'(<h[234]\b[^>]*>\s*)([\s\S]*?)(</h[234]>)',
                  lambda m: m.group(1) + '<span data-type="title">' + zh + '</span>' + m.group(3), en)

def cite(en, _=None):
    """Translate `<a ...>Figure 11.2</a>` style links while preserving attributes."""
    return re.sub(r'(>)(Figure\s+\d+(?:\.\d+)?)(</a>)',
                  lambda m: m.group(1) + '图 ' + m.group(2).split()[-1] + m.group(3), en)

def note(zh_html):
    """Wrap a translated note/question in a <p> with appropriate span structure."""
    return zh_html
