# Last updated 2026-11-19 17:25 by M59
"""localmult_modp.py (exploration, mod p): local intersection multiplicities of A, B (stripped D's, C7 removed) at the
common points on s = 0, by a generic projection: z = s + lam h, y = h; A'(y, z) = A(y, z - lam y) has a constant
y-leading coefficient, so ord_(z = z0) Res_y(A', B') = sum of i_P over the common points with z(P) = z0 (F1), and for
generic lam each point (eta, 0) is alone on its line z = lam eta.  Reports, for every irreducible factor q of
gcd(A(h,0), B(h,0)) mod p, the multiplicity of q(z / lam) in R(z) = Res_y(A', B') (= deg q * i at each root), and the
order of R at z = 0 (the origin).  usage: localmult_modp.py BP_A.npz BP_B.npz [lam]"""
import sys, os, time, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from flint import nmod_poly, nmod_mpoly_ctx, Ordering
import geom59 as G

G.MODP = True
T0 = time.time()
fa, fb = sys.argv[1], sys.argv[2]
DA, _ = G.load(fa)
DB, _ = G.load(fb)
P = G.P
A, _, ma = G.strip_c7(DA)
B, _, mb = G.strip_c7(DB)
lam = int(sys.argv[3]) if len(sys.argv) > 3 else 123457
ctx = nmod_mpoly_ctx.get(('y', 'z'), P, Ordering.lex)
y, z = ctx.gens()


def shear(D):
    F = ctx.from_dict({})
    # A(y, z - lam y) via Horner in s
    bys = {}
    for (a, b), c in D.items():
        bys.setdefault(b, {})[a] = c
    sub = z - lam * y
    out = ctx.from_dict({})
    for b in sorted(bys, reverse=True):
        out = out * sub + ctx.from_dict({(a, 0): c for a, c in bys[b].items()})
    # missing powers of s between consecutive b's: Horner above assumed consecutive degrees
    return out


def shear2(D):
    bmax = max(b for a, b in D)
    sub = z - lam * y
    out = ctx.from_dict({})
    for b in range(bmax, -1, -1):
        row = {(a, 0): c for (a, bb), c in D.items() if bb == b}
        out = out * sub + ctx.from_dict(row)
    return out


Ap, Bp = shear2(A), shear2(B)
dA, dB = Ap.total_degree(), Bp.total_degree()


def to_arr(F):
    d = F.to_dict()
    ay = max(k[0] for k in d)
    az = max(k[1] for k in d)
    M = np.zeros((ay + 1, az + 1), dtype=np.int64)
    for (a, b), c in d.items():
        M[a, b] = int(c)
    return M


MA, MB = to_arr(Ap), to_arr(Bp)
assert MA.shape[0] - 1 == dA and MB.shape[0] - 1 == dB, 'y-leading coefficient not constant for this lam'
from res_modp_m57 import resultant_g, ordg
print('P %d, lam %d: total degrees %d, %d; computing Res_y (%d points)' % (P, lam, dA, dB, dA * dB + 21), flush=True)
R = resultant_g(MA, MB, P, dA, dB)
print('[%.0fs] R: degree %d, ord_z %d' % (time.time() - T0, R.degree(), ordg(R)), flush=True)
a0 = nmod_poly([A.get((a, 0), 0) for a in range(max(a for a, b in A) + 1)], P)
b0 = nmod_poly([B.get((a, 0), 0) for a in range(max(a for a, b in B) + 1)], P)
g0 = a0.gcd(b0)
tot = 0
for q, e in g0.factor()[1]:
    if q.degree() == 1 and int(q.coeffs()[0]) == 0:
        continue
    # q(z / lam) up to a constant: coefficients q_k lam^(-k)
    il = pow(lam, -1, P)
    qz = nmod_poly([int(c) * pow(il, k, P) % P for k, c in enumerate(q.coeffs())], P)
    k = 0
    Rr = R
    while True:
        Q_, r = divmod(Rr, qz)
        if not r.is_zero():
            break
        Rr = Q_
        k += 1
    tot += k
    print('  factor of degree %d (multiplicity %d in gcd(A(h,0),B(h,0))): ord of q(z/lam) in R = %d -> i = %s per point' % (
        q.degree(), e, k, k / q.degree()), flush=True)
print('sum over s = 0, h != 0: %d; origin (ord_z R at z = 0): %d; total on s = 0: %d' % (tot, ordg(R), tot + ordg(R)))
