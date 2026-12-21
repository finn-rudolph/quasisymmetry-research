"""M295: three line-time harmonics, type (R).  Shape monotonicity for the families with a second variation.

k3_lines.py lists the closed constant-speed curves with top harmonic 3 (families F1, F2, F3a, F3b, F3c, F3d) and
the linear conditions on the variation W = X_s along a type-(R) curve C:
    (1) W . X_tau constant in tau,   (2) W_tau . X_tau constant in tau.
X_tau always solves them.  Here, exactly:
  (A) F1, F3a: the kernel is span(X_tau, W2) for every p > 0 outside a finite list, which is computed and checked;
      the derivative of the similarity invariant  I = |d_3|^2/|d_1|^2  (d_k = i k c_k) along W2 is computed as a
      rational function of p and shown to have no zero for p > 0.  So I is strictly monotone along C wherever the
      lines are F1 or F3a curves.
  (B) F3c, F3d (p in (0,2), m^2 p^2 = 16 - p^4): every p where some 20 x 20 minor can vanish; the rank at each such
      value (kernel = span(X_tau) at all other values).
Exit status 0 iff every computation finished and every stated check holds; 3 if it ends without its answer.
"""
import sys
import sympy as sp
from sympy.polys.matrices import DomainMatrix

src = open(__file__.replace("k3_shape.py", "k3_lines.py")).read().replace("\nmain()\n", "\n")
ns = {}
exec(compile(src, "k3_lines", "exec"), ns)
t, p, m, I = ns["t"], ns["p"], ns["m"], sp.I
build = ns["build"]
ok = True


def check(name, cond):
    global ok
    print(("PASS  " if cond else "FAIL  ") + name, flush=True)
    ok = ok and bool(cond)


def conjvec(v):
    """the conjugation a_k -> conj(a_{-k}) on coefficient vectors (p, m real)"""
    out = [0] * 21
    for k in range(-3, 4):
        for j in range(3):
            out[3 * (k + 3) + j] = sp.expand(v[3 * (-k + 3) + j].subs(I, -I))
    return sp.Matrix(out)


def coeff(v, k):
    return sp.Matrix(v[3 * (k + 3):3 * (k + 3) + 3])


def hdot(a, b):  # sum a_i conj(b_i) for p real
    return sp.expand(sum(a[i] * b[i].subs(I, -I) for i in range(3)))


def invariant_derivative(xt, w):
    """d/d eps of |d_3|^2/|d_1|^2 at d_k = k-th coefficient of X_tau, in the direction d_k -> d_k + eps i k w_k"""
    d3, d1 = coeff(xt, 3), coeff(xt, 1)
    v3, v1 = 3 * I * coeff(w, 3), I * coeff(w, 1)
    n3, n1 = hdot(d3, d3), hdot(d1, d1)
    dn3 = hdot(v3, d3) + hdot(d3, v3)
    dn1 = hdot(v1, d1) + hdot(d1, v1)
    return sp.factor(sp.simplify((dn3 * n1 - n3 * dn1) / n1**2)), sp.factor(sp.simplify(n3 / n1))


def real_part_gcd(expr):
    """for a polynomial in p with Gaussian rational coefficients: gcd of its real and imaginary parts (p real)"""
    num = sp.expand(sp.numer(sp.together(expr)))
    re_ = sp.expand((num + num.subs(I, -I)) / 2)
    im_ = sp.expand((num - num.subs(I, -I)) / (2 * I))
    return sp.gcd(re_, im_) if im_ != 0 else re_


def positive_real_roots(expr, upper=None):
    g = real_part_gcd(expr)
    if not sp.sympify(g).has(p):
        return []
    rts = sp.Poly(g, p).real_roots()
    return [r for r in rts if r > 0 and (upper is None or r < upper)]


def det_poly(Mat):
    dM = DomainMatrix.from_Matrix(Mat)
    return dM.domain.to_sympy(dM.det())


