"""M151 check (group 4): an independent first-principles derivation of second-order vacuum QS in Mercier
coordinates (the setting of Jorge, Sengupta, Landreman, NF 60 076021 (2020), arXiv:2003.06388, Secs. 2-3), tested
against local solutions of level 3 (= M23's Q2 = 0, by c3_vs_q2.py).

Setting (B0 = etabar = 1): x = r0(s) + rho (cos th n + sin th b); omega = th + gamma(s), gamma' = tau; metric
d rho^2 + rho^2 d omega^2 + h^2 ds^2, h = 1 - kappa rho cos th; d/ds at fixed omega = d_s - tau d_th.
Unknowns: B = grad phi (vacuum), psi with B.grad psi = 0, QS in JSL's form  B.grad|B| = F(psi) (grad phi x grad psi).grad|B|.
Expansion: phi = s + rho^2 phi2 + rho^3 phi3, psi = rho^2 psi2 + rho^3 psi3, with
  phi2 = (1/2)[(nu sigma - kappa'/kappa) cos 2th - (nu/kappa^2 + tau) sin 2th]            (JSL eq. phi23qs)
  phi3 = (kappa/4)[(nu/2 - kappa'/kappa) cos th - (nu/(2 kappa^2) + tau) sin th] + phi33c cos 3th + phi33s sin 3th
  psi2 = pi r^2/rho^2 for X1 = r cos(vartheta)/kappa, Y1 = kappa r (sin vartheta + sigma cos vartheta)
  psi3 = psi31c cos th + psi31s sin th + psi33c cos 3th + psi33s sin 3th   (all unknown)
Checks: Laplace at rho^0, rho^1; B.grad psi at rho^2; QS at rho^1 (these fix the conventions, F0 = nu/(2 pi)).
Test: QS at rho^2 (harmonics 0, 2, 4) and B.grad psi at rho^3 (harmonics 1, 3) as a linear system for the six unknown
functions in Taylor series (exact rationals), on local solutions of level 3 (jsl_vs_c3.run, two instances in
jsl_derive_data.py) and on controls (kappa''' shifted by 1/10).  Option --printed: phi31 as printed in JSL eq. (30).
Fourier harmonics via z = e^{i th}.
"""
import sys
import time
from fractions import Fraction as Fr
import sympy as sp
sys.path.insert(0, '/home/d92/Code/mhd/swarm/M151/checks')

s, z = sp.symbols('s z')
nu = sp.Symbol('nu')
I = sp.I
kap, tau, sig = [sp.Function(n)(s) for n in ('kappa', 'tau', 'sigma')]
UNK = [sp.Function(n)(s) for n in ('phi33c', 'phi33s', 'psi31c', 'psi31s', 'psi33c', 'psi33s')]
p33c, p33s, a31c, a31s, a33c, a33s = UNK
F0 = nu / 2      # = nu/(2 pi) times the factor pi taken out of psi (psi2 below is r^2/rho^2, psi3 rescaled by 1/pi)
c = lambda m: (z**m + z**-m) / 2
sn = lambda m: (z**m - z**-m) / (2 * I)
kp = kap.diff(s)
NT = 4  # number of rho-orders kept (rho^0 .. rho^3)

phi2 = sp.Rational(1, 2) * ((nu * sig - kp / kap) * c(2) - (nu / kap**2 + tau) * sn(2))
# m = 1 part of phi3 from the Laplace equation at rho^1 (solved by hand, checked below).  JSL's printed eq. (phi23qs)
# has pi B0 F0 = nu/2 where this has nu sigma/2 in the cos(th) coefficient: PHI31_AS_PRINTED = True reproduces it.
PHI31_AS_PRINTED = '--printed' in sys.argv
phi3 = (kap / 4 * (((nu / 2 if PHI31_AS_PRINTED else nu * sig / 2) - kp / kap) * c(1) - (nu / (2 * kap**2) + tau) * sn(1))
        + p33c * c(3) + p33s * sn(3))
CC = kap**2 * (1 + sig**2 + 1 / kap**4) / 2
psi2 = CC + (CC - 1 / kap**2) * c(2) - sig * sn(2)
psi3 = a31c * c(1) + a31s * sn(1) + a33c * c(3) + a33s * sn(3)

ricc = -nu * (1 + sig**2 + 1 / kap**4) - 2 * tau / kap**2


def red(e):
    """impose the Riccati equation"""
    for _ in range(3):
        e = e.subs(sig.diff(s, 2), ricc.diff(s)).subs(sig.diff(s), ricc)
    return e


def ex(e): return sp.expand(e)


# series in rho: list of NT coefficients (functions of z, s), index = power of rho (powers < 0 must vanish)
def smul(a, b):
    return [ex(sum(a[i] * b[k - i] for i in range(k + 1))) for k in range(NT)]


