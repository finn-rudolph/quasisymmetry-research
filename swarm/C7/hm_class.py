"""Vacuum fields from harmonic morphisms (inhomogeneous Weierstrass representation, Baird-Wood; Lopez
arXiv:2610.29921 is F = log zeta, g = 2 z^2 + 2i z^3):
    zeta(x) defined by  N(zeta).x = g(zeta),  N = (1 - zeta^2, i(1 + zeta^2), 2 zeta),   chi = Im F(zeta),  B = grad chi.
Checks (mpmath, 40 digits) of the formulas used in harmonic_morphism_class.md:
  (1) x = Re(g conj N)/(1+|zeta|^2)^2 + t n(zeta) solves N.x = g;   D = dG/dzeta = E + 2t,
      E = g' - 2 conj(zeta) g/(1+|zeta|^2);   |B|^2 = |F'|^2 (1+|zeta|^2)^2/|D|^2;
  (2) F = log zeta, zeta = sqrt(lam) e^{i phi}: the curve t = beta - kappa(lam, phi),
      kappa = 2 lam/(1+lam)^2 Re sum_{j != 1} c_j zeta^{j-1}/(j-1), is a field line with chi = phi:
      dx/dphi = B/|B|^2;
  (3) along it 1/|B|^2 = lam ((2 beta + A)^2 + c^2)/(1+lam)^2, A = Re E - 2 kappa, c = Im E, and the Fourier
      coefficient of A is  A_n = [c_{n+1} lam^{n/2} p_n - conj(c_{1-n}) lam^{-n/2} p_{-n}]/(2 n (1+lam)^2),
      p_m = m(m+1) + (2m^2-4) lam + m(m-1) lam^2.
Then (sympy, exact): 4 lam |A_n|^2/(1+lam)^2 = const forces c_{n+1} = c_{1-n} = 0 (|n| >= 2), c_2 = -conj(c_0).
Run: swarm/sw run C7 swarm/C7/hm_class.py
"""
import mpmath as mp
import sympy as sp

mp.mp.dps = 40
J = range(-2, 6)                                     # Laurent exponents of g


def setup(seed):
    import random
    rnd = random.Random(seed)
    c = {j: mp.mpc(rnd.uniform(-1, 1), rnd.uniform(-1, 1)) for j in J}
    c[1] = mp.mpf(rnd.uniform(-1, 1))                # c_1 real: no secular term in kappa
    return c


def geom(zeta):
    N = [1 - zeta**2, 1j * (1 + zeta**2), 2 * zeta]
    L = 1 + abs(zeta) ** 2
    n = [2 * zeta.real / L, 2 * zeta.imag / L, (abs(zeta) ** 2 - 1) / L]
    return N, n, L


def X(c, lam, beta, phi):
    zeta = mp.sqrt(lam) * mp.expjpi(phi / mp.pi)
    N, n, L = geom(zeta)
    g = sum(c[j] * zeta**j for j in J)
    kappa = 2 * lam / L**2 * sum((c[j] * zeta ** (j - 1) / (j - 1)).real for j in J if j != 1)
    t = beta - kappa
    return [(g * mp.conj(N[i])).real / L**2 + t * n[i] for i in range(3)], zeta, t


