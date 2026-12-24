# -*- coding: utf-8 -*-
"""S009 chapter review & chapter test (preserve MathML, translate prose)."""
import sys
sys.path.insert(0, 'tools/translations')
from s007_core import *

def QP(en, zh):
    """Translate a question-stem with prose text nodes while keeping <math> intact."""
    return re.sub(r'(<div data-type="question-stem">)([\s\S]*)(</div>)',
                  lambda m: m.group(1) + PGM(m.group(2), zh) + m.group(3), en, count=1)

def QS(en, zh, br=False):
    """Replace the whole inner HTML of a question-stem (for pure-text questions)."""
    return re.sub(r'(<div data-type="question-stem">)([\s\S]*)(</div>)',
                  lambda m: m.group(1) + (zh if br else '<br>\n'+zh) + m.group(3), en, count=1)

