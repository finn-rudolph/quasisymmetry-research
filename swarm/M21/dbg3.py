import sys, os, json, lzma
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'runs')
name, p = 'x7', 32003
meta = json.load(open(os.path.join(OUT, 'core_%s_p%d_full.json' % (name, p))))
names = meta['variables']
txt = lzma.open(os.path.join(OUT, 'core_%s_p%d_full.ms.xz' % (name, p)), 'rt').read()
lines = txt.strip().split('\n')
gi = {nm: i for i, nm in enumerate(names)}
import re
for L, l in zip(meta['stage_of_equation'], lines[2:]):
    maxdeg = {n: 0 for n in range(3, 9)}
    for term in l.rstrip(',').split('+'):
        d = {n: 0 for n in range(3, 9)}
        for fac in term.split('*'):
            if not fac[0].isdigit():
                v, k = (fac.split('^') + ['1'])[:2]
                d[int(v[1])] += int(k)
        for n in d:
            maxdeg[n] = max(maxdeg[n], d[n])
    print('stage', L, 'max degree per level block', maxdeg)
