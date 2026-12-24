# -*- coding: utf-8 -*-
import sys
sys.path.insert(0, 'tools/translations')
from s054_core import run2
import s054_92a, s054_92b, s054_92c
Z = {}
Z.update(s054_92a.Z)
Z.update(s054_92b.Z_CACHE)
Z.update(s054_92c.Z_CACHE)
run2('9-2-software-engineering-process', '9.2 软件工程过程', Z)
