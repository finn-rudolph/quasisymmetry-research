"""M295: exact checks for Lemma KK and Theorem K2 (two line-time harmonics) of result.md.

Chart X = sum_{|k|<=K} c_k(y) e^{i k tau}, c_{-k} = conj(c_k); class K:
    Q_i := X_i.X_tau = beta_i P,   P := X_tau.X_tau,   J := det(X_1, X_2, X_tau) = mu P.
(1) Harmonics of P and Q_i for K = 2 with generic complex vectors (the formulas quoted in the proof), and the
    top harmonic identity of Lemma KK for K = 1, 2, 3.
(2) Two null vectors of C^3 that are orthogonal are proportional (used for "an (R) line with K = 2 is a circle").
(3) The jet computation on an (R) curve C for K = 2: with c_2 = 0 on C, c_1 = (R/2)(u - i v),
    X_s = l e3 + 2 Re((alpha_s c_1 + gamma_s e3) e^{i tau}),
    X_n = b0 + 2 Re((alpha c_1 + gamma e3) e^{i tau}) + 2 Re(nu c_1 e^{2 i tau}):
    harmonics of X_n.X_tau and of J.
(4) The planar conformal family X = (Re g, Im g, z), g = r e^{i tau} + eps r^2 e^{2 i tau}, is a class-K chart
    with two harmonics (so the finite-harmonic class is not empty for K = 2; it is planar).
(5) A closed curve of constant speed with three harmonics that is not a circle.
(6) For K >= 2 and null top coefficient: the harmonic 3K-1 of the volume equation reduces, modulo the harmonic
    2K-1 of the tangential equations, to p (a + iK beta) ^ b = 0.
Exit status 0 iff every check passes.
"""
import sys
import sympy as sp

ok = True


def check(name, cond):
    global ok
    print(("PASS  " if cond else "FAIL  ") + name)
    ok = ok and bool(cond)


t = sp.symbols("t")  # t = e^{i tau}
I = sp.I


def cvec(n):
    return sp.Matrix(sp.symbols(f"{n}_1:4"))


def laurent_coeff(expr, k):
    """coefficient of t^k in a Laurent polynomial in t"""
    e = sp.expand(expr * t**12)
    return sp.expand(sp.Poly(e, t).coeff_monomial(t ** (12 + k)))


def dot(a, b):
    return (a.T * b)[0]


# ---------------------------------------------------------------- (1)
# independent symbols for c_k and conj(c_k), and for their derivatives d c_k, d conj(c_k)
def chart(K):
    c = {0: cvec("c0")}
    d = {0: cvec("dc0")}
    for k in range(1, K + 1):
        c[k], c[-k] = cvec(f"c{k}"), cvec(f"cb{k}")
        d[k], d[-k] = cvec(f"dc{k}"), cvec(f"dcb{k}")
    X_tau = sum((I * k * c[k] * t**k for k in c), sp.zeros(3, 1))
    X_i = sum((d[k] * t**k for k in d), sp.zeros(3, 1))
    return c, d, X_tau, X_i


beta = sp.symbols("beta")
for K in (1, 2, 3):
    c, d, Xt, Xi = chart(K)
    P = sp.expand(dot(Xt, Xt))
    Q = sp.expand(dot(Xi, Xt))
    q = dot(c[K], c[K])
    dq = 2 * dot(d[K], c[K])
    top = laurent_coeff(Q - beta * P, 2 * K)
    check(f"KK, K = {K}: harmonic 2K of Q - beta P is (iK/2)(dq - 2iK beta q)",
          sp.expand(top - (I * K / 2) * (dq - 2 * I * K * beta * q)) == 0)

c, d, Xt, Xi = chart(2)
P = sp.expand(dot(Xt, Xt))
Q = sp.expand(dot(Xi, Xt))
check("K = 2: P harmonics 4,3,2,1,0 are -4 c2.c2, -4 c2.c1, -c1.c1, 4 c2.cb1, 2 c1.cb1 + 8 c2.cb2",
      all(sp.expand(laurent_coeff(P, k) - v) == 0 for k, v in (
          (4, -4 * dot(c[2], c[2])), (3, -4 * dot(c[2], c[1])), (2, -dot(c[1], c[1])),
          (1, 4 * dot(c[2], c[-1])), (0, 2 * dot(c[1], c[-1]) + 8 * dot(c[2], c[-2])))))
check("K = 2: Q harmonics 3,2,1 are i(dc2.c1 + 2 dc1.c2), i(dc1.c1 + 2 dc0.c2), i(-dc2.cb1 + dc0.c1 + 2 dcb1.c2)",
      all(sp.expand(laurent_coeff(Q, k) - v) == 0 for k, v in (
          (3, I * (dot(d[2], c[1]) + 2 * dot(d[1], c[2]))),
          (2, I * (dot(d[1], c[1]) + 2 * dot(d[0], c[2]))),
          (1, I * (-dot(d[2], c[-1]) + dot(d[0], c[1]) + 2 * dot(d[-1], c[2]))))))

