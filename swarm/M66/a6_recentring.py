# Last updated 2026-11-22 03:40 by M66 (Claude Fable 5.2)
"""M66 a6: exact check of the two identities behind the GENERAL re-centring identity (no symmetry, any 2-jet).

Psi(y) = Delta(u.grad|grad chi|^2), Phi_k(y) = [Psi(y_(<=k+3))]_k.  For a random rational polynomial pair y (chi of
degree 9, u of degree 8, NOT a solution of anything; only chi_9 harmonic):
 (T) translation:  d_z Phi_6(y) = D Phi_5(y_(<=8)) [ (d_z y)_(<=8) ]           (all 21 coefficients)
 (E) equivariance: D Phi_5(y)[a.y] = a.Phi_5(y) for the generators a of rotations (3), the dilation and the scaling
     (chi, u) -> (chi/mu, mu u):  a.Phi = -(Om x).grad Phi;  x.grad Phi + 3 Phi;  -Phi.
On a stage-9 jet Phi_5(y) = 0, so (T) + (E) give  c [Phi_6]_(a,b,c) = [D Phi_5(y)[d_z y + a.y]]_(a,b,c-1) for every a,
in particular for the normal-form-restoring a(y): xi(y) = d_z y + a(y).y  (M32 Lemma 5, M37 Prop. T).
Dict polynomials with Fractions (functions of prior/general_pooled.py); no linear algebra.
usage: swarm/sw run M66 swarm/M66/a6_recentring.py [seed]
"""
import sys
import random
from fractions import Fraction as Fr
sys.path.insert(0, 'swarm/M66/prior')
import general_pooled as gp

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
rng = random.Random(seed)


def rnd():
    v = Fr(rng.randint(-5, 5), rng.randint(1, 4))
    return v if v else Fr(1, 3)


def rpoly(dmin, dmax, dens=0.5):
    p = {}
    for d in range(dmin, dmax + 1):
        for m in gp.monos(d):
            if rng.random() < dens:
                v = rnd()
                if v:
                    p[m] = v
    return p


def cpow(lin, n):
    """(lin)^n for a complex linear form given as (re dict, im dict): returns (Re, Im) dict polynomials"""
    re_, im_ = {(0, 0, 0): Fr(1)}, {}
    for _ in range(n):
        re_, im_ = gp.padd(gp.pmul(re_, lin[0]), gp.psc(-1, gp.pmul(im_, lin[1]))), \
            gp.padd(gp.pmul(re_, lin[1]), gp.pmul(im_, lin[0]))
    return re_, im_


X_, Y_, Z_ = {(1, 0, 0): Fr(1)}, {(0, 1, 0): Fr(1)}, {(0, 0, 1): Fr(1)}
h9 = {}
for lin in ((X_, Y_), (X_, Z_), (Y_, Z_), (gp.padd(X_, gp.psc(Fr(3, 5), Z_)), gp.psc(Fr(4, 5), Z_))):
    # (a.x)^9 with a.a = 0: (x + i y), (x + i z), (y + i z); the last one: (x + 3z/5) + i (4z/5)?  not null -> skip test
    re_, im_ = cpow(lin, 9)
    if not gp.plap(re_):
        h9 = gp.padd(h9, gp.psc(rnd(), re_), gp.psc(rnd(), im_))
h9 = gp.padd(h9, gp.psc(rnd(), gp.pmul(Z_, cpow((X_, Y_), 8)[0])))
assert not gp.plap(h9) and h9
chi = gp.padd(rpoly(1, 2, 1.0), rpoly(3, 8), h9)          # dense low part: B0, u0, Hess, grad u all non-zero
u = [gp.padd(rpoly(0, 1, 1.0), rpoly(2, 8)) for _ in range(3)]


def trunc(p, d):
    return {m: c for m, c in p.items() if sum(m) <= d}


def Psi(chi, u):
    B = gp.pgrad(chi)
    return gp.plap(gp.pdot(u, gp.pgrad(gp.pdot(B, B))))


def Phi(chi, u, k):
    return gp.degpart(Psi(trunc(chi, k + 3), [trunc(w, k + 2) for w in u]), k)


def dPhi(chi, u, dchi, du, k):
    chi, u = trunc(chi, k + 3), [trunc(w, k + 2) for w in u]
    dchi, du = trunc(dchi, k + 3), [trunc(w, k + 2) for w in du]
    B, b = gp.pgrad(chi), gp.pgrad(dchi)
    F = gp.pdot(B, B)
    raw = gp.padd(gp.pdot(du, gp.pgrad(F)), gp.pdot(u, gp.pgrad(gp.psc(2, gp.pdot(B, b)))))
    return gp.degpart(gp.plap(raw), k)