def check(seed):
    c = setup(seed)
    lam, beta, phi = mp.mpf("0.37") + seed / mp.mpf(10), mp.mpf("0.21") - seed / mp.mpf(7), mp.mpf("1.1") * (seed + 1)
    x, zeta, t = X(c, lam, beta, phi)
    N, n, L = geom(zeta)
    g = sum(c[j] * zeta**j for j in J)
    gp = sum(j * c[j] * zeta ** (j - 1) for j in J)
    r1 = abs(sum(N[i] * x[i] for i in range(3)) - g)
    Np = [-2 * zeta, 2j * zeta, 2]
    D = gp - sum(Np[i] * x[i] for i in range(3))
    E = gp - 2 * mp.conj(zeta) * g / L
    r2 = abs(D - (E + 2 * t))
    B = [(N[i] / (zeta * D)).imag for i in range(3)]
    B2 = sum(b * b for b in B)
    r3 = abs(B2 - L**2 / (lam * abs(D) ** 2))
    dx = [mp.diff(lambda p, i=i: X(c, lam, beta, p)[0][i], phi) for i in range(3)]
    r4 = max(abs(dx[i] - B[i] / B2) for i in range(3))
    kappa = beta - t
    A, cc = E.real - 2 * kappa, E.imag
    r5 = abs(1 / B2 - lam * ((2 * beta + A) ** 2 + cc**2) / L**2)
    # Fourier coefficients of A(phi) at fixed lam against the closed form
    M = 64
    vals = []
    for kk in range(M):
        ph = 2 * mp.pi * kk / M
        xx, zz, tt = X(c, lam, beta, ph)
        gg = sum(c[j] * zz**j for j in J)
        gpp = sum(j * c[j] * zz ** (j - 1) for j in J)
        vals.append((gpp - 2 * mp.conj(zz) * gg / L).real - 2 * (beta - tt))
    r6 = 0
    pm = lambda m: m * (m + 1) + (2 * m * m - 4) * lam + m * (m - 1) * lam**2
    for nn in (1, 2, 3, 4):
        An = sum(vals[kk] * mp.expjpi(-2 * mp.mpf(nn) * kk / M) for kk in range(M)) / M
        formula = (c.get(nn + 1, 0) * lam ** (mp.mpf(nn) / 2) * pm(nn) - mp.conj(c.get(1 - nn, 0)) * lam ** (-mp.mpf(nn) / 2) * pm(-nn)) \
            / (2 * nn * L**2)
        r6 = max(r6, abs(An - formula))
    return [r1, r2, r3, r4, r5, r6]


def exact_part():
    lam = sp.symbols("lambda", positive=True)
    K = sp.symbols("K", real=True)
    ok = True
    for n in range(1, 7):
        a1, a2, b1, b2 = sp.symbols("a1 a2 b1 b2", real=True)       # c_{n+1} = a1 + i a2, c_{1-n} = b1 + i b2
        pm = lambda m: m * (m + 1) + (2 * m * m - 4) * lam + m * (m - 1) * lam**2
        # |c_{n+1} lam^n p_n - conj(c_{1-n}) p_{-n}|^2 = K n^2 (1+lam)^6 lam^(n-1)   (after multiplying by lam^n)
        re = a1 * lam**n * pm(n) - b1 * pm(-n)
        im = a2 * lam**n * pm(n) + b2 * pm(-n)
        expr = sp.expand(re**2 + im**2 - K * n**2 * (1 + lam) ** 6 * lam ** (n - 1))
        P = sp.Poly(expr, lam)
        if n == 1:
            good = sp.expand(expr - (4 * lam**2 * (1 - lam) ** 2 * ((a1 + b1) ** 2 + (a2 - b2) ** 2) - K * (1 + lam) ** 6)) == 0
            msg = "expr = 4 lam^2 (1-lam)^2 |c_2 + conj(c_0)|^2 - K (1+lam)^6  =>  K = 0 (lam = 1), c_2 = -conj(c_0)"
        else:
            top, low = P.coeff_monomial(lam ** (2 * n + 4)), P.coeff_monomial(1)
            rest = sp.expand(expr.subs({a1: 0, a2: 0, b1: 0, b2: 0}) + K * n**2 * (1 + lam) ** 6 * lam ** (n - 1))
            good = (sp.expand(top - n**2 * (n - 1) ** 2 * (a1**2 + a2**2)) == 0
                    and sp.expand(low - n**2 * (n - 1) ** 2 * (b1**2 + b2**2)) == 0 and rest == 0)
            msg = "top coeff = n^2(n-1)^2 |c_{n+1}|^2, constant coeff = n^2(n-1)^2 |c_{1-n}|^2, then K = 0"
        ok &= good
        print(f"  n={n}: {msg}  ->", "verified" if good else "FAILED")
    return ok


if __name__ == "__main__":
    worst = [0] * 6
    for seed in range(5):
        res = check(seed)
        worst = [max(a, b) for a, b in zip(worst, res)]
    names = ["N.x=g", "D=E+2t", "|B|^2 formula", "dx/dphi=B/B^2", "1/B^2 along line", "Fourier coeff of A"]
    print("max residuals over 5 random Laurent polynomials g (40 digits):")
    for nm, w in zip(names, worst):
        print(f"  {nm}: {mp.nstr(w, 3)}")
    print("exact: 4 lam |A_n|^2/(1+lam)^2 = const_n has only the translation solution:")
    print("PASS" if exact_part() and max(worst) < mp.mpf(10) ** -30 else "FAIL")
