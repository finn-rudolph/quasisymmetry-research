"""Referee's independent check of M311 Theorem 2 (E_k) and of the eps^2 step of Proposition 5, exact over Q(i).

Own formulation, not taken from the lane's scripts: the label change xi is a separate unknown series,
  linear (harmonic e^{i(m th + kz z)}):  curl b = lam b + lam' xi B,  div b = 0,  B.grad xi + b_r = 0,
with b = O(x) (same trace) and xi = O(x) (S stays a level of the perturbed label), x = r - 1.
Background: force-free cylinder B = (0, Bt, Bz)(r), r Bt' = r lam Bz - Bt, Bz' = -lam Bt, lam = lam0 + lam1 x,
z-period 2 pi (phi = z), shearless and resonant at r = 1 for the harmonic (m, kz).
Prediction from the theorem's own definitions (proof.md (A4), Theorem 2):
  q = J0 |B|^2/(psi1^2 |grad x|^2) with J = r, psi' = r Bz;  iota = Bt/(r Bz);  rho = Lambda_1 qbar / iota_2;
  a mode with b = O(x^k), b != O(x^{k+1}) exists iff rho = k(k+1) (k >= 2; j = 2).
Nonlinear step (eps^2, harmonic 2): B~ = B + eps b1 + eps^2 b2, x~ = x + eps xi1 + eps^2 xi2, lam~ = Lambda(x~) + O(eps^2)
(the eps^2 change of Lambda is harmonic 0 only):
  curl b2 - lam b2 - lam' xi2 B = lam' xi1 b1,   div b2 = 0,   B.grad xi2 + b2_r = -(b1.grad xi1)   at e^{2iu}.
Usage: indep_cyl.py Bt0_num Bt0_den  (Bz0 = 1; resonant harmonic chosen from iota0)."""
import sys
import sympy as sp
from fractions import Fraction

I = sp.I
x = sp.symbols('x')

def series_bg(Bt0, Bz0, lam, N):
    lam = sp.Poly(lam, x).all_coeffs()[::-1] + [0]*(N + 4)
    Bt, Bz = [sp.Rational(Bt0)], [sp.Rational(Bz0)]
    for n in range(N + 2):
        # r Bt' = r lam Bz - Bt with r = 1 + x:  (n+1) Bt_{n+1} + n Bt_n = (lam Bz)_n + (lam Bz)_{n-1} - Bt_n
        lb = lambda k: sum(lam[j]*Bz[k-j] for j in range(k+1)) if k >= 0 else 0
        Bt.append(sp.expand((lb(n) + lb(n-1) - Bt[n] - n*Bt[n])/(n + 1)))
        Bz.append(sp.expand(-sum(lam[j]*Bt[n-j] for j in range(n+1))/(n + 1)))
    return sum(c*x**i for i, c in enumerate(Bt)), sum(c*x**i for i, c in enumerate(Bz))

def trunc(e, N):
    e = sp.expand(e)
    return sum(e.coeff(x, i)*x**i for i in range(N + 1))

def iota_series(Bt, Bz, N):
    r = 1 + x
    return sp.series(Bt/(r*Bz), x, 0, N).removeO()

def unknowns(tag, N, lo=1):
    cs = {c: list(sp.symbols(f'{c}{tag}_{lo}:{N+1}')) for c in ('br', 'bt', 'bz', 'xi')}
    ser = {c: sum(v[i-lo]*x**i for i in range(lo, N+1)) for c, v in cs.items()}
    allsyms = [s for c in ('br', 'bt', 'bz', 'xi') for s in cs[c]]
    return cs, ser, allsyms

def equations(m, kz, Bt, Bz, lam, s, f, g, E):
    """r * (curl b - lam b - lam' xi B - f), div b * r, r*(B.grad xi + b_r + g); coefficients x^0..x^{E-1}."""
    r = 1 + x
    lp = sp.diff(lam, x)
    br, bt, bz, xi = s['br'], s['bt'], s['bz'], s['xi']
    Er = I*m*bz - I*kz*r*bt - r*lam*br - r*f[0]
    Et = r*(I*kz*br - sp.diff(bz, x) - lam*bt - lp*xi*Bt - f[1])
    Ez = sp.diff(r*bt, x) - I*m*br - r*lam*bz - r*lp*xi*Bz - r*f[2]
    D = sp.diff(r*br, x) + I*m*bt + I*kz*r*bz
    Lb = I*(m*Bt + kz*r*Bz)*xi + r*br + r*g
    eqs = []
    for e in (Er, Et, Ez, D, Lb):
        e = sp.expand(e)
        eqs += [e.coeff(x, i) for i in range(E)]
    return eqs