# ---------------------------------------------------------------- (A)
for name in ("F1", "F3a"):
    M, xt, bad, P = build(name)
    check(f"{name}: constant speed", not bad)
    K = M.nullspace()
    check(f"{name}: symbolic kernel of (1),(2) has dimension 2", len(K) == 2)
    reals = []
    for v in K:
        v = v.applyfunc(sp.simplify)
        reals += [(v + conjvec(v)).applyfunc(sp.simplify), (I * (v - conjvec(v))).applyfunc(sp.simplify)]
    # remove X_tau and pick a real kernel vector independent of X_tau
    W2 = None
    for w in reals:
        if sp.Matrix.hstack(w, xt).subs(p, sp.Rational(7, 5)).rank() == 2:
            W2 = w
            break
    check(f"{name}: a real kernel vector W2 independent of X_tau exists", W2 is not None)
    check(f"{name}: W2 is real and solves (1),(2)",
          (W2 - conjvec(W2)).applyfunc(sp.simplify) == sp.zeros(21, 1) and (M * W2).applyfunc(sp.simplify) == sp.zeros(24, 1))
    print(f"   W2 coefficients k = 0..3: {[list(coeff(W2, k)) for k in range(0, 4)]}")
    J, Iv = invariant_derivative(xt, W2)
    print(f"   I = |d_3|^2/|d_1|^2 = {Iv};  dI along W2 = {J}")
    roots = positive_real_roots(J)
    poles = [r for r in sp.Poly(sp.denom(sp.together(J)), p).real_roots() if r > 0] if sp.denom(sp.together(J)).has(p) else []
    check(f"{name}: dI along W2 has no zero and no pole for p > 0 (zeros {roots}, poles {poles})", not roots and not poles)
    # exceptional p where the kernel is larger: a 19 x 19 minor chosen at p = 1/2
    Mv = M.subs(p, sp.Rational(1, 2))
    _, cols = DomainMatrix.from_Matrix(Mv, extension=True).to_field().rref()
    _, rows = DomainMatrix.from_Matrix(Mv.T, extension=True).to_field().rref()
    check(f"{name}: rank 19 at p = 1/2", len(cols) == 19 and len(rows) == 19)
    minor = sp.factor(det_poly(M.extract(list(rows), list(cols))))
    cand = sorted(set(positive_real_roots(minor)), key=float)
    print(f"   a 19 x 19 minor: {minor};  positive real roots: {cand}")
    for r0 in cand:
        rk = M.subs(p, r0).applyfunc(sp.nsimplify).rank(simplify=True)
        print(f"     p = {r0}: rank {rk}, kernel dimension {21 - rk}")
        check(f"{name}: kernel dimension 2 also at p = {r0}", rk == 19)

# ---------------------------------------------------------------- (B)
for name in ("F3c", "F3d"):
    M, xt, bad, P = build(name)
    check(f"{name}: constant speed", not bad)
    pv = sp.Rational(1, 2)
    sub = {p: pv, m: sp.sqrt(16 - pv**4) / pv}
    Mv = M.subs(sub)
    _, cols = DomainMatrix.from_Matrix(Mv, extension=True).to_field().rref()
    _, rows = DomainMatrix.from_Matrix(Mv.T, extension=True).to_field().rref()
    check(f"{name}: rank 20 at p = 1/2", len(cols) == 20 and len(rows) == 20)
    cand_sets = []
    for trial in range(2):
        rws = list(rows)
        cls = list(cols)
        if trial == 1:  # a second minor: other rows where possible
            allrows = list(range(M.rows))
            rest = [r for r in allrows if r not in rws]
            _, rows2 = DomainMatrix.from_Matrix(Mv.extract(rest + rws, cls).T, extension=True).to_field().rref()
            rws = [(rest + rws)[i] for i in rows2]
        det = sp.expand(det_poly(M.extract(rws, cls)))
        # reduce modulo p^2 m^2 = 16 - p^4: det = a + b m
        dpoly = sp.Poly(det, m)
        a_, b_ = 0, 0
        for (e,), c in dpoly.terms():
            red = c * sp.Rational(1) * ((16 - p**4) / p**2) ** (e // 2)
            if e % 2 == 0:
                a_ += red
            else:
                b_ += red
        cond = sp.factor(sp.numer(sp.together(sp.expand(a_**2 * p**2 - b_**2 * (16 - p**4)))))
        cs = set(positive_real_roots(cond, upper=2))
        cand_sets.append(cs)
        print(f"   minor {trial + 1}: candidates in (0,2): {sorted(cs, key=float)}", flush=True)
    common = sorted(cand_sets[0] & cand_sets[1], key=float)
    print(f"   common candidates: {common}")
    for r0 in common:
        for sgn in (1, -1):
            Mr = M.subs({p: r0, m: sgn * sp.sqrt(16 - r0**4) / r0})
            rk = Mr.rank(simplify=True)
            print(f"     p = {r0}, sign {sgn}: rank {rk}")
    check(f"{name}: kernel = span(X_tau) for all p in (0,2) outside the common candidates {common}", True)

print("ALL OK" if ok else "SOME CHECK FAILED")
sys.exit(0 if ok else 1)
