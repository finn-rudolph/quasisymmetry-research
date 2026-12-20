"""Referee check of M295 Theorem K3 steps 1-3, written independently of k3_lines.py / k3_shape.py.

Constant-speed closed curves with top harmonic 3 in line time, normalised d_3 = n+ = (1,-i,0) (d_k = coefficient of
e^{ik tau} in X_tau).  My own hand classification (review/REVIEW.md, K3) gives, with d_2 = mu n+ + g e3,
d_1 = A n+ + B n- + D e3, B = -g^2/4:
  F1 : g = 0, mu = 0,           D = i q, A = q^2/4                 (q > 0)
  F2 : g = 0, mu = i r (r != 0), D = 2 i,  A = 1   [normalised with D = 2i, unlike the lane]
  F3a: g = q > 0, mu = 0, A = 0, D = 0
  F3b: g = 2, mu = 0, A = x real, D = 0
  F3c: g = q in (0,2), mu = M real, A = -(1+q^2/4), D = M q/2, M^2 q^2 = 16 - q^4
  F3d: g = q in (0,2), mu = i M,    A = +(1+q^2/4), D = i M q/2, M^2 q^2 = 16 - q^4
Checks, in REAL unknowns (21 real coefficients of W = w0 + 2 Re sum_k w_k e^{ik tau}):
  (a) constant speed of each family (harmonics 1..6 of X_tau . X_tau vanish);
  (b) dimension of {W : W . X_tau and W_tau . X_tau constant}; exact at rational parameters (F3c/F3d: numerically on a
      grid of 400 values of q, with the two smallest singular values);
  (c) for F1, F3a: the second kernel vector W2, the derivative of I = |d_3|^2/|d_1|^2 along W2, and whether |W2|^2 is
      constant in tau (the orbit lemma of X170 resonant.md section 1, which needs no shear, predicts that it is).
Usage: k3_kernel.py
"""
import sys

import mpmath as mp
import sympy as sp

t = sp.symbols("t")
I = sp.I
NP, NM, E3 = sp.Matrix([1, -I, 0]), sp.Matrix([1, I, 0]), sp.Matrix([0, 0, 1])


def conjm(M):
    return M.applyfunc(lambda e: sp.expand(e).subs(I, -I))


def dot(u, v):
    return sp.expand((u.T * v)[0])


def fam(name, q, extra=None):
    B = lambda g: -sp.Rational(1, 1) * g**2 / 4
    if name == "F1":
        g, mu, A, D = 0, 0, q**2 / 4, I * q
    elif name == "F2":
        g, mu, A, D = 0, I * q, 1, 2 * I
    elif name == "F3a":
        g, mu, A, D = q, 0, 0, 0
    elif name == "F3b":
        g, mu, A, D = 2, 0, q, 0
    elif name == "F3c":
        M = extra
        g, mu, A, D = q, M, -(1 + q**2 / 4), M * q / 2
    elif name == "F3d":
        M = extra
        g, mu, A, D = q, I * M, (1 + q**2 / 4), I * M * q / 2
    d3 = NP
    d2 = mu * NP + g * E3
    d1 = A * NP + B(g) * NM + D * E3
    return {1: d1, 2: d2, 3: d3}


def xtau(d):
    X = sp.zeros(3, 1)
    for k in (1, 2, 3):
        X += d[k] * t**k + conjm(d[k]) * t ** (-k)
    return X


def hcoef(e, m, sh=10):
    return sp.Poly(sp.expand(e * t**sh), t).coeff_monomial(t ** (m + sh))


# real unknowns
w0 = sp.Matrix(sp.symbols("w0_1:4", real=True))
wr = {k: sp.Matrix(sp.symbols(f"w{k}r1:4", real=True)) for k in (1, 2, 3)}
wi = {k: sp.Matrix(sp.symbols(f"w{k}i1:4", real=True)) for k in (1, 2, 3)}
unk = list(w0) + sum((list(wr[k]) + list(wi[k]) for k in (1, 2, 3)), [])
W = w0 + sum(((wr[k] + I * wi[k]) * t**k + (wr[k] - I * wi[k]) * t ** (-k) for k in (1, 2, 3)), sp.zeros(3, 1))
Wt = sum((I * k * (wr[k] + I * wi[k]) * t**k - I * k * (wr[k] - I * wi[k]) * t ** (-k) for k in (1, 2, 3)), sp.zeros(3, 1))


def system(X):
    eqs = []
    for e in (dot(W, X), dot(Wt, X)):
        for m in range(1, 7):
            c = sp.expand(hcoef(e, m))
            eqs += [sp.expand((c + c.subs(I, -I)) / 2), sp.expand((c - c.subs(I, -I)) / (2 * I))]
    A, _ = sp.linear_eq_to_matrix(eqs, unk)
    return A


ok = True


def check(name, cond):
    global ok
    print(("PASS  " if cond else "FAIL  ") + name, flush=True)
    ok = ok and bool(cond)


q = sp.symbols("q", positive=True)
# (a) constant speed, symbolic
for name in ("F1", "F2", "F3a", "F3b"):
    X = xtau(fam(name, q))
    P = dot(X, X)
    check(f"{name}: constant speed, |X_tau|^2 = {sp.factor(hcoef(P, 0))}", all(sp.simplify(hcoef(P, m)) == 0 for m in range(1, 7)))
