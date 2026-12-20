"""Referee check of M295 Theorem KC (circle case, any K), independent of circle_general.py.

Formulation (written from (1.1) directly, not from the lane's frame relations):
class-K chart X(s,n,tau) = sum_{|k|<=K} c_k(s,n) e^{ik tau}, c_{-k} = conj(c_k);
  T_s:  X_s . X_tau = beta_s |X_tau|^2,   T_n:  X_n . X_tau = beta_n |X_tau|^2,   V: det(X_s,X_n,X_tau) = mu |X_tau|^2.
C = {n = 0}; every line of C a circle run uniformly: c_k(s,0) = 0 (k >= 2), c_1(s,0) null.
At a base point (s0, 0), after a similarity: c_0 = 0, c_1 = (1,-i,0)/2 (unit circle in the e1,e2 plane).
First s-derivative along C:  d_s c_0 = c0p (real, general), d_s c_1 = alpha c_1 + gamma e3 (nullity), d_s c_k = 0 (k>=2).
Unknowns (real): b_k = d_n c_k, bp_k = d_s d_n c_k (k = 0..K), beta_n, d_s beta_n, d_n beta_s, mu.
Equations, as identities in tau (every harmonic, real and imaginary parts):
  E1 T_s at the point (fixes c0p, beta_s);  E2 T_n at the point;  E3 d_s(T_n) at the point;  E4 V at the point;
  E5 d_n(T_s) at the point;  E6 nullity of c_K at second order in n (Lemma KK): b_K . b_K = 0, imposed as
  b_K . e3 = 0 once E2 is seen to force b_K . c_1 = 0 (then b_K . b_K = (b_K . e3)^2).
E2..E5 are linear homogeneous in the unknowns for given (c0p, alpha, gamma).
Iteration (the lane's U1 argument): on U1 = {gamma != 0} a coefficient b_k that the system forces to vanish at every
point of U1 vanishes on an open arc, so bp_k = 0 there too; impose and repeat.  Conclusion tested: mu = 0 on the
solution space whenever gamma != 0, at random rational points and at special points; and mu free when gamma = 0.
Exact arithmetic over Q.  Usage: kc_linear.py K [npoints]
"""
import os
import random
import sys

import sympy as sp
from sympy.polys.matrices import DomainMatrix

K = int(sys.argv[1]) if len(sys.argv) > 1 else 3
NPTS = int(sys.argv[2]) if len(sys.argv) > 2 else 6
t = sp.symbols("t")
I = sp.I


def cvec(name):
    re = sp.symbols(f"{name}r1:4", real=True)
    im = sp.symbols(f"{name}i1:4", real=True)
    return sp.Matrix([re[j] + I * im[j] for j in range(3)]), list(re) + list(im)


def rvec(name):
    re = sp.symbols(f"{name}1:4", real=True)
    return sp.Matrix(list(re)), list(re)


def conj(M):
    return M.applyfunc(lambda e: sp.expand(e).subs(I, -I))


def dot(u, v):
    return sp.expand((u.T * v)[0])


unk = []
b, bp = {}, {}
b[0], u = rvec("b0_"); unk += u
bp[0], u = rvec("bp0_"); unk += u
for k in range(1, K + 1):
    b[k], u = cvec(f"b{k}_"); unk += u
    bp[k], u = cvec(f"bp{k}_"); unk += u
for k in range(1, K + 1):
    b[-k], bp[-k] = conj(b[k]), conj(bp[k])
bn, bns, bsn, mu = sp.symbols("beta_n dsbeta_n dnbeta_s mu", real=True)
unk += [bn, bns, bsn, mu]

# parameters
ar, ai, gr, gi = sp.symbols("ar ai gr gi", real=True)
c0p, c0pl = rvec("c0p_")
al, ga = ar + I * ai, gr + I * gi
c1 = sp.Matrix([1, -I, 0]) / 2
e3 = sp.Matrix([0, 0, 1])
c1p = al * c1 + ga * e3
Xtau = I * c1 * t - I * conj(c1) / t
Xs = c0p + c1p * t + conj(c1p) / t
Xtaus = I * c1p * t - I * conj(c1p) / t
Xn = sum((b[k] * t**k for k in range(-K, K + 1)), sp.zeros(3, 1))
Xns = sum((bp[k] * t**k for k in range(-K, K + 1)), sp.zeros(3, 1))
Xtaun = sum((I * k * b[k] * t**k for k in range(-K, K + 1)), sp.zeros(3, 1))
N2 = dot(Xtau, Xtau)


def harmonics(e, hmax):
    """real equations: Re and Im of the coefficient of t^m, m = 0..hmax (m < 0 are conjugates)"""
    e = sp.expand(e * t ** (hmax + 2))
    P = sp.Poly(e, t)
    out = []
    for m in range(0, hmax + 1):
        c = sp.expand(P.coeff_monomial(t ** (m + hmax + 2)))
        re = sp.expand((c + c.subs(I, -I)) / 2)
        im = sp.expand((c - c.subs(I, -I)) / (2 * I))
        out += [re, im]
    return [q for q in out if q != 0]


