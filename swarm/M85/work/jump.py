# Last updated 2026-11-24 12:44 by M85 (Claude Fable 5.2)
"""M85: does the boundary scheme J_k = I + theta^k of a unit JUMP at a residue t0 in the family modulo p?
For t = t0 + s: dimension and multiplicity of J_k(t0 + s) + (s^m) for m = 1, 2, 3 (Singular, degrevlex). No jump
(the family flat over F_p[s]/(s^m)) needs the same dimension as at a generic t0 and multiplicity m * mult(m = 1);
it is also tested directly: s is a nonzerodivisor modulo s^m on the family iff (J + s^m) : s = J + s^(m-1).
usage: jump.py SYS.json P SPEC TH k m_max t0 [t0 ...]"""
import sys, json, time
from math import comb
sys.path.insert(0, 'swarm/M83/work')
from chartlib import toric_setup, toric_transform, singular
S = json.load(open(sys.argv[1])); P = int(sys.argv[2]); spec = sys.argv[3]; tv = sys.argv[4].split(','); k = int(sys.argv[5]); mmax = int(sys.argv[6])
V, bd, A = toric_setup(spec)
rows = []
for p_ in S['polys']:
    if p_['label'] == 'inv': continue
    d = {}
    for kk, e, c in p_['terms']:
        key = (int(kk), tuple(e[:5])); d[key] = (d.get(key, 0) + int(c)) % P
    rows.append({x: v for x, v in d.items() if v})
T = toric_transform(rows, V, bd, A, k, tv)
thk = '*'.join('%s^%d' % (b, k) for b in tv)
def rowstr(r, m, t0):
    d = {}
    for key, c in r.items():
        kt = key[0]
        for j in range(min(kt, m - 1) + 1):
            kk = (j,) + key[1:]
            d[kk] = (d.get(kk, 0) + c * comb(kt, j) * pow(t0, kt - j, P)) % P
    return '+'.join('%d%s%s' % (c, '*s^%d' % kk[0] if kk[0] else '', ''.join('*%s^%d' % (n, x) for n, x in zip(V, kk[1:]) if x)) for kk, c in d.items() if c) or '0'
print('p = %d, chart %s, theta = %s, k = %d: J_k(t0 + s) + (s^m): dim/mult for m = 1..%d; flat = ((J + s^m) : s) == J + s^(m-1)' % (P, spec.split(';')[0], '*'.join(tv), k, mmax), flush=True)
for a in sys.argv[7:]:
    num, _, den = a.partition('/'); t0 = int(num) * pow(int(den) if den else 1, -1, P) % P
    res = []; t1 = time.time()
    for m in range(1, mmax + 1):
        code = ('ring r = %d, (%s,s), dp;\nideal J = %s;\nJ = J, %s, s^%d;\nideal Js = std(J);\nstring fl = "-";\n' % (P, ','.join(V), ',\n'.join(rowstr(r, m, t0) for r in T if r), thk, m) +
                ('ideal Q = std(quotient(Js, ideal(s)));\nideal Jm = std(Js + ideal(s^%d));\nfl = string(size(reduce(Q, Jm)) == 0);\n' % (m - 1) if m > 1 else '') +
                'print("R " + string(dim(Js)) + " " + string(mult(Js)) + " " + fl);\nquit;\n')
        out = singular(code, timeout=300)
        l = [x for x in out.split('\n') if x.startswith('R ')]
        if not l: res.append('m=%d: no answer' % m); break
        f = l[0].split(); res.append('m=%d: dim %d mult %s%s' % (m, int(f[1]), f[2], '' if m == 1 else ' flat %s' % f[3]))
    print('   t0 = %-8s %s  (%.0f s)' % (a, '; '.join(res), time.time() - t1), flush=True)