def sadd(*xs): return [ex(sum(x[k] for x in xs)) for k in range(NT)]
def sscale(a, f): return [ex(f * x) for x in a]
def dth(e): return ex(I * z * sp.diff(e, z))
def Ds(e): return ex(sp.diff(e, s) - tau * dth(e))


cz = c(1)
hinv = [ex((kap * cz)**k) for k in range(NT)]           # 1/h
h = [sp.Integer(1), ex(-kap * cz)] + [0] * (NT - 2)


def grad(f):
    """orthonormal components (rho, omega, s) of grad f, f = sum rho^k f[k]"""
    fr = [ex((k + 1) * f[k + 1]) if k + 1 < NT else 0 for k in range(NT)]          # coefficient of rho^k in f_rho
    fo = [dth(f[k + 1]) if k + 1 < NT else 0 for k in range(NT)]                   # f_omega / rho
    fs = smul([Ds(x) for x in f], hinv)                                            # f_s / h
    return fr, fo, fs


def dot(g1, g2): return sadd(*[smul(a, b) for a, b in zip(g1, g2)])


def det3(ga, gb, gc):
    (a1, a2, a3), (b1, b2, b3), (c1, c2, c3) = ga, gb, gc
    t1 = smul(a1, sadd(smul(b2, c3), sscale(smul(b3, c2), -1)))
    t2 = smul(a2, sadd(smul(b1, c3), sscale(smul(b3, c1), -1)))
    t3 = smul(a3, sadd(smul(b1, c2), sscale(smul(b2, c1), -1)))
    return sadd(t1, sscale(t2, -1), t3)


def sqrt1(q):
    """sqrt of 1 + q1 rho + q2 rho^2 + q3 rho^3 (q[0] = 1)"""
    q1, q2, q3 = q[1], q[2], q[3]
    return [sp.Integer(1), ex(q1 / 2), ex(q2 / 2 - q1**2 / 8), ex(q3 / 2 - q1 * q2 / 4 + q1**3 / 16)]


def harm(e, m):
    """coefficient of z^m"""
    e = ex(e)
    return ex(sum(t / z**m for t in sp.Add.make_args(e) if sp.degree(t * z**20, z) - 20 == m) if e != 0 else 0)


t0 = time.time()
PHI = [s, 0, phi2, phi3]
PSI = [0, 0, psi2, psi3]
gphi = grad(PHI)
gpsi = grad(PSI)
q = dot(gphi, gphi)
assert ex(q[0] - 1) == 0
B = sqrt1(q)
gB = grad(B)
BdotPsi = dot(gphi, gpsi)
QS = sadd(dot(gphi, gB), sscale(det3(gphi, gpsi, gB), -F0))
# Laplacian: (1/(rho h)) [d_rho(rho h phi_rho) + d_om(h phi_om / rho) + d_s(rho phi_s / h)]
fr, fo, fs = gphi
rho_shift = lambda a: [0] + a[:NT - 1]                      # multiply by rho
A1 = smul(rho_shift(fr), h); A1r = [ex(k * A1[k]) for k in range(NT)]   # d_rho(rho h phi_rho), lowered later
A2 = [dth(x) for x in smul(h, fo)]                                      # d_om(h phi_om/rho)  (already /rho)
A3 = [Ds(x) for x in rho_shift(fs)]                                     # d_s(rho phi_s/h)
# rho h Lap = A1r/rho*rho... collect: d_rho(rho h phi_rho) has coefficient k*A1[k] at rho^(k-1)
lap_rho_h = [ex((k + 1) * A1[k + 1] if k + 1 < NT else 0) for k in range(NT)]   # coefficient of rho^k
lap = sadd(lap_rho_h, A2, A3)   # rho h Lap at rho^k;  Lap at rho^j  <->  index j + 1
print('built series %.1fs' % (time.time() - t0))
print('rho h Lap at rho^0:', sp.simplify(lap[0]))
print('Laplace rho^0:', [sp.simplify(harm(lap[1], m)) for m in range(-2, 3)])
print('Laplace rho^1 (m = 1, 3):', [sp.simplify(red(harm(lap[2], m))) for m in (1, 3)])
print('B.grad psi rho^0..2:', [sp.simplify(red(BdotPsi[k])) for k in range(3)])
print('QS rho^0, rho^1:', [sp.simplify(red(QS[k])) for k in range(2)])
print('checks %.1fs' % (time.time() - t0))
E3 = {m: harm(QS[2], m) for m in (0, 2, 4)}
E2 = {m: harm(BdotPsi[3], m) for m in (1, 3)}
print('other harmonics zero:', all(harm(QS[2], m) == 0 for m in (1, 3, 5, 6)), all(harm(BdotPsi[3], m) == 0 for m in (0, 2, 4, 5)))


