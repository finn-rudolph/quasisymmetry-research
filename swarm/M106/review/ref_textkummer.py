"""Referee's own Kummer writer (no qslib): multiply each variable's exponent in an msolve input by its weight,
token by token on the text (term order, coefficients and layout untouched).
usage: python textkummer.py IN.ms OUT.ms k3v1=3,k3v3=2,k4v4=4,zg0=16
Last updated 2026-11-26 21:55 by the referee of M106 (Claude Opus 5.5)
"""
import re, sys, hashlib
W = {v: int(k) for v, k in (x.split('=') for x in sys.argv[3].split(','))}
lines = open(sys.argv[1]).read().split('\n')
names = lines[0].strip().split(',')
assert set(W) <= set(names), (W, names)
TOK = re.compile(r'(?<![0-9A-Za-z_])([A-Za-z_][A-Za-z0-9_]*)(?:\^(\d+))?')
def rep(m):
    v, e = m.group(1), int(m.group(2) or 1)
    assert v in names, v
    e *= W.get(v, 1)
    assert e < 32768
    return v if e == 1 else '%s^%d' % (v, e)
out = lines[:2] + [TOK.sub(rep, ln) for ln in lines[2:]]
txt = '\n'.join(out)
open(sys.argv[2], 'w').write(txt)
print(sys.argv[2], hashlib.sha256(txt.encode()).hexdigest(), len(txt))
