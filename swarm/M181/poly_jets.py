"""M181: X155's angular polynomial D(n) = det(C_0; ...; C_7) evaluated exactly on jets of explicit rotational fields.

Run from the repository root:  swarm/sw run M181 swarm/M181/poly_jets.py

The rows P Z = M(n) Z and C(n) Z = 0 are those of swarm/X155/determinant.md (12)-(16), rebuilt in poly_rows.py with
the rules of swarm/X155/check_rows.py (n stands for D).  A rotational reference is given in coordinates (rho, psi) by
    psi_rho = f(rho, psi),   psi_Z^2 = g2(rho, psi),   A(psi),
so that T = (g/G) d/drho, X = (f/G^2) d/drho + d/dpsi, G = |grad psi| = sqrt(f^2 + g2), and
    c = -1/G,  t = g/(G rho),  z = f/(G rho),  q = -T log G,  k = T(g/G) G/f,  Ap = dA/dpsi.
All jet symbols are computed symbolically, restricted to one meridian and expanded as exact rational power series in
rho - rho0 (order ORDER; the recursion C_{i+1} = T C_i + C_i M uses seven T-derivatives).  D(n) at the base point
is then an exact polynomial with rational coefficients.

Backgrounds:
 S  Solov'ev psi = rho^4/8 + (1 + rho^2) Z^2/2, A^2 = 7/4 - 2 psi, at rho = 1, psi = 3/8 (a generic equilibrium):
    control of the pipeline (degree <= 21, D(0) = 0 and D(+-i) = 0 from the Killing fields).
 I  the isodynamic field with |B| = 1 of infinite.md section 1: f = rho (K - rho^2 P/2), g2 = rho^2 - a - f^2,
    profiles by (E0)-(E2) with Phi = 1; at rho = 5/3, a = 1, P = 1, K = 841/450 (not on a closed meridian; a local
    isodynamic equilibrium).  Checked there: H = rho (g - eta t) = 0 as a series.
Exit 3 if a control fails.
"""
import sys
from fractions import Fraction as Fr
import sympy as sp
sys.path.insert(0, "swarm/M181")
import poly_rows as R

ORDER = 11


class Ser:
    """Truncated power series in one variable with exact rational coefficients."""
    __slots__ = ("c",)

    def __init__(self, c): self.c = [Fr(x) for x in c]
    @staticmethod
    def const(x, n=ORDER + 1): return Ser([x] + [0] * (n - 1))
    def __add__(self, o):
        if not isinstance(o, Ser): o = Ser.const(o, len(self.c))
        m = min(len(self.c), len(o.c)); return Ser([self.c[i] + o.c[i] for i in range(m)])
    __radd__ = __add__
    def __neg__(self): return Ser([-x for x in self.c])
    def __sub__(self, o): return self + (-o if isinstance(o, Ser) else -Fr(o))
    def __mul__(self, o):
        if not isinstance(o, Ser): return Ser([x * Fr(o) for x in self.c])
        m = min(len(self.c), len(o.c)); out = [Fr(0)] * m
        for i, x in enumerate(self.c[:m]):
            if x:
                for j in range(m - i): out[i + j] += x * o.c[j]
        return Ser(out)
    __rmul__ = __mul__
    def inv(self):
        m = len(self.c); a0 = self.c[0]; out = [Fr(1) / a0] + [Fr(0)] * (m - 1)
        for i in range(1, m):
            out[i] = -sum(self.c[j] * out[i - j] for j in range(1, i + 1)) / a0
        return Ser(out)
    def sqrt(self, root0):
        m = len(self.c); out = [Fr(root0)] + [Fr(0)] * (m - 1)
        assert out[0] ** 2 == self.c[0]
        for i in range(1, m):
            out[i] = (self.c[i] - sum(out[j] * out[i - j] for j in range(1, i))) / (2 * out[0])
        return Ser(out)
    def d(self): return Ser([i * self.c[i] for i in range(1, len(self.c))])
    def iszero(self): return all(x == 0 for x in self.c)