def same(a, b):
    return all(a.get(m, 0) == b.get(m, 0) for m in set(a) | set(b))


ok = True
lhs = gp.pd(Phi(chi, u, 6), 2)
rhs = dPhi(chi, u, gp.pd(chi, 2), [gp.pd(w, 2) for w in u], 5)
t_ok = same(lhs, rhs) and len(lhs) > 15
print('(T) d_z Phi_6(y) = D Phi_5(y)[d_z y]: %s (%d non-zero coefficients)' % (t_ok, len(lhs)))
ok &= t_ok
# control: without harmonic chi_9 the identity fails
chi_bad = gp.padd(chi, {(9, 0, 0): Fr(1)})
c_ok = not same(gp.pd(Phi(chi_bad, u, 6), 2), dPhi(chi_bad, u, gp.pd(chi_bad, 2), [gp.pd(w, 2) for w in u], 5))
print('    control (chi_9 not harmonic): identity fails: %s' % c_ok)
ok &= c_ok
phi5 = Phi(chi, u, 5)
xs = [X_, Y_, Z_]


def xgrad(M, p):
    """(M x).grad p for a 3x3 matrix M of Fractions"""
    out = {}
    for i in range(3):
        vi = {}
        for j in range(3):
            if M[i][j]:
                vi = gp.padd(vi, gp.psc(M[i][j], xs[j]))
        out = gp.padd(out, gp.pmul(vi, gp.pd(p, i)))
    return out


gens = []
for (i, j) in ((0, 1), (0, 2), (1, 2)):
    Om = [[Fr(0)] * 3 for _ in range(3)]
    Om[i][j], Om[j][i] = Fr(1), Fr(-1)
    dchi = gp.psc(-1, xgrad(Om, chi))
    du = [gp.padd(*([gp.psc(Om[a][b], u[b]) for b in range(3) if Om[a][b]] + [gp.psc(-1, xgrad(Om, u[a]))]))
          for a in range(3)]
    gens.append(('rotation %d%d' % (i, j), dchi, du, gp.psc(-1, xgrad(Om, phi5))))
Id = [[Fr(int(i == j)) for j in range(3)] for i in range(3)]
gens.append(('dilation', gp.padd(xgrad(Id, chi), gp.psc(-1, chi)), [xgrad(Id, w) for w in u],
             gp.padd(xgrad(Id, phi5), gp.psc(3, phi5))))
gens.append(('scaling', gp.psc(-1, chi), [dict(w) for w in u], gp.psc(-1, phi5)))
for nm, dchi, du, want in gens:
    got = dPhi(chi, u, dchi, du, 5)
    e_ok = same(got, want)
    print('(E) %s: D Phi_5(y)[a.y] = a.Phi_5(y): %s' % (nm, e_ok))
    ok &= e_ok
nm, dchi, du, want = gens[3]
c2 = not same(dPhi(chi, u, dchi, du, 5), gp.padd(xgrad(Id, phi5), gp.psc(2, phi5)))
print('    control (dilation weight 2 instead of 3): fails: %s' % c2)
ok &= c2
print('ALL CHECKS PASS' if ok else 'SOME CHECK FAILED')

# ---- appended 2026-11-22 03:50: a sound control for (T).  The harmonicity of chi_9 matters only through
# omitted = 2 [(du0.grad)(B0.grad) + (u0.grad)(dB0.grad)] Lap chi_9,  du0 = d_z u_1, dB0 = grad d_z chi_2.
B0 = [chi.get(m, Fr(0)) for m in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
u0 = [w.get((0, 0, 0), Fr(0)) for w in u]
du0 = [w.get((0, 0, 1), Fr(0)) for w in u]
dB0 = [chi.get((1, 0, 1), Fr(0)), chi.get((0, 1, 1), Fr(0)), 2 * chi.get((0, 0, 2), Fr(0))]
print('    B0 = %s, u0 = %s, d_z u_1 = %s, grad d_z chi_2 = %s' % (B0, u0, du0, dB0))
bad = None
for mm in ((9, 0, 0), (0, 9, 0), (7, 2, 0), (5, 2, 2), (3, 3, 3)):
    chi_b = gp.padd(chi, {mm: Fr(1)})
    if not same(gp.pd(Phi(chi_b, u, 6), 2), dPhi(chi_b, u, gp.pd(chi_b, 2), [gp.pd(w, 2) for w in u], 5)):
        bad = mm
        break
print('    control (a non-harmonic monomial added to chi_9): identity fails at %s: %s' % (bad, bad is not None))
print('FINAL: %s' % ('ALL CHECKS PASS' if (t_ok and bad is not None and c2 and all(same(dPhi(chi, u, g[1], g[2], 5), g[3]) for g in gens)) else 'SOME CHECK FAILED'))