# ---------------------------------------------------------------- (2)
# a null vector can be rotated and scaled to n = (1, -i, 0); v.n = 0 means v = (v1, -i v1, v3); v.v = v3^2
v1, v3 = sp.symbols("v1 v3")
n0 = sp.Matrix([1, -I, 0])
v = sp.Matrix([v1, -I * v1, v3])
check("null vectors: v.n = 0 for v = (v1, -i v1, v3) and v.v = v3^2, so v null and orthogonal to n is v1 n",
      sp.expand(dot(v, n0)) == 0 and sp.expand(dot(v, v) - v3**2) == 0)

# ---------------------------------------------------------------- (3)
R, l, b3, mu = sp.symbols("R l b3 mu", real=True)
als, gas, al, ga, nu, B0 = sp.symbols("alpha_s gamma_s alpha gamma nu B0")  # complex
alsb, gasb, alb, gab, nub, B0b = sp.symbols("alpha_sb gamma_sb alphab gammab nub B0b")  # their conjugates
u = sp.Matrix([1, 0, 0])
vv = sp.Matrix([0, 1, 0])
e3 = sp.Matrix([0, 0, 1])
c1 = R / 2 * (u - I * vv)
c1b = R / 2 * (u + I * vv)


def re2(w, wb, k):  # 2 Re(w e^{i k tau}) with conj(w) = wb
    return w * t**k + wb * t ** (-k)


Xtau = I * c1 * t - I * c1b / t
Xs = l * e3 + re2(als * c1 + gas * e3, alsb * c1b + gasb * e3, 1)
b0 = sp.Matrix([(B0 + B0b) / 2, (B0 - B0b) / (2 * I), b3])  # in-plane part B0 = b0.u + i b0.v
Xn = b0 + re2(al * c1 + ga * e3, alb * c1b + gab * e3, 1) + re2(nu * c1, nub * c1b, 2)
check("K2: P = R^2 on C", sp.expand(dot(Xtau, Xtau) - R**2) == 0)
Qs = sp.expand(dot(Xs, Xtau))
check("K2: X_s.X_tau has no harmonics on C (centre moves along e3)", all(laurent_coeff(Qs, k) == 0 for k in (1, 2, 3)))
Qn = sp.expand(dot(Xn, Xtau))
check("K2: X_n.X_tau has harmonic 1 equal to (i R/2)(conj(B0) - R nu), harmonics 2 and 3 zero",
      sp.expand(laurent_coeff(Qn, 1) - I * R / 2 * (B0b - R * nu)) == 0
      and laurent_coeff(Qn, 2) == 0 and laurent_coeff(Qn, 3) == 0)
sub = {nu: B0b / R, nub: B0 / R}
J = sp.expand(sp.Matrix.hstack(Xs, Xn, Xtau).det().subs(sub))
check("K2: harmonics 3 and 4 of J vanish on C", laurent_coeff(J, 3) == 0 and laurent_coeff(J, 4) == 0)
check("K2: harmonic 2 of J is R gamma_s conj(B0)", sp.expand(laurent_coeff(J, 2) - R * gas * B0b) == 0)
check("K2: harmonic 1 of J is R (l conj(B0) + R Re(alpha) gamma_s - R Re(alpha_s) gamma)",
      sp.expand(laurent_coeff(J, 1) - R * (l * B0b + R * (al + alb) / 2 * gas - R * (als + alsb) / 2 * ga)) == 0)
check("K2: mean of J is R (l R Re(alpha) + 2 Re(gamma_s B0) - R Re(alpha_s) b3)",
      sp.expand(laurent_coeff(J, 0) - R * (l * R * (al + alb) / 2 + gas * B0 + gasb * B0b
                                           - R * (als + alsb) / 2 * b3)) == 0)
# case B0 = 0: (A) Re(alpha) gamma_s = Re(alpha_s) gamma, (B) mu = l Re(alpha) - b3 Re(alpha_s), (C) l gamma = b3 gamma_s
rea, reas = sp.symbols("Re_alpha Re_alpha_s", real=True)
A_ = rea * gas - reas * ga
check("K2: with (C) l gamma = b3 gamma_s:  l (A) = gamma_s (l Re alpha - b3 Re alpha_s) = gamma_s mu",
      sp.simplify((l * A_).subs(ga, b3 * gas / l) - gas * (l * rea - b3 * reas)) == 0)

