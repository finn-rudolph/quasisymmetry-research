"""M60: check the mod-p exporter qexp_p against M31's exact qexp: raw conditions of two dumps (one over Q, one mod p)
must agree mod p up to a non-zero scalar each, in the same order.  usage: cmp_exp.py RAW_Q.json RAW_P.json p"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'M31'))
import qexp
from flint import nmod_mpoly_ctx
a, b, p = sys.argv[1], sys.argv[2], int(sys.argv[3])
ca, na, conda, _ = qexp.load(a)
cb, nb, condb, _ = qexp.load(b)
assert na == nb, (na, nb)
C = nmod_mpoly_ctx.get(na, p, 'degrevlex')
def red(f):
    d = {}
    for m, c in zip(f.monoms(), f.coeffs()):
        v = int(c.p) * pow(int(c.q), -1, p) % p
        if v:
            d[tuple(m)] = v
    return C.from_dict(d)
assert len(conda) == len(condb), (len(conda), len(condb))
bad = 0
for (s1, l1, f), (s2, l2, g) in zip(conda, condb):
    F, G = red(f), red(g)
    lc = int(F.coeffs()[0]) if not F.is_zero() else 1
    if F.is_zero() or l1 != l2 or s1 != s2 or (F * pow(lc, -1, p) - G * pow(int(G.coeffs()[0]), -1, p)) != 0:
        bad += 1
print('compared %d conditions: %d differ' % (len(conda), bad))