class PN:
    """Polynomial in n with Ser coefficients."""
    __slots__ = ("p",)

    def __init__(self, p): self.p = {k: v for k, v in p.items()}
    def __add__(self, o):
        out = dict(self.p)
        for k, v in o.p.items(): out[k] = out[k] + v if k in out else v
        return PN(out)
    def __mul__(self, o):
        out = {}
        for k1, v1 in self.p.items():
            for k2, v2 in o.p.items():
                x = v1 * v2
                out[k1 + k2] = out[k1 + k2] + x if k1 + k2 in out else x
        return PN(out)
    def scale(self, x): return PN({k: v * x for k, v in self.p.items()})
    def inv(self):
        assert set(self.p) <= {0}, "inverse of a polynomial in n"
        return PN({0: self.p[0].inv()})
    def map(self, fn): return PN({k: fn(v) for k, v in self.p.items()})


def evaluate(expr, env, memo, wrap):
    """Evaluate a sympy expression built from +, *, integer powers and rationals in a ring (Ser or PN)."""
    if expr in memo: return memo[expr]
    if expr.is_Symbol: out = env[expr]
    elif expr.is_Rational: out = wrap(Fr(int(expr.p), int(expr.q)))
    elif expr.is_Add:
        out = evaluate(expr.args[0], env, memo, wrap)
        for a in expr.args[1:]: out = out + evaluate(a, env, memo, wrap)
    elif expr.is_Mul:
        out = evaluate(expr.args[0], env, memo, wrap)
        for a in expr.args[1:]: out = out * evaluate(a, env, memo, wrap)
    elif expr.is_Pow and expr.exp.is_Integer:
        base = evaluate(expr.base, env, memo, wrap); e = int(expr.exp)
        if e < 0: base = base.inv(); e = -e
        out = base
        for _ in range(e - 1): out = out * base
    else:
        raise TypeError(f"cannot evaluate {expr.func}")
    memo[expr] = out
    return out


def background(f, g2, r, params, dpsi_rules, A2, point, roots, k_commutator=False):
    """Series along the meridian of all jet symbols. point: values of r and params; roots: (g0, G0, A0) rational.
    k_commutator: define k by [X, T] = ell k T instead of the plane curvature (the same for a genuine psi(rho, Z);
    needed when (f, g2) is not integrable, i.e. for a test of the algebra only)."""
    gs, Gs, As = sp.symbols("gs Gs As")
    def Dpsi_raw(ex): return sum(sp.diff(ex, p_) * dpsi_rules[p_] for p_ in params)
    drho = {r: 1, gs: sp.diff(g2, r) / (2 * gs), Gs: sp.diff(f**2 + g2, r) / (2 * Gs), As: 0}
    dpsi = {r: 0, gs: Dpsi_raw(g2) / (2 * gs), Gs: Dpsi_raw(f**2 + g2) / (2 * Gs), As: Dpsi_raw(A2) / (2 * As)}
    for p_ in params: drho[p_] = 0; dpsi[p_] = dpsi_rules[p_]
    def D(ex, tab): return sum(sp.diff(ex, s_) * tab[s_] for s_ in ex.free_symbols)
    def Ts(ex): return gs / Gs * D(ex, drho)
    def Xs(ex): return f / Gs**2 * D(ex, drho) + D(ex, dpsi)
    base = {"rho": r, "c": -1 / Gs, "t": gs / (Gs * r), "z": f / (Gs * r), "A": As, "Ap": dpsi[As]}
    base["q"] = -Ts(Gs) / Gs
    base["k"] = Ts(gs / Gs) * Gs / f
    if k_commutator:
        base["k"] = (Xs(Ts(r)) - Ts(Xs(r))) / Ts(r) * Gs
    cache = dict(base)
    def sym(name):
        if name not in cache:
            head, rest = name[0], name[1:]
            cache[name] = {"T": Ts, "X": Xs}[head](sym(rest))
        return cache[name]
    # numeric series
    u = Ser([point[r], 1] + [0] * (ORDER - 1))
    env = {r: u}
    for p_ in params: env[p_] = Ser.const(point[p_])
    memo = {}
    wrap = lambda x: Ser.const(x)
    g2s = evaluate(sp.sympify(g2), env, memo, wrap)
    G2s = evaluate(sp.sympify(f**2 + g2), env, memo, wrap)
    env[gs] = g2s.sqrt(roots[0]); env[Gs] = G2s.sqrt(roots[1]); env[As] = Ser.const(roots[2])
    assert evaluate(sp.sympify(A2), env, memo, wrap).c[0] == Fr(roots[2]) ** 2
    def series(name): return evaluate(sp.sympify(sym(name)), env, memo, wrap)
    Tcoef = env[gs] * env[Gs].inv()                       # T = Tcoef d/du along the meridian
    return series, (lambda s_: Tcoef * s_.d()), sym, (Ts, Xs, gs, Gs, As, env, memo, wrap)