print(f"K = {K}: |X_tau|^2 = {N2}", flush=True)
# E1: T_s at the point -> conditions on c0p and beta_s
bs = sp.symbols("beta_s", real=True)
E1 = harmonics(dot(Xs, Xtau) - bs * N2, 2)
sol1 = sp.solve(E1, c0pl[:2] + [bs], dict=True)
print(f"E1 (T_s at the point) gives {sol1}", flush=True)
assert len(sol1) == 1
s1 = sol1[0]
Xs_ = Xs.subs(s1)
bs_ = s1[bs]
H = K + 3
E2 = harmonics(dot(Xn, Xtau) - bn * N2, H)
E3 = harmonics(dot(Xns, Xtau) + dot(Xn, Xtaus) - bns * N2 - bn * 2 * dot(Xtau, Xtaus), H)
E4 = harmonics(sp.Matrix.hstack(Xs_, Xn, Xtau).det() - mu * N2, H)
E5 = harmonics(dot(Xns, Xtau) + dot(Xs_, Xtaun) - bsn * N2 - bs_ * 2 * dot(Xtau, Xtaun), H)
eqs = E2 + E3 + E4 + E5
A_sym, _ = sp.linear_eq_to_matrix(eqs, unk)
print(f"linear system: {A_sym.shape[0]} real equations, {len(unk)} real unknowns", flush=True)
col = {u: j for j, u in enumerate(unk)}


def functional(expr):
    row = [0] * len(unk)
    e = sp.expand(expr)
    for u in unk:
        row[col[u]] = e.coeff(u)
    return row


def in_rowspace(A, f):
    r0 = A.rank()
    return A.col_join(sp.Matrix([f])).rank() == r0


def rank(A):
    return len(DomainMatrix.from_Matrix(A).to_field().rref()[1])


def forced_zero(A, f):
    """f vanishes on ker A  <=>  f in rowspace(A)"""
    return rank(A.col_join(sp.Matrix([f]))) == rank(A)


# E2 forces b_K . c_1 = 0 ?  (then E6 is b_K . e3 = 0)
fKr = functional(sp.expand((dot(b[K], c1) + dot(b[-K], conj(c1))) / 2))
fKi = functional(sp.expand((dot(b[K], c1) - dot(b[-K], conj(c1))) / (2 * I)))
A2, _ = sp.linear_eq_to_matrix(E2, unk)
A2q = A2.applyfunc(sp.nsimplify)
ok_null = forced_zero(A2q, fKr) and forced_zero(A2q, fKi)
print(f"E2 forces b_K . c_1 = 0 (so b_K . b_K = (b_K . e3)^2): {ok_null}", flush=True)
E6 = [functional(sp.expand((dot(b[K], e3) + dot(b[-K], e3)) / 2)), functional(sp.expand((dot(b[K], e3) - dot(b[-K], e3)) / (2 * I)))]

pars = [ar, ai, gr, gi] + [c0pl[2]]


def comps(vec_k):
    """real functionals for the components of b_k (or bp_k)"""
    rows = []
    for j in range(3):
        e = vec_k[j]
        rows.append(functional(sp.expand((e + e.subs(I, -I)) / 2)))
        if vec_k is not b[0] and vec_k is not bp[0]:
            rows.append(functional(sp.expand((e - e.subs(I, -I)) / (2 * I))))
    return rows


def system_at(pv, zero_bp):
    A = A_sym.subs(pv).applyfunc(sp.nsimplify)
    extra = [r for r in E6] if not os.environ.get("KC_NO_E6") else []
    for k in zero_bp:
        extra += comps(bp[k])
    if extra:
        A = A.col_join(sp.Matrix(extra))
    return A


def analyse(pv, label):
    zero_b = []
    zero_bp = []
    history = []
    while True:
        A = system_at(pv, zero_bp)
        new = [k for k in range(K, -1, -1) if k not in zero_b and all(forced_zero(A, f) for f in comps(b[k]))]
        if not new:
            break
        zero_b += new
        history.append(new)
        zero_bp = list(zero_b)
    A = system_at(pv, zero_bp)
    fmu = functional(mu)
    mu0 = forced_zero(A, fmu)
    kerdim = len(unk) - rank(A)
    print(f"  [{label}] b_k forced to vanish, in rounds: {history}; kernel dimension {kerdim}; mu forced to 0: {mu0}",
          flush=True)
    # also: pointwise only, no iteration
    A0 = system_at(pv, [])
    print(f"      pointwise system alone (no U1 iteration): mu forced to 0: {forced_zero(A0, fmu)}", flush=True)
    return mu0


random.seed(295 + K)
okall = True


def rq():
    return sp.Rational(random.randint(-9, 9), random.randint(1, 5))


points = []
for i in range(NPTS):
    g = (rq(), rq())
    while g == (0, 0):
        g = (rq(), rq())
    points.append(({ar: rq(), ai: rq(), gr: g[0], gi: g[1], c0pl[2]: rq()}, f"random {i}"))
points.append(({ar: 0, ai: 0, gr: 1, gi: 0, c0pl[2]: 0}, "alpha = 0, l = 0, gamma = 1"))
points.append(({ar: 0, ai: 1, gr: 0, gi: 1, c0pl[2]: 0}, "a = 0, l = 0, gamma = i"))
points.append(({ar: 1, ai: 0, gr: 2, gi: -1, c0pl[2]: 0}, "l = 0"))
points.append(({ar: 0, ai: 0, gr: 1, gi: 1, c0pl[2]: 3}, "alpha = 0"))
for pv, label in points:
    okall = analyse(pv, label) and okall
# gamma = 0: the coaxial case must leave mu free
pv = {ar: sp.Rational(1, 3), ai: sp.Rational(-1, 2), gr: 0, gi: 0, c0pl[2]: 2}
A = system_at(pv, [])
free = not forced_zero(A, functional(mu))
print(f"  [gamma = 0 control] mu NOT forced to 0: {free}", flush=True)
okall = okall and free and ok_null
print("ALL OK" if okall else "SOME CHECK FAILED")
sys.exit(0 if okall else 1)