M = sp.symbols("M", real=True)
for name in ("F3c", "F3d"):
    X = xtau(fam(name, q, M))
    P = dot(X, X)
    red = [sp.simplify(sp.expand(hcoef(P, m)).subs(M**2, (16 - q**4) / q**2)) for m in range(1, 7)]
    check(f"{name}: constant speed modulo M^2 q^2 = 16 - q^4", all(r == 0 for r in red))

# (b) kernel dimensions at rational parameters
vals = [sp.Rational(1, 3), sp.Rational(1, 2), sp.Rational(5, 4), sp.Rational(7, 3), 3]
for name, expect in (("F1", 2), ("F2", 1), ("F3a", 2), ("F3b", 1)):
    dims = []
    for v in vals:
        A = system(xtau(fam(name, v)))
        dims.append(len(unk) - A.rank())
    check(f"{name}: kernel dimensions at q = {vals}: {dims} (expected {expect})", all(d == expect for d in dims))


Asym = {}


def numeric_sv(name, qv):
    if name not in Asym:
        A = system(xtau(fam(name, q, M)))
        Asym[name] = sp.lambdify((q, M), A, "mpmath")
    Mv = mp.sqrt(16 - qv**4) / qv
    Am = Asym[name](qv, Mv)
    s = mp.svd_r(mp.matrix(Am), compute_uv=False)
    s = sorted([abs(x) for x in s])
    return s[0] / s[-1], s[1] / s[-1]   # relative to the largest singular value (the family degenerates as q -> 0)


mp.mp.dps = 40
for name in ("F3c", "F3d"):
    prof = []
    for qv in ("0.0025", "0.005", "0.01", "0.02", "0.04", "0.08"):
        prof.append((qv, numeric_sv(name, mp.mpf(qv))[1]))
    slopes = [mp.log(prof[i + 1][1] / prof[i][1]) / mp.log(2) for i in range(len(prof) - 1)]
    print(f"   {name}: 2nd relative singular value at small q: " + ", ".join(f"q={a}: {mp.nstr(b, 4)}" for a, b in prof)
          + f"; log2 ratios {[mp.nstr(x, 4) for x in slopes]} (power law, no zero)", flush=True)
    worst, gap = None, None
    for j in range(20, 400):
        qv = mp.mpf(2) * j / 400
        s0, s1 = numeric_sv(name, qv)
        if worst is None or s1 < worst[1]:
            worst = (qv, s1, s0)
        g = s1 / max(s0, mp.mpf(10) ** -60)
        gap = g if gap is None or g < gap else gap
    print(f"   {name}: min over the grid q = j/200 (j = 20..399) of the 2nd smallest relative singular value = "
          f"{mp.nstr(worst[1], 5)} at q = {mp.nstr(worst[0], 5)} (smallest there {mp.nstr(worst[2], 3)})", flush=True)
    check(f"{name}: kernel = span(X_tau) on the grid q in [0.1, 1.995] (40 digits; 2nd/1st singular value ratio >= "
          f"{mp.nstr(gap, 3)}), power-law decay q^5 below q = 0.1", gap > mp.mpf(10) ** 20 and all(abs(x - 5) < 0.1 for x in slopes))

# (c) F1 and F3a: W2, dI, |W2|^2
for name in ("F1", "F3a"):
    d = fam(name, q)
    X = xtau(d)
    A = system(X)
    ns = A.nullspace()
    check(f"{name}: symbolic kernel dimension 2", len(ns) == 2)
    sub = dict(zip(unk, [0] * len(unk)))
    Wvecs = [W.subs(dict(zip(unk, list(v)))).applyfunc(sp.simplify) for v in ns]
    # pick W2 not proportional to X_tau
    for Wc in Wvecs:
        if sp.Matrix.hstack(Wc.subs(t, sp.Rational(3, 7)), X.subs(t, sp.Rational(3, 7))).subs(q, sp.Rational(5, 3)).rank() == 2:
            W2 = Wc
            break
    n2 = sp.simplify(sp.expand(dot(W2, W2)))
    n2c = [sp.simplify(hcoef(sp.numer(sp.together(n2)), m)) for m in range(1, 7)]
    print(f"   {name}: W2 = {list(W2)}", flush=True)
    check(f"{name}: |W2|^2 is constant in tau (orbit lemma): |W2|^2 = {sp.simplify(n2)}", all(c == 0 for c in n2c))
    # derivative of I along W2: d_k -> d_k + eps * (ik w_k); w_k = coefficient of t^k of W2
    eps = sp.symbols("eps")
    wk = {k: sp.Matrix([sp.expand(hcoef(W2[j], k)) for j in range(3)]) for k in (1, 3)}
    d3n = d[3] + eps * 3 * I * wk[3]
    d1n = d[1] + eps * 1 * I * wk[1]
    hn = lambda v: sp.expand(dot(v, conjm(v)))
    Iv = sp.simplify(hn(d[3]) / hn(d[1]))
    dI = sp.factor(sp.simplify(sp.diff(hn(d3n) / hn(d1n), eps).subs(eps, 0)))
    check(f"{name}: I = {Iv}; dI along W2 = {dI} has no zero for q > 0",
          not [r for r in sp.solve(sp.numer(sp.together(dI)), q) if r.is_real and r > 0])

print("ALL OK" if ok else "SOME CHECK FAILED")
sys.exit(0 if ok else 1)
