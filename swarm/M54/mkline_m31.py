# Last updated 2026-11-19 10:23 by M54 (copy of swarm/M53/mkline_m31.py, unchanged)
"""Line system (cert_line.py format) of M31's (ii-b) line 16 h0 + g0 = 0 (`swarm/M31/cluster/lineD_system.json`:
five polynomials in a2v, nr3, s1v over Q[h0]) plus the Rabinowitsch row tt*s1v - 1 (target s1 != 0); t = h0.
Own parser for the polynomial strings (integer coefficients, '*', '^', '+', '-').
usage: mkline_m31.py OUT.json"""
import sys, json, re
from fractions import Fraction
from cert_line import write_system
D = json.load(open('swarm/M31/cluster/lineD_system.json'))
V = D['vars']                                    # a2v nr3 s1v h0
jet = ['a2v', 'nr3', 's1v', 'tt']
def parse(s):
    out = {}
    s = s.replace(' ', '').replace('-', '+-')
    for term in [x for x in s.split('+') if x]:
        sign = -1 if term.startswith('-') else 1
        term = term.lstrip('-')
        parts = term.split('*')
        c = 1
        e = dict.fromkeys(V, 0)
        for q in parts:
            if re.fullmatch(r'\d+', q):
                c *= int(q)
            else:
                v, _, k = q.partition('^')
                e[v] += int(k) if k else 1
        key = (e['h0'], (e['a2v'], e['nr3'], e['s1v'], 0))
        out[key] = out.get(key, 0) + sign * c
    return {k: Fraction(v) for k, v in out.items() if v}
polys = [parse(p) for p in D['polys']]
polys.append({(0, (0, 0, 1, 1)): Fraction(1), (0, (0, 0, 0, 0)): Fraction(-1)})
labels = ['E1', 'E2', 'F3', 'F4', 'F5', 'tt*s1v-1']
sha = write_system(sys.argv[1], 't', jet, polys, labels, dict(m31='swarm/M31/cluster/lineD_system.json', line='16 h0 + g0 = 0, t = h0'))
print('polys', len(polys), 'terms', [len(p) for p in polys], 'max t-degree', max(k for p in polys for (k, e) in p), sha[:16])