# ---------------- test on local solutions of level 3 ----------------
def realparts(expr_full, ms):
    out = []
    for m in ms:
        ep, em = harm(expr_full, m), harm(expr_full, -m)
        if m == 0:
            out.append(ex(ep))
        else:
            out += [ex(ep + em), ex(I * (ep - em))]
    return out


EQS = realparts(QS[2], (0, 2, 4)) + realparts(BdotPsi[3], (1, 3))
assert all(not e.has(I) for e in EQS)
U = sp.symbols('u0:6'); DU = sp.symbols('du0:6')
K = sp.symbols('k0:5'); T = sp.symbols('t0:4'); SG = sp.symbols('g0:4')
def symb(e):
    e = red(e)
    for j, f in enumerate(UNK):
        e = e.subs(f.diff(s), DU[j]).subs(f, U[j])
    for n in range(4, 0, -1):
        e = e.subs(kap.diff(s, n), K[n]).subs(tau.diff(s, n), T[n] if n < 4 else 0).subs(sig.diff(s, n), SG[n] if n < 4 else 0)
    return ex(e.subs({kap: K[0], tau: T[0], sig: SG[0]}))
EQS = [symb(e) for e in EQS]
assert all(not (e.has(s) or e.has(z)) for e in EQS), [e.free_symbols for e in EQS]
print('equation count', len(EQS), '; derivatives of unknowns present:', sorted({str(x) for e in EQS for x in e.free_symbols if str(x).startswith('du')}))
print('max kappa derivative:', max(n for n in range(5) for e in EQS if e.has(K[n])), '; sigma derivatives:', [n for n in range(4) if any(e.has(SG[n]) for e in EQS)])
print('symbolic %.1fs' % (time.time() - t0))

import jsl_vs_c3 as JV
S, Frac = JV.S, Fr


def rank(rows):
    rows = [r[:] for r in rows]; rk = 0; ncol = len(rows[0]) if rows else 0
    for col in range(ncol):
        piv = next((i for i in range(rk, len(rows)) if rows[i][col] != 0), None)
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        p = rows[rk]
        for i in range(len(rows)):
            if i != rk and rows[i][col] != 0:
                f = rows[i][col] / p[col]
                rows[i] = [a - f * b for a, b in zip(rows[i], p)]
        rk += 1
    return rk


from jsl_derive_data import DATA   # the two random rational instances


def test(perturb, L=8, inst=0):
    data = DATA[inst]; nuv = data['nu']
    kc, sc, tc = JV.run(**data, perturb=perturb, return_series=True)
    ks = [S(kc)]; ts = [S(tc)]; gs = [S(sc)]
    for _ in range(4):
        ks.append(ks[-1].d()); ts.append(ts[-1].d()); gs.append(gs[-1].d())
    Lc = L + 1
    cut = lambda x: S(x.c[:Lc])
    env = [cut(x) for x in ks] + [cut(x) for x in ts] + [cut(x) for x in gs]
    syms = list(K) + list(T[:4]) + [sp.Symbol('t4x')] + list(SG) + [sp.Symbol('g4x')]
    nuS = sp.Rational(nuv.numerator, nuv.denominator)
    ncol = 6 * (L + 1)
    rows = []
    for e in EQS:
        e = e.subs(nu, nuS)
        parts = [e.coeff(U[j]) for j in range(6)] + [e.coeff(DU[j]) for j in range(6)]
        C = ex(e - sum(U[j] * parts[j] + DU[j] * parts[6 + j] for j in range(6)))
        def ser(x):
            if x == 0:
                return S([Frac(0)] * Lc)
            v = JV.xl(syms, x)(*env)
            return v if isinstance(v, S) else S([Frac(sp.Rational(v).p, sp.Rational(v).q)] + [Frac(0)] * (Lc - 1))
        Ps = [ser(x) for x in parts]; Cs = ser(C)
        for m in range(L):
            row = [Frac(0)] * (ncol + 1)
            for j in range(6):
                for i in range(m + 1):
                    row[j * (L + 1) + i] += Ps[j].c[m - i]
                    row[j * (L + 1) + i + 1] += Ps[6 + j].c[m - i] * (i + 1)
            row[ncol] = -Cs.c[m]
            rows.append(row)
    r = rank([row[:ncol] for row in rows]); ra = rank(rows)
    return len(rows), ncol, r, ra


print('phi31 as printed in JSL eq. (phi23qs):' if PHI31_AS_PRINTED else 'phi31 from the Laplace equation:')
for inst in (0, 1):
    for name, pert in (('level-3 solution', 0), ('control (Q2 != 0)', sp.Rational(1, 10))):
        n, nc, r, ra = test(pert, inst=inst)
        print('instance %d  %-18s equations %d, unknown coefficients %d, rank %d, augmented rank %d, consistent: %s'
              % (inst, name, n, nc, r, ra, r == ra))
print('done %.1fs' % (time.time() - t0))
