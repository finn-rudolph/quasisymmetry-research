"""Referee's check of M311 Lemma A (A2), (A4) and the profile identity (4.1) in a curved model, exact over Q.

Two force-free cylinders (z-period 2 pi, x = r - 1) with the same B on S = {r = 1} and lambda profiles differing at
order k-1:  Lambda~(x) = Lambda(x) - mu x^(k-1).  Their tori coincide (X~ = c), so (4.1) predicts that the profile
identity fails by exactly
    chi~(c) - G(psi~(c)) = - c^(k+1) psi1 mu qbar / (k (k+1)) + O(c^(k+2)),
with psi1 = Bz0, qbar = J0 |B|^2/(psi1^2 |grad x|^2) = (Bt0^2 + Bz0^2)/Bz0^2, and G defined by chi = G(psi) for B.
Fluxes: psi(c) = int_0^c r Bz dx (toroidal, through z = const), chi(c) = int_0^c Bt dx (poloidal)."""
import sympy as sp
x, c, s = sp.symbols('x c s')
N = 9

def bg(Bt0, Bz0, lam):
    L = sp.Poly(sp.expand(lam), x).all_coeffs()[::-1] + [0]*(N + 4)
    Bt, Bz = [Bt0], [Bz0]
    for n in range(N + 2):
        lb = lambda k: sum(L[j]*Bz[k-j] for j in range(k+1)) if k >= 0 else 0
        Bt.append(sp.expand((lb(n) + lb(n-1) - Bt[n] - n*Bt[n])/(n + 1)))
        Bz.append(sp.expand(-sum(L[j]*Bt[n-j] for j in range(n+1))/(n + 1)))
    return sum(v*x**i for i, v in enumerate(Bt)), sum(v*x**i for i, v in enumerate(Bz))

def fluxes(Bt, Bz):
    psi = sp.integrate(sp.expand((1 + x)*Bz), (x, 0, c))
    chi = sp.integrate(sp.expand(Bt), (x, 0, c))
    return sp.expand(psi), sp.expand(chi)

def series_inverse(f, M):
    """inverse of f(c) = f1 c + ... as a series in s to order M"""
    g = s/f.coeff(c, 1)
    for _ in range(M):
        g = sp.expand(g - (sp.series(f.subs(c, g), s, 0, M + 1).removeO() - s)/f.coeff(c, 1))
        g = sp.series(g, s, 0, M + 1).removeO()
    return sp.expand(g)

for (Bt0, Bz0, lam0, lam1) in [(sp.Rational(1, 2), 1, sp.Rational(4, 5), sp.Rational(-48, 125)),
                               (sp.Rational(1, 3), 1, sp.Rational(1, 2), sp.Rational(2, 7))]:
    lam = lam0 + lam1*x
    Bt, Bz = bg(Bt0, Bz0, lam)
    psi, chi = fluxes(Bt, Bz)
    cinv = series_inverse(sp.series(psi, c, 0, N).removeO(), N - 1)
    G = sp.expand(sp.series(chi.subs(c, cinv), s, 0, N).removeO())
    qbar = (Bt0**2 + Bz0**2)/Bz0**2
    for k in (1, 2, 3):
        for mu in (sp.Rational(1, 10), sp.Rational(-3, 7)):
            Btt, Bzt = bg(Bt0, Bz0, lam - mu*x**(k - 1))
            psit, chit = fluxes(Btt, Bzt)
            Delta = sp.expand(sp.series(chit - G.subs(s, psit), c, 0, k + 3).removeO())
            lowest = min(i for i in range(k + 3) if Delta.coeff(c, i) != 0)
            pred = -Bz0*mu*qbar/(k*(k + 1))
            print(f'Bt0={Bt0} lam0={lam0} lam1={lam1} k={k} mu={mu}: lowest order of chi~ - G(psi~) = c^{lowest}, '
                  f'coefficient {Delta.coeff(c, lowest)}, predicted c^{k+1} coefficient {pred}: '
                  f'{lowest == k + 1 and sp.simplify(Delta.coeff(c, lowest) - pred) == 0}')
