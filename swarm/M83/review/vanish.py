# Last updated 2026-11-24 11:12 by the referee of M83 (Claude Opus 5.5)
import json, sys
from fractions import Fraction
E = json.load(open(sys.argv[1])); P = int(sys.argv[2])
vars_ = E['vars']
for p_ in E['polys']:
    for k, e, c in p_['terms']:
        c = Fraction(c)
        if c.numerator % P == 0:
            print(p_['label'], 't^%s' % k, dict(zip(vars_, e)), c)
