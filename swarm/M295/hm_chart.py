"""M295: the harmonic-morphism vacuum fields with polynomial data have finite-harmonic line-time charts.

t(x) is defined by  zeta - t^2 conj(zeta) + 2 t z = t h(t),  zeta = x + i y  (Jacobi's implicit form with the null
vector (1 - t^2, i(1 + t^2), 2t)); Phi = arg t is harmonic and B = grad Phi.  With t = r e^{i tau}, the field
lines are
    zeta = t (u + i eta),   z = (Re h - (1 - r^2) u)/2,   eta = Im h/(1 + r^2),
    u_tau = [4 r^2 Im h/(1 + r^2) + (1 - r^2) (Re h)_tau]/(1 + r^2)^2,   u = u0 + (zero-mean primitive),
with line labels (r, u0) and line time tau.  For h a polynomial of degree d with h(0) real, X is a trigonometric
polynomial in tau of degree d + 1.  Checked here exactly, for h = h0 + h1 t (K = 2) and
h = h0 + h1 t + (a2 + i b2) t^2 (K = 3), with w = e^{i tau} as a symbol (all quantities are Laurent polynomials in w
with coefficients rational in r):
  (a) the implicit equation holds on the chart;
  (b) X_r.X_tau = 0, X_u0.X_tau = 0 (so B^flat = d tau, beta = 0);
  (c) det(X_r, X_u0, X_tau) = mu(r, u0) |X_tau|^2 with mu independent of tau;
  (d) the harmonics of |X_tau|^2 (their common zeros are the type-(R) lines).
Exit status 0 iff every identity holds.
"""
import sys
import sympy as sp

r, u0, w = sp.symbols("r u0 w", positive=True)
h0, h1, a2, b2 = sp.symbols("h0 h1 a2 b2", real=True)
I = sp.I
ok = True


def check(name, cond):
    global ok
    print(("PASS  " if cond else "FAIL  ") + name, flush=True)
    ok = ok and bool(cond)


def zero(e):
    return sp.cancel(sp.together(sp.expand(e))) == 0


def dtau(e):
    return sp.expand(I * w * sp.diff(e, w))


def lcoef(e, k, shift=12):
    num, den = sp.fraction(sp.cancel(sp.together(e * w**shift)))
    assert not den.has(w), den
    return sp.factor(sp.Poly(sp.expand(num), w).coeff_monomial(w ** (shift + k)) / den)


def primitive(e):
    """zero-mean primitive in tau of a Laurent polynomial in w without constant term"""
    out = 0
    for k in range(-8, 9):
        if k == 0:
            assert lcoef(e, 0) == 0, "nonzero mean"
            continue
        out += lcoef(e, k) / (I * k) * w**k
    return out


def chart(coeffs):
    """coeffs: list of (h_k, conj h_k) for k = 0..d"""
    h = sum(c * r**k * w**k for k, (c, cb) in enumerate(coeffs))
    hb = sum(cb * r**k * w ** (-k) for k, (c, cb) in enumerate(coeffs))
    hre, him = (h + hb) / 2, (h - hb) / (2 * I)
    eta = him / (1 + r**2)
    up = (4 * r**2 * him / (1 + r**2) + (1 - r**2) * dtau(hre)) / (1 + r**2) ** 2
    u = u0 + primitive(up)
    zeta = r * w * (u + I * eta)
    zetab = r / w * (u - I * eta)
    z = (hre - (1 - r**2) * u) / 2
    return h, zeta, zetab, z


def dotp(A, B):
    # A = (zeta_a, zetab_a, z_a): real dot product  Re(zeta_a conj(zeta_b)) + z_a z_b
    return (A[0] * B[1] + A[1] * B[0]) / 2 + A[2] * B[2]


for label, coeffs, K in (
        ("h = h0 + h1 t", [(h0, h0), (h1, h1)], 2),
        ("h = h0 + h1 t + (a2 + i b2) t^2", [(h0, h0), (h1, h1), (a2 + I * b2, a2 - I * b2)], 3)):
    h, zeta, zetab, z = chart(coeffs)
    t = r * w
    check(f"{label}: implicit equation zeta - t^2 conj(zeta) + 2 t z = t h on the chart",
          zero(zeta - t**2 * zetab + 2 * t * z - t * h))
    X = (zeta, zetab, z)
    Xr = tuple(sp.diff(c, r) for c in X)
    Xu = tuple(sp.diff(c, u0) for c in X)
    Xt = tuple(dtau(c) for c in X)
    P = sp.cancel(sp.together(dotp(Xt, Xt)))
    check(f"{label}: X_r.X_tau = 0 and X_u0.X_tau = 0", zero(dotp(Xr, Xt)) and zero(dotp(Xu, Xt)))

    def xyz(A):
        return [(A[0] + A[1]) / 2, (A[0] - A[1]) / (2 * I), A[2]]

    J = sp.cancel(sp.together(sp.Matrix([xyz(Xr), xyz(Xu), xyz(Xt)]).det()))
    mu = sp.cancel(sp.together(J / P))
    check(f"{label}: det(X_r, X_u0, X_tau)/|X_tau|^2 = mu is independent of tau; mu = {sp.factor(mu)}", not mu.has(w))
    check(f"{label}: X has harmonics <= {K}",
          all(lcoef(c, k) == 0 for c in X for k in (K + 1, K + 2, -K - 1, -K - 2)) and any(lcoef(c, K) != 0 for c in X))
    print(f"   harmonics n = 1..{2 * K} of |X_tau|^2 (coefficient of e^(i n tau)):", flush=True)
    hs = []
    for n in range(1, 2 * K + 1):
        c = lcoef(P, n)
        hs.append(c)
        print(f"     n = {n}: {c}", flush=True)
    print(f"   mean of |X_tau|^2: {lcoef(P, 0)}", flush=True)
    if K == 2:
        nz = [sp.numer(sp.together(c)) for c in hs if c != 0]
        parts = []
        for e in nz:
            parts += [sp.re(sp.expand(e)), sp.im(sp.expand(e))]
        parts = [q for q in parts if q != 0]
        G = sp.groebner(parts, u0, r, h1, h0, order="lex") if parts else None
        print(f"   Groebner basis of the conditions for a type-(R) line (variables u0, r, h1, h0): {G.exprs if G else 'none'}")

print("ALL OK" if ok else "SOME CHECK FAILED")
sys.exit(0 if ok else 1)
