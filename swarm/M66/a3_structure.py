# Last updated 2026-11-22 01:08 by M66 (Claude Fable 5.2)
"""M66 a3: the nine fibre columns of stage L at a general axis-type jet; checks of the complex leading formulas and
the reduced parts that enter the functionals.

Checks (identities in the 2-jet, 3-jet, 4-jet; n = L-2):
  G(c)  -> 8 n(n-1)(n-2) Re(sigma c z^(n-3)) Z            (Z = the axis coordinate; nothing at Z^2 and higher)
  SH(c) -> 8 n(n-1)(n-2) Re(nu c z^(n-3)) Z,   nu = -i (sigma + 2 eta)
  SB    -> -(W0/2) n(n-1)(n-2) x^(n-3) Z
  K(c)  -> -8 (n-1)(n-2)(n-3) Re(eta c z^(n-4)) Z^2 + Z-part
  X(c)  -> (8/3)(n-1)(n-2)(n-3)(n-4) Re(-i sigma eta c z^(n-5)) Z^3 + Z^2-part + Z-part
Prints Lap_2 of K's Z-part and of X's Z^2-part, d_y Lap_2 of the Z-parts (the pieces that survive modulo the
harmonic and x-only images).
usage: swarm/sw run M66 swarm/M66/a3_structure.py [L]
"""
import sys
import time
from m66lib import *

t0 = time.time()
L = int(sys.argv[1]) if len(sys.argv) > 1 else 10
n = L - 2
E = Engine(n + 1)
cj = complex_2jet(E)
sig, eta, nu, W0 = cj['sigma'], cj['eta'], cj['nu'], cj['W0']
dirs = level_dirs(E, n)
dirs.update(x_dirs(E, n - 1))
print('nine directions built (%.1fs)' % (time.time() - t0), flush=True)
cols = {k: E.dPsi(d, n - 2) for k, d in dirs.items()}
ok = True


def chk(label, val):
    global ok
    ok &= bool(val)
    print('%-88s %s' % (label, val), flush=True)


def maxz(col):
    return max([m[2] for m in col if m[2] > 0] + [0])


re3, im3 = ReIm(n - 3)
re4, im4 = ReIm(n - 4)
re5, im5 = ReIm(n - 5)
c3 = 8 * n * (n - 1) * (n - 2)
c4 = 8 * (n - 1) * (n - 2) * (n - 3)
c5 = Fraction(8, 3) * (n - 1) * (n - 2) * (n - 3) * (n - 4)
for nm, c in (('1', (1, 0)), ('i', (0, 1))):
    chk('G%s: Z-part = %d Re(sigma c z^%d), nothing above' % (nm, c3, n - 3),
        (zpart(cols['G' + nm], 1) - cst(c3) * cre(sig, c, re3, im3)).is_zero() and maxz(cols['G' + nm]) <= 1)
    chk('SH%s: Z-part = %d Re(nu c z^%d), nothing above' % (nm, c3, n - 3),
        (zpart(cols['SH' + nm], 1) - cst(c3) * cre(nu, c, re3, im3)).is_zero() and maxz(cols['SH' + nm]) <= 1)
    chk('K%s: Z^2-part = -%d Re(eta c z^%d), nothing above' % (nm, c4, n - 4),
        (zpart(cols['K' + nm], 2) + cst(c4) * cre(eta, c, re4, im4)).is_zero() and maxz(cols['K' + nm]) <= 2)
    mis = cmul((ZERO, -ONE), cmul(sig, eta))
    chk('X%s: Z^3-part = %s Re(-i sigma eta c z^%d), nothing above' % (nm, c5, n - 5),
        (zpart(cols['X' + nm], 3) - cst(c5) * cre(mis, c, re5, im5)).is_zero() and maxz(cols['X' + nm]) <= 3)
