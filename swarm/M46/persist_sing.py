"""M46: second engine for persist.py.  Singular (characteristic 0) substitutes polynomial cone points of the
families into the 19 symbolic B-tops read from the cluster SUMMARY file (rounds/R8/cluster_out/M43_CORE10/
coresym_L10_summary.json, key polys.stage10[].btop), text written here (no python-flint, no qslib, no m46lib loader).
A cone point over the chart point (S1, S2, N3, I2) is (s1, s2, nr2, nr3, ni2) = (S1 T^2, S2 T^4, T, N3 T^3, I2 T^2);
T = the common denominator makes it polynomial.  C1: (s1, s2, nr2, nr3, ni2) = (-1, t, 0, 0, 1)."""
import json, os, sys
from fractions import Fraction
from math import lcm
import sympy as sp
from families import families, h0, g0, s0, t
from singrun import run_sing

HERE = os.path.dirname(os.path.abspath(__file__))
SUMMARY = os.path.join(HERE, '..', '..', 'rounds', 'R8', 'cluster_out', 'M43_CORE10', 'coresym_L10_summary.json')
d = json.load(open(SUMMARY))
names = d['names']
V = ['h0', 'g0', 's0', 's1v', 's2v', 'nr2', 'nr3', 'ni2']
ix = [names.index(v) for v in V]
tops = []
for row in d['polys']['stage10']:
    den = 1
    for m, c in row['btop']:
        den = lcm(den, Fraction(c).denominator)
    ts = []
    for m, c in row['btop']:
        assert all(m[i] == 0 for i in range(len(names)) if i not in ix)
        mono = '*'.join('%s^%d' % (v, m[i]) for v, i in zip(V, ix) if m[i])
        ts.append('(%d)%s' % (int(Fraction(c) * den), '*' + mono if mono else ''))
    tops.append('+'.join(ts))
assert len(tops) == 19
fam = families()
pts = {}
for name in ('C5', 'C6', 'C2', 'C3', 'C4'):
    S = [sp.together(sp.sympify(e)) for e in fam[name]]
    T = sp.lcm([sp.fraction(e)[1] for e in S])
    cone = [sp.expand(sp.cancel(S[0] * T**2)), sp.expand(sp.cancel(S[1] * T**4)), sp.expand(T),
            sp.expand(sp.cancel(S[2] * T**3)), sp.expand(sp.cancel(S[3] * T**2))]
    assert all(sp.fraction(sp.together(c))[1] == 1 for c in cone)
    pts[name] = cone
pts['C1'] = [sp.Integer(-1), t, sp.Integer(0), sp.Integer(0), sp.Integer(1)]
pts['BAD'] = [pts['C6'][0], pts['C6'][1] + 1, pts['C6'][2], pts['C6'][3], pts['C6'][4]]      # negative control


def st(e):
    return str(sp.expand(e)).replace('**', '^')


scr = 'ring r = 0,(h0,g0,s0,t,s1v,s2v,nr2,nr3,ni2),dp;\n'
scr += 'ideal I = %s;\n' % ',\n'.join(tops)
scr += 'proc chk(string nm, poly a, poly b, poly c, poly dd, poly e) { int i; int z = 0; poly f; for (i = 1; i <= 19; i++) { f = subst(I[i], s1v, a, s2v, b, nr2, c, nr3, dd, ni2, e); if (f == 0) { z++; } } print(nm + ": zero rows " + string(z) + " of 19"); }\n'
for name, cone in pts.items():
    scr += 'chk("%s", %s);\n' % (name, ', '.join(st(c) for c in cone))
scr += 'quit;\n'
out, why, sec, peak = run_sing(scr, timeout=900)
print('killed', why, '%.1fs %dMB' % (sec, peak))
print(out[-1500:])
