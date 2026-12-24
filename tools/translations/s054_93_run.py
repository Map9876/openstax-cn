# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, 'tools/translations')
from s054_core import run2
import s054_93a, s054_93b, s054_93c
Z = {}
Z.update(s054_93a.Z)
Z.update(s054_93b.Z)
Z.update(s054_93c.Z)
run2('9-3-special-topics', '9.3 专题', Z)