chk('SB: Z-part = -(W0/2) n(n-1)(n-2) x^%d, nothing above' % (n - 3),
    (zpart(cols['SB'], 1) + cst(Fraction(c3, 16)) * W0 * x ** (n - 3)).is_zero() and maxz(cols['SB']) <= 1)
# invisible combination at level n: F(c) = G(nu c) - SH(sigma c)
for nm, c in (('1', (1, 0)), ('i', (0, 1))):
    # G(nu c) = nu_r' G1 + nu_i' Gi with nu c = a + i b: g(Re((a + i b) z^n)) = a G1 + b Gi
    a_, b_ = cmul(nu, (cst(c[0]), cst(c[1])))
    p_, q_ = cmul(sig, (cst(c[0]), cst(c[1])))
    tot = {}
    for wt, key in ((a_, 'G1'), (b_, 'Gi'), (-p_, 'SH1'), (-q_, 'SHi')):
        for m, v in cols[key].items():
            if m[2] > 0:
                tot[m] = tot.get(m, ZERO) + wt * v
    chk('F(c=%s) = G(nu c) - SH(sigma c): zero on every z-type row' % nm, all(v.is_zero() for v in tot.values()))


def show(label, p):
    s_ = str(p)
    used = sorted({VARS[i] for e in p.to_dict() for i in range(3, NV) if e[i]})
    print('%s [%d terms; %s]: %s' % (label, len(p.to_dict()), ' '.join(used), s_ if len(s_) < 900 else s_[:900] + ' ...'))


# ---- the shear law: with l = lam_r x + lam_i y, lambda = eta + 2 sigma, and p~_j = sum_k C(k,j) (2l)^(k-j) p_k
# (the coefficients of the column in the sheared variable Z' = Z - 2l):  p~_2, p~_3 harmonic, d_y Lap_2 p~_1 = 0
# on K;  the Z-part of X is the first place where the shear law fails (3-jet).
lam = (eta[0] + cst(2) * sig[0], eta[1] + cst(2) * sig[1])
ll = lam[0] * x + lam[1] * y


def sheared(col, j):
    from math import comb as cb
    out = ZERO
    for k in range(j, 4):
        pk = zpart(col, k)
        if not pk.is_zero():
            out = out + cst(cb(k, j)) * (cst(2) * ll) ** (k - j) * pk
    return out


for nm in ('1', 'i'):
    chk('K%s: d_y Lap_2 (p_1 + 4 l p_2) = 0   (shear law, lambda = eta + 2 sigma)' % nm,
        D(lap2(sheared(cols['K' + nm], 1)), 1).is_zero())
    chk('X%s: Lap_2 (p_2 + 6 l p_3) = 0       (shear law)' % nm, lap2(sheared(cols['X' + nm], 2)).is_zero())
    chk('control: X%s: Lap_2 (p_2 + 5 l p_3) = 0 is false' % nm,
        not lap2(zpart(cols['X' + nm], 2) + cst(5) * ll * zpart(cols['X' + nm], 3)).is_zero())
import pickle
store = {}
for nm in ('1', 'i'):
    r_ = D(lap2(sheared(cols['X' + nm], 1)), 1)
    used = sorted({VARS[i] for e in r_.to_dict() for i in range(3, NV) if e[i]})
    print('X%s: R := d_y Lap_2 (p_1 + 4 l p_2 + 12 l^2 p_3): %d terms; variables %s' % (nm, len(r_.to_dict()),
                                                                                  ' '.join(used)))
    store[nm] = {e: str(c) for e, c in r_.to_dict().items()}
    j2only = ctx.from_dict({e: c for e, c in r_.to_dict().items() if not any(e[8:])})
    show('   its part free of the 3-jet', j2only)
    show('   its 3-jet part', r_ - j2only)
pickle.dump(store, open('swarm/M66/runs/a3_xres_L%d.pkl' % L, 'wb'))
print('ALL CHECKS PASS' if ok else 'SOME CHECK FAILED', '(%.1fs)' % (time.time() - t0))
