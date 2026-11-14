"""Linearised surface-free test at an axisymmetric vacuum seed, one toroidal mode at a time, exact mod p.

Seed chi0 = a*phi + f(R,z), f = sum_l c_l r^l P_l(cos theta) (axisymmetric harmonic polynomial).
Perturbation dchi = e^{lam phi} k(R,z).  T = det(grad F, grad G, grad H) linearises to dT = -(lam/R) E_lam k with
   E k = {G,H} dF + {H,F} dG + {F,G} dH,  {a,b} = a_R b_z - a_z b_R,
   dF = 2 D k,  dG = grad k.grad F + 2 D^2 k,  dH = grad k.grad G + D(grad k.grad F + 2 D^2 k),
   D = a lam / R^2 + f_R d_R + f_z d_z;    Laplace: k_RR + k_R/R + k_zz + lam^2 k / R^2 = 0.
Formal power series in (r, s) = (R - R0, z - z0) of degree <= M; rows: Laplace to degree M-2, E to degree M-3.
Columns ordered by DESCENDING degree, so the free columns of degree <= d count the dimension of the projection of
the solution space onto the d-jets (truncation freedom sits at the top degrees only).
usage: mode2d.py M a c1 c2 c3 c4 R0 z0 [lam ...]   lam: 'g' (random), 'i<n>' (n*sqrt(-1)), or an integer residue
"""
import sys, random, numpy as np, sympy as sp
from fractions import Fraction
from modp import P, Series, mm, rref, res, sqrt_m1

Rs, zs = sp.symbols('R z')
PL = [None, zs, zs**2 - Rs**2 / 2, zs**3 - sp.Rational(3, 2) * zs * Rs**2,
      zs**4 - 3 * zs**2 * Rs**2 + sp.Rational(3, 8) * Rs**4]


def setup(M, a, cs, R0, z0):
    S = Series(2, M)
    a = res(a)
    invR = S.inv_series((S.const(Fraction(R0)) + S.var(0)) % P)
    invR2 = S.mul(invR, invR)
    f = sum(sp.Rational(c) * PL[l] for l, c in enumerate(cs, start=1))
    fR = S.from_poly(sp.diff(f, Rs), (Rs, zs), (sp.Rational(R0), sp.Rational(z0)))
    fz = S.from_poly(sp.diff(f, zs), (Rs, zs), (sp.Rational(R0), sp.Rational(z0)))
    dR = lambda g: S.d_(g, 0); dz = lambda g: S.d_(g, 1)
    V = lambda g: (S.mul(fR, dR(g)) + S.mul(fz, dz(g))) % P
    F0 = (a * a % P * invR2 + S.mul(fR, fR) + S.mul(fz, fz)) % P
    G0 = V(F0); H0 = V(G0)
    br = lambda u, v: (S.mul(dR(u), dz(v)) - S.mul(dz(u), dR(v))) % P
    cGH, cHF, cFG = br(G0, H0), br(H0, F0), br(F0, G0)
    Dr, Dz = S.dmat(0), S.dmat(1)
    Mt = S.mulmat
    ops = dict(S=S, a=a, invR=invR, invR2=invR2, Dr=Dr, Dz=Dz, MfR=Mt(fR), Mfz=Mt(fz), MinvR=Mt(invR),
               MinvR2=Mt(invR2), MF=(Mt(dR(F0)), Mt(dR(F0)) * 0 + Mt(dz(F0))), MG=(Mt(dR(G0)), Mt(dz(G0))),
               MGH=Mt(cGH), MHF=Mt(cHF), MFG=Mt(cFG))
    info = dict(G0=G0[0], FG=cFG[0], fR=fR[0], fz=fz[0])
    return ops, info


def system(ops, lam):
    S = ops['S']; Dr, Dz = ops['Dr'], ops['Dz']
    Dl = (ops['a'] * lam % P * ops['MinvR2'] + mm(ops['MfR'], Dr) + mm(ops['Mfz'], Dz)) % P
    dF = 2 * Dl % P
    gF = (mm(ops['MF'][0], Dr) + mm(ops['MF'][1], Dz)) % P
    dG = (gF + mm(Dl, dF)) % P
    gG = (mm(ops['MG'][0], Dr) + mm(ops['MG'][1], Dz)) % P
    dH = (gG + mm(Dl, dG)) % P
    E = (mm(ops['MGH'], dF) + mm(ops['MHF'], dG) + mm(ops['MFG'], dH)) % P
    Lap = (mm(Dr, Dr) + mm(ops['MinvR'], Dr) + mm(Dz, Dz) + lam * lam % P * ops['MinvR2']) % P
    M = S.M
    rows = np.vstack([Lap[S.deg <= M - 2], E[S.deg <= M - 3]])
    order = np.argsort(-S.deg, kind='stable')                 # descending degree
    return rows[:, order], S.deg[order]


def analyse(ops, lam, label):
    A, degs = system(ops, lam)
    r, piv = rref(A)
    free = sorted(set(range(A.shape[1])) - set(piv))
    fd = [int(degs[c]) for c in free]
    hist = {d: fd.count(d) for d in sorted(set(fd))}
    lowdim = [sum(1 for d in fd if d <= k) for k in range(6)]
    print(f"  lam={label}: rows {A.shape[0]} cols {A.shape[1]} rank {r} kernel {A.shape[1] - r}; free cols by degree {hist};"
          f" dim of projection to d-jets d=0..5: {lowdim}", flush=True)
    return hist


if __name__ == "__main__":
    M = int(sys.argv[1]); a = Fraction(sys.argv[2]); cs = [Fraction(c) for c in sys.argv[3:7]]
    R0, z0 = Fraction(sys.argv[7]), Fraction(sys.argv[8])
    lams = sys.argv[9:] or ['g', 'g', 'i1', 'i-1', 'i2', 'i3']
    ops, info = setup(M, a, cs, R0, z0)
    print(f"M={M} a={a} c={[str(c) for c in cs]} base=({R0},{z0}) P={P}; at base: G0={info['G0']} {{F,G}}={info['FG']}"
          f" f_R={info['fR']} f_z={info['fz']} (residues)", flush=True)
    I = sqrt_m1(); rnd = random.Random(7)
    for l in lams:
        if l == 'g':
            lam = rnd.randrange(2, P - 1); lab = f'random {lam}'
        elif l.startswith('i'):
            lam = int(l[1:]) * I % P; lab = l
        else:
            lam = int(l) % P; lab = l
        analyse(ops, lam, lab)
