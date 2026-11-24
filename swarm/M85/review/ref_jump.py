# Last updated 2026-11-24 16:26 by the referee of M85 (Claude Opus 5.5)
"""Referee of M85: are the special values genuine in characteristic 0? The fibre J_1(t0) = I(t0) + theta over Q at
rational t0 (exact rows, own chart transform), Singular std over Q: dimension, and multiplicity (mult) or vdim.
Compared with a generic rational t0 = 7.
usage: ref_jump.py UNIT SPEC t0 [t0 ...]"""
import sys, json, subprocess, time
from fractions import Fraction
unit, spec = sys.argv[1], sys.argv[2]; T0 = [Fraction(a) for a in sys.argv[3:]]
E = json.load(open('swarm/M83/scratch/g6_N10_Q.json'))
rows = []
for p_ in E['polys']:
    if p_['label'] == 'inv':
        continue
    d = {}
    for k, e, c in p_['terms']:
        key = (int(k), tuple(e[:5])); d[key] = d.get(key, 0) + Fraction(c)
    rows.append({a: v for a, v in d.items() if v})
sp = dict(x.split('=', 1) for x in spec.split(';')); V = sp['vars'].split(','); bd = sp['bd'].split(',')
th = sp['th'].split('*') if 'th' in sp else bd
A = []
for n in ['a2v', 'a3v', 's1v', 'nr2', 'nr3']:
    e = [0] * len(V)
    for f in sp[n].split('*'):
        b, _, a = f.partition('^'); e[V.index(b)] += int(a) if a else 1
    A.append(e)
gens = []
for r in rows:
    tr = {}
    for (k, e), c in r.items():
        u = tuple(sum(A[i][j] * e[i] for i in range(5)) for j in range(len(V)))
        tr[(k, u)] = tr.get((k, u), 0) + c
    sh = [min(u[j] for (_, u) in tr) if V[j] in bd else 0 for j in range(len(V))]
    out = {}
    for (k, u), c in tr.items():
        uu = tuple(u[j] - sh[j] for j in range(len(V)))
        if all(uu[V.index(b)] >= 1 for b in th):
            continue
        out[(k, uu)] = c
    gens.append(out)
thp = '*'.join(th)
for t0 in T0:
    ps = []
    for r in gens:
        tot = {}
        for (k, u), c in r.items():
            tot[u] = tot.get(u, 0) + c * t0 ** k
        s = '+'.join('(%s)%s' % (c, ''.join('*%s^%d' % (n, a) for n, a in zip(V, u) if a)) for u, c in tot.items() if c)
        if s: ps.append(s)
    code = ('ring r = 0, (%s), dp;\nideal J = %s, %s;\nideal S = std(J);\nint d = dim(S);\nif (d == 0) { print("R " + string(d) + " vdim " + string(vdim(S))); } else { print("R " + string(d) + " mult " + string(mult(S))); }\nquit;\n'
            % (','.join(V), ',\n'.join(ps), thp))
    t1 = time.time()
    r = subprocess.run('ulimit -v 2800000; Singular -q', shell=True, input=code, capture_output=True, text=True, timeout=1200)
    l = [x for x in r.stdout.split('\n') if x.startswith('R ')]
    print('%s, J_1 = I + %s over Q at t0 = %s: dim %s (%.0f s)' % (unit, thp, t0, l[0][2:] if l else 'no answer ' + r.stdout[-200:] + r.stderr[-200:], time.time() - t1), flush=True)
