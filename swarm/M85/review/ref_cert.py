# Last updated 2026-11-24 16:26 by the referee of M85 (Claude Opus 5.5)
"""Referee of M85: second engine for a (T1f) certificate with D = 1 (Lemma C'): Singular std modulo q, degrevlex
with t an ordinary variable, of J = Ibar + theta^(k+1) + (h_1, ..., h_r) theta^k + (zg g(t) - 1), from the exact rows
with an own chart transform; then reduce(theta^k, std(J)) == 0 means theta^k lies in J, i.e. D = 1.
usage: ref_cert.py UNIT SPEC K q LOC    (LOC: the localising functions, e.g. "T;Z"; theta = th= of SPEC, else the
product of the boundary variables)"""
import sys, json, subprocess, time
from fractions import Fraction
unit, spec, K, q, loc = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5].split(';')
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
    ts = {}
    for (k, u), c in tr.items():
        uu = tuple(u[j] - sh[j] for j in range(len(V)))
        v = c.numerator * pow(c.denominator, -1, q) % q
        if v:
            m = ''.join('*%s^%d' % (n, a) for n, a in zip(V, uu) if a) + ('*t^%d' % k if k else '')
            ts[m] = (ts.get(m, 0) + v) % q
    s = '+'.join('%d%s' % (v, m) for m, v in ts.items() if v)
    if s: gens.append(s)
thk = '*'.join('%s^%d' % (b, K) for b in th)
thk1 = '*'.join('%s^%d' % (b, K + 1) for b in th)
extra = [thk1] + ['%s*%s' % (h, thk) for h in loc if h]
code = ('ring r = %d, (%s, zg, t), dp;\nideal J = %s, %s, zg*(8*t^2+6*t)-1;\nint tt = rtimer;\nideal G = std(J);\n'
        'print("CERT size " + string(size(G)) + " theta^k reduces to 0: " + string(reduce(%s, G) == 0) + " (" + string(rtimer - tt) + " s)");\nquit;\n'
        % (q, ','.join(V), ',\n'.join(gens), ', '.join(extra), thk))
t1 = time.time()
r = subprocess.run('ulimit -v 5500000; Singular -q', shell=True, input=code, capture_output=True, text=True, timeout=3300)
l = [x for x in r.stdout.split('\n') if x.startswith('CERT')]
print('%s, theta = %s, k = %d, localised at %s, mod %d: Singular std (degrevlex, t a variable): %s (%.0f s)' %
      (unit, '*'.join(th), K, loc, q, l[0][5:] if l else 'no answer ' + r.stdout[-200:] + r.stderr[-300:], time.time() - t1), flush=True)
