"""Mirror symmetry check: (tau, w) -> (-tau, -w) maps E1 -> ? conj(E1), E2 -> ?, E3 -> ?.
Run: swarm/sw run X59 swarm/X59/brief/mirror.py"""
import os, sys, pickle
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..', 'M126', 'lane', 'code')))
import dalg
from dalg import P
from fractions import Fraction as Fr
G = {k: P(v) for k, v in pickle.load(open(os.path.join(HERE, 'limit_system_log.pkl'), 'rb')).items()}
V = P.var
def mir(p):
    out = {}
    for mono, cf in p.d.items():
        s = 1
        for v, e in mono:
            if (v[0] == 't' and v[1:].isdigit()) or v == 'w':
                s *= (-1) ** e
        out[mono] = cf * s
    return P(out)
def cj(p):
    return p.conj({})
for nm in ('E1', 'E2', 'E3', 'M3'):
    p = G[nm]
    for lab, q in (('p', p), ('conj p', cj(p))):
        for sg in (1, -1):
            if (mir(p) - q * sg).is_zero():
                print(nm, ": mirror(E) = %s%s" % ('' if sg == 1 else '-', lab))