def polynomial(series, Tser, extra_rows=0, want_matrix=False):
    """D(n) at the base point as a list of rational coefficients (from the rows C_0..C_7)."""
    syms = set()
    for ex in R.rows + [R.C]: syms |= ex.free_symbols
    env = {}
    for s_ in syms - set(R.vars8) - {R.n}:
        env[s_] = PN({0: series(str(s_))})
    one = Ser.const(1)
    env[R.n] = PN({1: one})
    wrap = lambda x: PN({0: Ser.const(x)})
    memo = {}
    def row(ex):
        return [evaluate(sp.expand(ex.coeff(v)), env, memo, wrap) if ex.coeff(v) != 0 else PN({}) for v in R.vars8]
    for ex in R.rows + [R.C]:
        assert sp.expand(ex - sum(ex.coeff(v) * v for v in R.vars8)) == 0
    M = [row(ex) for ex in R.rows]
    C = row(R.C)
    Cs = [C]
    for _ in range(7 + extra_rows):
        prev = Cs[-1]
        new = []
        for j in range(8):
            acc = prev[j].map(Tser)
            for l in range(8):
                if prev[l].p and M[l][j].p: acc = acc + prev[l] * M[l][j]
            new.append(acc)
        Cs.append(new)
    # constant terms -> polynomial matrix in n; determinant by evaluation and exact interpolation
    full = [[{k_: v.c[0] for k_, v in ent.p.items()} for ent in rw] for rw in Cs]
    poly, maxdeg = det_poly(full[:8])
    if want_matrix: return poly, maxdeg, full
    return poly, maxdeg


