# -*- coding: utf-8 -*-
import json, re, sys
slugs = sys.argv[1:] or ['10-introduction']
for s in slugs:
    p = json.load(open('data/books/introduction-political-science/pages/' + s + '.json', encoding='utf-8'))
    for b in p['blocks']:
        z = re.sub(r'<[^>]+>', '', b['zh'])
        en = re.sub(r'<[^>]+>', '', b['en'])
        letters = re.findall(r'[A-Za-z]', z)
        if len(letters) > 60 and len(letters) / max(1, len(re.findall(r'[\u4e00-\u9fff]', z))) > 0.35:
            print(s, b['id'], b['tag'], 'ascii=', len(letters), 'han=', len(re.findall(r'[\u4e00-\u9fff]', z)), '|', re.sub(r'\s+',' ',z)[:140])