def solve(m, kz, Bt, Bz, lam, N, f=(0, 0, 0), g=0, tag='a'):
    cs, s, syms = unknowns(tag, N)
    eqs = equations(m, kz, Bt, Bz, lam, s, f, g, N - 2)
    sol = sp.linsolve(eqs, syms[::-1])       # low orders last: they become the free parameters
    if sol == sp.S.EmptySet:
        return None
    (v,) = sol
    rep = dict(zip(syms[::-1], v))
    return cs, s, rep

def low_freedom(cs, rep, M):
    """free symbols entering coefficients of order <= M of b and xi"""
    fr = set()
    for c in cs:
        for i, sym in enumerate(cs[c]):
            if i + 1 <= M:
                fr |= sp.sympify(rep[sym]).free_symbols
    return fr

def order_of(cs, rep, comp, sub):
    for i, sym in enumerate(cs[comp]):
        if sp.expand(sp.sympify(rep[sym]).subs(sub)) != 0:
            return i + 1
    return None

def main():
    p, q = int(sys.argv[1]), int(sys.argv[2])
    N = int(sys.argv[3]) if len(sys.argv) > 3 else 14
    Bt0, Bz0 = sp.Rational(p, q), sp.Integer(1)
    t0 = Bt0/Bz0
    lam0 = 2*t0/(1 + t0**2)                      # shearless: (t/r)' = 0 at r = 1
    iota0 = t0                                   # z-period 2 pi, phi = z
    num, den = sp.fraction(sp.nsimplify(iota0))  # iota0 = n/m in lowest terms: resonant harmonic e^{i(m th - n z)}
    m1, kz1 = int(den), -int(num)
    print(f'Bt0 = {Bt0}, Bz0 = {Bz0}, iota0 = {iota0}, lam0 = {lam0}, resonant harmonic (m, kz) = ({m1}, {kz1})')
    l1 = sp.symbols('l1')
    Bt, Bz = series_bg(Bt0, Bz0, lam0 + l1*x, 6)
    io = sp.expand(iota_series(Bt, Bz, 4))
    print('iota series:', [sp.factor(io.coeff(x, i)) for i in range(4)])
    assert io.coeff(x, 0) == iota0 and sp.simplify(io.coeff(x, 1)) == 0
    iota2 = sp.factor(io.coeff(x, 2))
    qbar = (Bt0**2 + Bz0**2)/Bz0**2              # J0 = 1, psi1 = Bz0, |grad x| = 1
    rho = sp.factor(l1*qbar/iota2)
    print('qbar =', qbar, ' iota_2 =', iota2, ' rho(l1) =', rho)
    F = sp.expand(m1*Bt/(1) + kz1*(1 + x)*Bz)    # r k.B
    print('r k.B (l1 symbolic) x^0, x^1:', sp.simplify(F.coeff(x, 0)), sp.simplify(F.coeff(x, 1)))
    targets = {}
    for k in (2, 3, 4):
        sol = sp.solve(sp.Eq(rho, k*(k + 1)), l1)
        targets[k] = sol[0]
    print('predicted lam1 for rho = 6, 12, 20:', targets)
    tests = [(f'rho={k*(k+1)} (k={k})', targets[k]) for k in (2, 3, 4)]
    tests += [('rho=12 + perturbation', targets[3] + sp.Rational(1, 1000)), ('generic lam1 = -1/3', sp.Rational(-1, 3))]
    results = {}
    for name, lam1 in tests:
        lam = lam0 + lam1*x
        Bt, Bz = series_bg(Bt0, Bz0, lam, N + 4)
        Bt, Bz = trunc(Bt, N + 3), trunc(Bz, N + 3)
        out = []
        for ell in (1, 2):
            cs, s, rep = solve(ell*m1, ell*kz1, Bt, Bz, lam, N, tag=f'h{ell}')
            M = 6
            fr = low_freedom(cs, rep, M)
            line = f'  ell={ell}: free parameters entering orders <= {M}: {len(fr)}'
            if len(fr) == 1:
                (a,) = fr
                sub = {sy: (1 if sy == a else 0) for sy in set().union(*[sp.sympify(v).free_symbols for v in rep.values()])}
                ords = {c: order_of(cs, rep, c, sub) for c in cs}
                line += f'; orders of (b_r, b_t, b_z, xi) = ({ords["br"]}, {ords["bt"]}, {ords["bz"]}, {ords["xi"]})'
            out.append(line)
        print(f'{name}: lam1 = {lam1}, rho = {sp.nsimplify(rho.subs(l1, lam1))}')
        for line in out:
            print(line, flush=True)
        results[name] = (lam1, out)
    return Bt0, Bz0, lam0, m1, kz1, targets

if __name__ == '__main__':
    main()
