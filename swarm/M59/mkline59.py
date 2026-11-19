# Last updated 2026-11-19 16:50 by M59
"""mkline59.py: line system (swarm/M57/cert_line.py format) of (AX0_2)(i) from the exact export over Q[h, s]:
h = h0 + a t, s = s0 + b t (affine line), or the rational quintic of C7 (--quintic: h = t, s = N(t)/Q(t),
N = -32 t^3 (t^2 + 1), Q = 3 (16 t^2 + 1); every row multiplied by Q^(its s-degree), the guard row T2 * (Q^B gM) - 1).
Rows: the 45 equations, then the guard row T2*gM - 1 (no target: the statement is the unit ideal).
Unknowns: k3v1, k3v3, k4v2, k4v4, k5v1, k6v2, T2.  (Derived from the prior-art checker's mkline59.py / mkcurve59.py.)
usage: mkline59.py EXPORT OUT h0 a s0 b      |   mkline59.py EXPORT OUT --quintic"""
import sys, os, json
from fractions import Fraction
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'M57'))
from cert_line import write_system, poly_to_line

UNK = ['k3v1', 'k3v3', 'k4v2', 'k4v4', 'k5v1', 'k6v2']
E = json.load(open(sys.argv[1]))
out = sys.argv[2]
names = E['names']
UNK = [n for n in E['active'] if n not in ('h', 's')]
assert UNK == ['k3v1', 'k3v3', 'k4v2', 'k4v4', 'k5v1', 'k6v2'][:len(UNK)]      # stage 10 (or 9: the K64 control)
ih, is_ = names.index('h'), names.index('s')
ju = [names.index(n) for n in UNK]


def conv(d, t2):
    """{(h-exp, s-exp, x-exp (7)): Fraction}"""
    t = {}
    for es, c in d.items():
        e = [int(x) for x in es.split(',')]
        assert all(e[j] == 0 for j in range(len(names)) if j not in ju + [ih, is_])
        key = (e[ih], e[is_], tuple(e[j] for j in ju) + (t2,))
        t[key] = t.get(key, 0) + Fraction(c)
    return {k: v for k, v in t.items() if v}


rows = [conv(eq, 0) for eq in E['equations']]
G = conv(E['gM'], 1)
z = (0, 0, (0,) * (len(UNK) + 1))
G[z] = G.get(z, 0) - 1
rows.append(G)
labels = ['E%d' % i for i in range(len(E['equations']))] + ['T2*gM-1']
allv = ['h', 's'] + UNK + ['T2']

if '--quintic' in sys.argv:
    N = {3: Fraction(-32), 5: Fraction(-32)}
    Q = {0: Fraction(3), 2: Fraction(48)}

    def mul(p, q):
        r = {}
        for a, x in p.items():
            for b, y in q.items():
                r[a + b] = r.get(a + b, 0) + x * y
        return r

    def pw(p, k):
        r = {0: Fraction(1)}
        for _ in range(k):
            r = mul(r, p)
        return r
    polys = []
    for i, F in enumerate(rows):
        B = max(b for (a, b, x) in F)
        if i == len(rows) - 1:                       # guard row: T2 * (Q^B gM) - 1, B = s-degree of gM
            B = max(b for (a, b, x), c in F.items() if x[-1] == 1)
        P = {}
        for (a, b, x), c in F.items():
            if x[-1] == 0 and i == len(rows) - 1:     # the constant -1 of the guard row
                P[(0, x)] = P.get((0, x), 0) + c
                continue
            tp = mul(mul({a: c}, pw(N, b)), pw(Q, B - b))
            for k, v in tp.items():
                if v:
                    P[(k, x)] = P.get((k, x), 0) + v
        polys.append({k: v for k, v in P.items() if v})
    sha = write_system(out, 't', UNK + ['T2'], polys, labels, dict(curve='h=t, s=-32t^3(t^2+1)/(3(16t^2+1))',
                                                                   export_sha256=__import__('hashlib').sha256(open(sys.argv[1], 'rb').read()).hexdigest()))
else:
    h0, a, s0, b = (Fraction(x) for x in sys.argv[3:7])
    polys = []
    for F in rows:
        terms = {(ah, bs) + x: c for (ah, bs, x), c in F.items()}
        jet, P = poly_to_line(terms, allv, {'h': (h0, a), 's': (s0, b)})
        polys.append(P)
    assert jet == UNK + ['T2'], jet
    sha = write_system(out, 't', jet, polys, labels, dict(line=[str(x) for x in (h0, a, s0, b)],
                                                         export_sha256=__import__('hashlib').sha256(open(sys.argv[1], 'rb').read()).hexdigest()))
print('line system %s: %d rows, %d terms, max t-degree %d' % (out, len(polys), sum(len(P) for P in polys),
                                                              max(k for P in polys for (k, e) in P)))