# ---------------------------------------------------------------- (4)
r, z, tau, eps = sp.symbols("r z tau epsilon", real=True)
g = r * sp.exp(I * tau) + eps * r**2 * sp.exp(2 * I * tau)
X = sp.Matrix([sp.re(sp.expand_complex(g)), sp.im(sp.expand_complex(g)), z])
Xr, Xz, Xta = X.diff(r), X.diff(z), X.diff(tau)
Pp = sp.simplify(dot(Xta, Xta))
check("planar K = 2 family: X_r.X_tau = 0 and X_z.X_tau = 0 (beta = 0)",
      sp.simplify(dot(Xr, Xta)) == 0 and sp.simplify(dot(Xz, Xta)) == 0)
Jp = sp.simplify(sp.Matrix.hstack(Xr, Xz, Xta).det())
check("planar K = 2 family: det(X_r, X_z, X_tau) = -P / r  (mu = -1/r)", sp.simplify(Jp + Pp / r) == 0)
check("planar K = 2 family: P = r^2 |1 + 2 eps r e^{i tau}|^2 is not constant on any line with eps r != 0",
      sp.simplify(Pp - r**2 * (1 + 4 * eps * r * sp.cos(tau) + 4 * eps**2 * r**2)) == 0)

# ---------------------------------------------------------------- (5)
V = sp.Matrix([sp.cos(tau) * sp.cos(2 * tau), sp.cos(tau) * sp.sin(2 * tau), sp.sin(tau)])
Xc = sp.Matrix([sp.sin(3 * tau) / 6 + sp.sin(tau) / 2, -sp.cos(3 * tau) / 6 - sp.cos(tau) / 2, -sp.cos(tau)])
check("K = 3 curve: X_tau = (cos t cos 2t, cos t sin 2t, sin t) has unit length",
      sp.simplify(Xc.diff(tau) - V) == sp.zeros(3, 1) and sp.simplify(dot(V, V) - 1) == 0)

# ---------------------------------------------------------------- (6)
# K >= 2, null top coefficient c_K = f n(s), n(s) = (1 - s^2, i(1 + s^2), 2s), m = n'/2 (unit, m.n = 0, n x m = i n).
# d_i c_K = a_i c_K + b_i m with a_i = f_i/f, b_i = 2 f s_i.   p = c_K.c_{K-1}.
# E_i = harmonic 2K-1 of (Q_i - beta_i P)/i = (K-1) d_i c_K.c_{K-1} + K c_K.d_i c_{K-1} - 2iK(K-1) beta_i p
# V   = harmonic 3K-1 of J/i = (K-1) det(d_1 c_K, d_2 c_K, c_{K-1}) + K det(d_1 c_K, d_2 c_{K-1}, c_K)
#                              + K det(d_1 c_{K-1}, d_2 c_K, c_K)
# Claim: V = i (K-1) p [2 (a_1 b_2 - a_2 b_1) + 2iK (b_1 beta_2 - b_2 beta_1)] + i (b_1 E_2 - b_2 E_1).
f, f1, f2, s0, s1, s2, be1, be2 = sp.symbols("f f1 f2 s0 s1 s2 beta1 beta2")
nvec = sp.Matrix([1 - s0**2, I * (1 + s0**2), 2 * s0])
nprime = nvec.diff(s0)
check("null direction: n.n = 0, n.n' = 0, n'.n' = 4, n x n' = 2 i n",
      sp.expand(dot(nvec, nvec)) == 0 and sp.expand(dot(nvec, nprime)) == 0 and sp.expand(dot(nprime, nprime) - 4) == 0
      and (nvec.cross(nprime) - 2 * I * nvec).expand() == sp.zeros(3, 1))
cK = f * nvec
dK = [f1 * nvec + f * nprime * s1, f2 * nvec + f * nprime * s2]
cm, dm1, dm2 = cvec("cm"), cvec("dm1"), cvec("dm2")
pp = dot(cK, cm)
a_ = [f1 / f, f2 / f]
b_ = [2 * f * s1, 2 * f * s2]
for K in (2, 3, 4):
    E = [(K - 1) * dot(dK[0], cm) + K * dot(cK, dm1) - 2 * I * K * (K - 1) * be1 * pp,
         (K - 1) * dot(dK[1], cm) + K * dot(cK, dm2) - 2 * I * K * (K - 1) * be2 * pp]
    V = ((K - 1) * sp.Matrix.hstack(dK[0], dK[1], cm).det() + K * sp.Matrix.hstack(dK[0], dm2, cK).det()
         + K * sp.Matrix.hstack(dm1, dK[1], cK).det())
    rhs = (I * (K - 1) * pp * (2 * (a_[0] * b_[1] - a_[1] * b_[0]) + 2 * I * K * (b_[0] * be2 - b_[1] * be1))
           + I * (b_[0] * E[1] - b_[1] * E[0]))
    check(f"K = {K}: harmonic 3K-1 of J is i(K-1) p [2 a^b + 2iK b^beta] modulo harmonic 2K-1 of the tangential equations",
          sp.simplify(sp.expand(V - rhs)) == 0)

print("ALL OK" if ok else "SOME CHECK FAILED")
sys.exit(0 if ok else 1)
