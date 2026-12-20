"""Referee's independent eps^2 test of M311 Proposition 5 / the obstruction at k = j = 2, exact over Q(i).

Own formulation (see indep_cyl.py). Background: force-free cylinder, z-period 2 pi, Bz0 = 1, Bt0 = p/q, shearless and
resonant at r = 1; lam1 chosen so that rho = Lambda_1 qbar/iota_2 = k(k+1).
eps^1: the harmonic-1 mode (b1, xi1), b1 = O(x^k), normalised by [x^k] b1_theta = 1, all other free symbols 0.
eps^2, harmonic 2 (B~ = B + eps b1 + eps^2 b2, x~ = x + eps xi1 + eps^2 xi2, lam~ = Lambda(x~) + O(eps^2) harmonic 0):
  curl b2 - lam b2 - lam' xi2 B = lam' xi1 b1,   div b2 = 0,   B.grad xi2 + b2_r = -(b1.grad xi1),
with b2 = O(x), xi2 = O(x). Prints whether this forced system is consistent.
Truncation: b1 is computed at N and N+4; only coefficients that agree are used (trusted orders T1), and the
harmonic-2 equations are imposed only through orders whose forcing is trusted.
Usage: indep_eps2.py p q k [N]"""
import sys
import sympy as sp
from indep_cyl import series_bg, trunc, iota_series, unknowns, equations, I, x

def mode(m, kz, Bt, Bz, lam, N, k, tag):
    cs, s, syms = unknowns(tag, N)
    eqs = equations(m, kz, Bt, Bz, lam, s, (0, 0, 0), 0, N - 2)
    (v,) = sp.linsolve(eqs, syms[::-1])
    rep = dict(zip(syms[::-1], v))
    allfree = set().union(*[sp.sympify(t).free_symbols for t in rep.values()])
    low = set()
    for c in cs:
        for i, sym in enumerate(cs[c][:6]):
            low |= sp.sympify(rep[sym]).free_symbols
    assert len(low) == 1, low
    (a,) = low
    sub0 = {t: 0 for t in allfree if t != a}
    lead = sp.expand(sp.sympify(rep[cs['bt'][k - 1]]).subs(sub0))
    ca = lead.coeff(a)
    assert ca != 0 and sp.expand(lead - ca*a) == 0
    sub = dict(sub0); sub[a] = 1/ca
    coef = {c: [sp.expand(sp.sympify(rep[sym]).subs(sub)) for sym in cs[c]] for c in cs}   # orders 1..N
    return coef

def main():
    p, q, k = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    N = int(sys.argv[4]) if len(sys.argv) > 4 else 14
    Bt0, Bz0 = sp.Rational(p, q), sp.Integer(1)
    t0 = Bt0
    lam0 = 2*t0/(1 + t0**2)
    num, den = sp.fraction(t0)
    m1, kz1 = int(den), -int(num)
    l1 = sp.symbols('l1')
    Bts, Bzs = series_bg(Bt0, Bz0, lam0 + l1*x, 6)
    io = sp.expand(iota_series(Bts, Bzs, 4))
    rho = l1*(1 + t0**2)/io.coeff(x, 2)
    lam1 = sp.solve(sp.Eq(rho, k*(k + 1)), l1)[0]
    lam = lam0 + lam1*x
    print(f'Bt0 = {Bt0}, lam0 = {lam0}, harmonic 1 = (m, kz) = ({m1}, {kz1}), k = {k}, rho = {k*(k+1)}, lam1 = {lam1}, N = {N}')
    modes = []
    for NN in (N, N + 4):
        Bt, Bz = series_bg(Bt0, Bz0, lam, NN + 4)
        Bt, Bz = trunc(Bt, NN + 3), trunc(Bz, NN + 3)
        modes.append(mode(m1, kz1, Bt, Bz, lam, NN, k, f'm{NN}'))
    T1 = 0
    while all(modes[0][c][T1] == modes[1][c][T1] for c in modes[0]) and T1 + 1 < N:
        T1 += 1
    print(f'eps^1 mode: coefficients stable (N vs N+4) through x^{T1};',
          'orders (b_r, b_t, b_z, xi):', [next(i + 1 for i, t in enumerate(modes[0][c]) if t != 0) for c in ('br', 'bt', 'bz', 'xi')])
    c1 = modes[0]
    S = {c: sum(c1[c][i]*x**(i + 1) for i in range(T1)) for c in c1}     # trusted part, orders 1..T1
    r = 1 + x
    rinv = sp.series(1/r, x, 0, T1 + 3).removeO()
    f = [trunc(sp.diff(lam, x)*S['xi']*S[c], T1) for c in ('br', 'bt', 'bz')]
    g = trunc(S['br']*sp.diff(S['xi'], x) + I*m1*rinv*S['bt']*S['xi'] + I*kz1*S['bz']*S['xi'], T1 - 1)
    lowf = min(i for i in range(T1 + 1) if any(sp.expand(e).coeff(x, i) != 0 for e in f + [g]))
    print(f'eps^2 harmonic-2 forcing starts at x^{lowf} (trusted through x^{T1 - 1})')
    # harmonic 2: impose equations through order E2 - 1 <= T1 - 2 (forcing at order n enters equations of order <= n+1)
    Bt, Bz = series_bg(Bt0, Bz0, lam, N + 4)
    Bt, Bz = trunc(Bt, N + 3), trunc(Bz, N + 3)
    E2 = T1 - 2
    N2 = E2 + 2
    cs, s, syms = unknowns('h2', N2)
    eqs = equations(2*m1, 2*kz1, Bt, Bz, lam, s, f, g, E2)
    sol = sp.linsolve(eqs, syms[::-1])
    ok = sol != sp.S.EmptySet
    print(f'eps^2 harmonic-2 system (equations x^0..x^{E2 - 1}, unknowns to x^{N2}): consistent = {ok}')
    if not ok:
        # locate the first inconsistent order: impose equations through order e only
        for e in range(1, E2 + 1):
            eqs_e = equations(2*m1, 2*kz1, Bt, Bz, lam, s, f, g, e)
            if sp.linsolve(eqs_e, syms[::-1]) == sp.S.EmptySet:
                print(f'  first inconsistency when equations through x^{e - 1} are imposed')
                break
    print('FINAL:', 'consistent' if ok else 'obstructed')

if __name__ == '__main__':
    main()
