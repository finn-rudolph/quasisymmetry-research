"""Referee check (M290, Theorem B1 step 6): leading r-coefficient of the first-order response
G = 2 B0 (B0 . B1) + B1(F0) on the Lundquist background B0 = (0, J1(r), J0(r)), lam = 1, F0 = |B0|^2.

Independent construction: the CK mode is B = curl A + curl curl A with A = psi z_hat, psi = J_m(gam r) e^{i(m th + k z)},
from my own cylindrical curl; Bessel functions as truncated power series (exact rationals, gam symbolic with
gam^2 = 1 - k^2).  Checks curl B = B to the truncation order, then compares the lowest coefficient of G e^{-i chi}
with the lane's formula c r^m (1+k) [2k^2 + 2(m-1)k + m(m-1)/2], c = (gam/2)^m/m!.
Also the gamma = 0 modes N_j and M_n (exact polynomials).
"""
import sympy as sp

r, th, z = sp.symbols('r theta z', positive=True)
k = sp.symbols('k')
gam = sp.sqrt(1 - k ** 2)      # substituted from the start (lam = 1)
NT = 12                     # truncation: terms up to r^(m + 2 NT)


def J(m, x, nt=NT):
    return sum((-1) ** j * (x / 2) ** (2 * j + m) / (sp.factorial(j) * sp.factorial(j + m)) for j in range(nt))


def curl(B):
    Br, Bt, Bz = B
    return [sp.diff(Bz, th) / r - sp.diff(Bt, z), sp.diff(Br, z) - sp.diff(Bz, r), (sp.diff(r * Bt, r) - sp.diff(Br, th)) / r]


def apply(B, f):
    return B[0] * sp.diff(f, r) + B[1] * sp.diff(f, th) / r + B[2] * sp.diff(f, z)


B0 = [0, J(1, r), J(0, r)]
F0 = sp.expand(B0[1] ** 2 + B0[2] ** 2)


def G_of(B1):
    return 2 * apply(B0, sum(B0[i] * B1[i] for i in range(3))) + apply(B1, F0)


def lowest(expr_r, maxpow):
    """Lowest power of r and its coefficient in a polynomial / Laurent polynomial in r (truncated)."""
    e = sp.expand(expr_r)
    for p in range(-2, maxpow):
        c = sp.simplify(e.coeff(r, p))
        if c != 0:
            return p, c
    return None, 0


print('== CK modes (m, k), gamma != 0')
for m in range(0, 6):
    chi = m * th + k * z
    psi = J(m, gam * r) * sp.exp(sp.I * chi)
    A = [0, 0, psi]
    cA = curl(A)
    B = [sp.expand(cA[i] + curl(cA)[i]) for i in range(3)]
    # curl curl (psi z) uses Delta psi = -(gam^2 + k^2) psi only up to truncation; impose gam^2 = 1 - k^2
    sub = lambda e: sp.expand(e)
    res = [sub((curl(B)[i] - B[i]) * sp.exp(-sp.I * chi)) for i in range(3)]
    lowres = min((lowest(rr, m + 2 * NT)[0] or 999) for rr in res)
    G = sub(sp.expand(G_of(B) * sp.exp(-sp.I * chi)))
    p, c = lowest(G, m + 6)
    formula = (gam / 2) ** m / sp.factorial(m) * (1 + k) * (2 * k ** 2 + 2 * (m - 1) * k + sp.Rational(m * (m - 1), 2))
    ratio = sp.simplify(c / formula)
    print('  m=%d | curl B - B: lowest nonzero power r^%s (truncation) | lowest power of G: r^%s | G coefficient / formula = %s'
          % (m, lowres, p, ratio), flush=True)

print('== CK (1, 0): G identically 0 to the truncation order?')
psi = J(1, r) * sp.exp(sp.I * th)
cA = curl([0, 0, psi])
B = [sp.expand(cA[i] + curl(cA)[i]) for i in range(3)]
G = sp.expand(G_of(B) * sp.exp(-sp.I * th))
print('  lowest nonzero power of G:', lowest(G, 2 * NT - 2))

print('== gamma = 0 modes (k = lam = 1), exact polynomials')
for j in range(0, 5):
    chi = (j + 1) * th + z
    Nj = [r ** j * sp.exp(sp.I * chi), sp.I * r ** j * sp.exp(sp.I * chi), 0]
    res = [sp.simplify(curl(Nj)[i] - Nj[i]) for i in range(3)]
    G = sp.expand(G_of(Nj) * sp.exp(-sp.I * chi))
    p, c = lowest(G, j + 6)
    print('  N_%d | curl - B = %s | G ~ %s r^%s   (lane: -(j+4)/2 r^(j+1) = %s)' % (j, res, c, p, sp.Rational(-(j + 4), 2)))
for n in range(0, 5):
    S = sp.exp(sp.I * (-n * th + z))
    am = -sp.I * n * r ** (n - 1) if n >= 1 else 0
    ap = -sp.I * r ** (n + 1) / (n + 1)
    Br = (am + ap) / 2 * S
    Bt = (am - ap) / (2 * sp.I) * S
    Mn = [sp.expand(Br), sp.expand(Bt), r ** n * S]
    res = [sp.simplify(curl(Mn)[i] - Mn[i]) for i in range(3)]
    G = sp.expand(G_of(Mn) / S)
    p, c = lowest(G, n + 6)
    print('  M_%d | curl - B = %s | G ~ (%s) r^%s | bracket at k = -1: (n^2 - 5n + 8)/2 = %s | ratio %s' % (
        n, res, c, p, sp.Rational(n * n - 5 * n + 8, 2), sp.simplify(c / sp.Rational(n * n - 5 * n + 8, 2))), flush=True)
