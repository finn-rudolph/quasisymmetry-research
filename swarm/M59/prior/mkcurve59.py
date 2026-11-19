"""line system on the rational curve h = t, s = N(t)/Q(t), N = -32 t^3 (t^2 + 1), Q = 3 (16 t^2 + 1); rows times Q^(deg_s)
usage: mkcurve59.py EXPORT OUT"""
import sys, json
from fractions import Fraction
sys.path.insert(0, '/home/d92/Code/mhd/swarm/M53')
from cert_line import write_system
E = json.load(open(sys.argv[1])); out = sys.argv[2]
names = E['names']; act = E['active']
unk = [n for n in act if n not in ('h', 's')]
ih, is_ = names.index('h'), names.index('s')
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
    for _ in range(k): r = mul(r, p)
    return r
def conv(d, extra):
    terms = []
    B = 0
    for e, c in d.items():
        e = list(map(int, e.split(',')))
        B = max(B, e[is_])
        terms.append((e, Fraction(c)))
    out = {}
    for e, c in terms:
        tp = mul(mul({e[ih]: c}, pw(N, e[is_])), pw(Q, B - e[is_]))
        xe = tuple(e[names.index(n)] for n in unk) + extra
        for k, v in tp.items():
            if v: out[(k, xe)] = out.get((k, xe), 0) + v
    return {k: v for k, v in out.items() if v}
polys, labels = [], []
for i, eq in enumerate(E['equations']):
    polys.append(conv(eq, (0,))); labels.append('E%d' % i)
G = conv(E['gM'], (1,)); G[(0, (0,) * (len(unk) + 1))] = G.get((0, (0,) * (len(unk) + 1)), 0) - 1
polys.append(G); labels.append("T2'*gM~-1")
write_system(out, 't', unk + ['T2'], polys, labels, dict(curve='h=t, s=-32t^3(t^2+1)/(3(16t^2+1))'))
print('polys', len(polys), 'max t-degree', max(k for P in polys for (k, e) in P))