def det_poly(mat):
    """Determinant of a square matrix of polynomials in n (dicts degree -> rational), by exact interpolation."""
    N = len(mat)
    maxdeg = sum(max((max(ent) if ent else 0) for ent in rw) for rw in mat)
    def det_at(nv):
        a = [[sum(cf * Fr(nv) ** k_ for k_, cf in ent.items()) for ent in rw] for rw in mat]
        det = Fr(1)
        for i in range(N):
            piv = next((r_ for r_ in range(i, N) if a[r_][i] != 0), None)
            if piv is None: return Fr(0)
            if piv != i: a[i], a[piv] = a[piv], a[i]; det = -det
            det *= a[i][i]
            for r_ in range(i + 1, N):
                if a[r_][i] != 0:
                    fac = a[r_][i] / a[i][i]
                    for cidx in range(i, N): a[r_][cidx] -= fac * a[i][cidx]
        return det
    xs = list(range(-(maxdeg // 2) - 1, maxdeg - maxdeg // 2 + 1))
    ys = [det_at(x) for x in xs]
    # Newton interpolation, exact
    coef = list(ys)
    for j in range(1, len(xs)):
        for i in range(len(xs) - 1, j - 1, -1):
            coef[i] = (coef[i] - coef[i - 1]) / (xs[i] - xs[i - j])
    poly = [Fr(0)]
    for i in range(len(xs) - 1, -1, -1):
        # poly = poly * (n - xs[i]) + coef[i]
        new = [Fr(0)] * (len(poly) + 1)
        for d_, cf in enumerate(poly):
            new[d_ + 1] += cf; new[d_] -= cf * xs[i]
        new[0] += coef[i]
        poly = new
    while len(poly) > 1 and poly[-1] == 0: poly.pop()
    return poly, maxdeg


def rank_at(full, nv):
    """Rank of the constraint rows at D = i*nv (complex: real and imaginary parts as a real system of double size)."""
    # entries sum cf (i nv)^k ; write as re + i im, build real matrix [[re, -im], [im, re]]
    rows = []
    for rw in full:
        re = []; im = []
        for ent in rw:
            a = Fr(0); b = Fr(0)
            for k_, cf in ent.items():
                val = cf * Fr(nv) ** k_
                m4 = k_ % 4
                if m4 == 0: a += val
                elif m4 == 1: b += val
                elif m4 == 2: a -= val
                else: b -= val
            re.append(a); im.append(b)
        rows.append(re + [-x for x in im]); rows.append(im + re)
    a = [list(x) for x in rows]; rank = 0; ncol = len(rows[0])
    for col in range(ncol):
        piv = next((r_ for r_ in range(rank, len(a)) if a[r_][col] != 0), None)
        if piv is None: continue
        a[rank], a[piv] = a[piv], a[rank]
        for r_ in range(len(a)):
            if r_ != rank and a[r_][col] != 0:
                fac = a[r_][col] / a[rank][col]
                a[r_] = [x - fac * y for x, y in zip(a[r_], a[rank])]
        rank += 1
    return rank // 2


def report(tag, poly, maxdeg):
    deg = len(poly) - 1 if any(poly) else -1
    print(f"[{tag}] formal degree bound {maxdeg}; degree of D(n): {deg}")
    for d_ in range(min(deg, 23), max(deg - 6, -1), -1):
        print(f"[{tag}]   a_{d_} = {float(poly[d_]):.6e}" + ("  (exactly 0)" if poly[d_] == 0 else ""))
    for d_ in (22, 21, 20, 19):
        if d_ > deg: print(f"[{tag}]   a_{d_} = 0 exactly")
    d0 = poly[0] if deg >= 0 else Fr(0)
    # value at n = i: sum a_j i^j
    re = sum(poly[j] * (-1) ** (j // 2) for j in range(0, len(poly), 2))
    im = sum(poly[j] * (-1) ** (j // 2) for j in range(1, len(poly), 2))
    print(f"[{tag}]   D(0) = {d0};  D(i) = {re} + {im} i")
    return deg, d0 == 0 and re == 0 and im == 0


def main():
    ok = True
    r, ps = sp.symbols("r psi")
    # S: Solov'ev, alpha = gamma = delta = 1
    W = (ps - r**4 / 8) / (1 + r**2) * 2
    fS = r**3 / 2 + r * W
    g2S = 2 * (ps - r**4 / 8) * (1 + r**2)
    A2S = sp.Rational(7, 4) - 2 * ps
    series, Tser, sym, extra = background(fS, g2S, r, [ps], {ps: 1}, A2S, {r: Fr(1), ps: Fr(3, 8)}, (1, Fr(5, 4), 1))
    # control of the frame: [X, T] rho = ell k T rho, ell = -c
    Ts, Xs, gs, Gs, As, env, memo, wrap = extra
    comm = Xs(Ts(r)) - Ts(Xs(r)) - (1 / Gs) * sym("k") * Ts(r)
    cz = evaluate(sp.sympify(comm), env, memo, wrap).iszero()
    print("[S] frame control [X,T] rho = ell k T rho:", cz); ok &= cz
    poly, maxdeg, full = polynomial(series, Tser, extra_rows=2, want_matrix=True)
    deg, kill = report("S", poly, maxdeg)
    ok &= kill and deg <= 21
    print("[S] Killing controls D(0) = D(i) = 0 and degree <= 21:", kill and deg <= 21)
    print("[S] complex rank of the rows C_0..C_9 at D = i n, n = 1, 2, 3, 7:", [rank_at(full, v) for v in (1, 2, 3, 7)])

    # I: isodynamic, Phi = 1
    a_, P_, K_ = sp.symbols("a P K")
    Pp = sp.Rational(3, 2) * P_**2
    Kp = (-a_ * Pp + P_ * (1 - K_**2) / K_ + 4 * K_ * P_) / (2 - a_ * P_ / K_)
    ap = 2 * (a_ * Kp + 1 - K_**2) / K_
    fI = r * (K_ - r**2 * P_ / 2)
    g2I = r**2 - a_ - fI**2
    point = {r: Fr(5, 3), a_: Fr(1), P_: Fr(1), K_: Fr(841, 450)}
    series, Tser, sym, extra = background(fI, g2I, r, [a_, P_, K_], {a_: ap, P_: Pp, K_: Kp}, a_, point,
                                          (Fr(16, 15), Fr(4, 3), 1))
    Ts, Xs, gs, Gs, As, env, memo, wrap = extra
    comm = Xs(Ts(r)) - Ts(Xs(r)) - (1 / Gs) * sym("k") * Ts(r)
    cz = evaluate(sp.sympify(comm), env, memo, wrap).iszero()
    print("[I] frame control [X,T] rho = ell k T rho:", cz); ok &= cz
    # isodynamic control: H = rho (g - eta t) = 0, g = -q - t, eta = A^2 c^2 ... = A^2/(b^2 rho^2), b = G/rho
    b2 = Gs**2 / r**2
    Hc = r * ((-sym("q") - sym("t")) - As**2 / (b2 * r**2) * sym("t"))
    hz = evaluate(sp.sympify(Hc), env, memo, wrap).iszero()
    print("[I] isodynamic control H = 0 along the meridian:", hz); ok &= hz
    poly, maxdeg, full = polynomial(series, Tser, extra_rows=2, want_matrix=True)
    deg, kill = report("I", poly, maxdeg)
    ok &= kill
    print("[I] Killing controls D(0) = D(i) = 0:", kill)
    print("[I] complex rank of the rows C_0..C_9 at D = i n, n = 1, 2, 3, 7:", [rank_at(full, v) for v in (1, 2, 3, 7)])
    wr = all(not any(cf != 0 for cf in rw[j_].values()) for rw in full for j_ in (5, 7))
    print("[I] the columns of w and r vanish in every row C_0..C_9 (kernel = the (w, r) plane for n >= 2):", wr)
    six = [0, 1, 2, 3, 4, 6]                              # y, d, u, e, s, h: a closed P-system
    sub = [[rw[j_] for j_ in six] for rw in full]
    print("[I] complex rank of C_0..C_5 on the six columns (y,d,u,e,s,h) at n = 1, 2, 3, 7:",
          [rank_at(sub[:6], v) for v in (1, 2, 3, 7)])
    p6, md6 = det_poly(sub[:6])
    deg6 = len(p6) - 1 if any(p6) else -1
    print(f"[I] six-variable determinant D6(n) = det(C_0..C_5 | six columns): degree {deg6} (formal bound {md6}); top coefficients:",
          [f"a_{d_} = {float(p6[d_]):.4e}" for d_ in range(deg6, max(deg6 - 4, -1), -1)])
    re6 = sum(p6[j_] * (-1) ** (j_ // 2) for j_ in range(0, len(p6), 2)); im6 = sum(p6[j_] * (-1) ** (j_ // 2) for j_ in range(1, len(p6), 2))
    print(f"[I] D6(0) = {p6[0]}; D6(i) = {re6} + {im6} i")
    # second isodynamic point: rho = 13/5, a = 4, P = 1/2, f = G*5/13 with G^2 = 169/25 - 4 = 69/25 ... choose squares:
    # rho = 5/2, a = 9/4 -> G^2 = 4, G = 2; f = 6/5, g = 8/5; P = 2/5 -> K = f/rho + rho^2 P/2 = 12/25 + 5/4 = 173/100
    point2 = {r: Fr(5, 2), a_: Fr(9, 4), P_: Fr(2, 5), K_: Fr(173, 100)}
    series2, Tser2, sym2, extra2 = background(fI, g2I, r, [a_, P_, K_], {a_: ap, P_: Pp, K_: Kp}, a_, point2,
                                              (Fr(8, 5), 2, Fr(3, 2)))
    poly2, maxdeg2 = polynomial(series2, Tser2)
    print("[I2] second isodynamic point: D(n) identically zero:", not any(poly2))
    # third point, close to the closed meridian K = 1.9, P = 1.0627127 of brief/isodynamic_jets.txt (a = 1):
    # rho = 5/3, G = 4/3, f = G * 2m/(1+m^2), g = G (1-m^2)/(1+m^2), m = 15/52, P = 2 (K - f/rho)/rho^2 = 1.06122...
    mm = Fr(15, 52); G3 = Fr(4, 3); f3 = G3 * 2 * mm / (1 + mm**2); g3 = G3 * (1 - mm**2) / (1 + mm**2)
    P3 = 2 * (Fr(19, 10) - f3 / Fr(5, 3)) / Fr(25, 9)
    point3 = {r: Fr(5, 3), a_: Fr(1), P_: P3, K_: Fr(19, 10)}
    series3, Tser3, sym3, extra3 = background(fI, g2I, r, [a_, P_, K_], {a_: ap, P_: Pp, K_: Kp}, a_, point3, (g3, G3, 1))
    poly3, md3, full3 = polynomial(series3, Tser3, extra_rows=0, want_matrix=True)
    sub3 = [[rw[j_] for j_ in six] for rw in full3]
    p63, _ = det_poly(sub3[:6])
    print(f"[I3] near the closed meridian (K = 19/10, P = {float(P3):.6f}): D(n) identically zero: {not any(poly3)};"
          f" degree of D6: {len(p63) - 1}, top coefficient {float(p63[-1]):.4e}")

    # J: finite order j, a test of the algebra only (not an equilibrium; k from the commutator).  With xi = psi:
    #    A = 1 + xi/10,  K(xi) = 12/25 + (25/18) A^2,  f = rho (K - rho^2/2),
    #    G^2 = rho^2 - A^2 + xi^j rho^2 lam,  lam = (3/10) (rho - (5/3) A),
    # so |B|^2 = (G^2 + A^2)/rho^2 = 1 + xi^j lam: constant on xi = 0 and of transverse order exactly j, and
    # H = rho T(|B|^2)/(2 b^2) = O(xi^j).  Base points rho0 = (5/3) A, where G = (4/3) A, f = (3/5) G, g = (4/5) G.
    # Proposition A (algebraic part): a_21 = O(xi^(2j)), so the ratios at xi, xi/2 tend to 4^j.
    for jj in (1, 2):
        Aex = 1 + ps / 10
        Kex = sp.Rational(12, 25) + sp.Rational(25, 18) * Aex**2
        fJ = r * (Kex - r**2 / 2)
        lam = sp.Rational(3, 10) * (r - sp.Rational(5, 3) * Aex)
        g2J = r**2 - Aex**2 - fJ**2 + ps**jj * r**2 * lam
        vals = []
        for xi in (Fr(1, 20), Fr(1, 40), Fr(1, 80), Fr(1, 160)):
            A0 = 1 + xi / 10
            ser, Tse, symJ, exJ = background(fJ, g2J, r, [ps], {ps: 1}, Aex**2, {r: Fr(5, 3) * A0, ps: xi},
                                             (Fr(16, 15) * A0, Fr(4, 3) * A0, A0), k_commutator=True)
            polyJ, _, fullJ = polynomial(ser, Tse, extra_rows=2, want_matrix=True)
            assert len(polyJ) <= 22
            vals.append(polyJ[21] if len(polyJ) > 21 else Fr(0))
            if xi == Fr(1, 20):
                print(f"[J] j = {jj}, xi = 1/20: complex rank of C_0..C_9 at n = 1, 2, 3:", [rank_at(fullJ, v) for v in (1, 2, 3)])
        ratios = [float(vals[i] / vals[i + 1]) for i in range(3)]
        print(f"[J] j = {jj}: a_21 at xi = 1/20, 1/40, 1/80, 1/160: {[f'{float(v):.4e}' for v in vals]}; ratios "
              + ", ".join(f"{x:.3f}" for x in ratios) + f" (order 2j predicts -> {4**jj})")
        ok &= abs(ratios[2] - 4**jj) < 0.1 * 4**jj
    if not ok:
        print("a control failed"); sys.exit(3)
    print("controls passed")


if __name__ == "__main__":
    main()
