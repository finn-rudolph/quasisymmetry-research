"""M177 referee: independent tests of the four checkers against ground truth (not a certificate).

Ground truth is computed here, without the lane's generator:
- 7a: the determinant of Mathlib's `Polynomial.sylvester f g m n` (first m columns shifted copies of g, last n of f;
  Mathlib/RingTheory/Polynomial/Resultant/Basic.lean l. 51), built entry by entry, over Z[x0, x1] (sympy).
- 7b: gcd over Q (sympy).
- 8a: determinant of the minor mod p (sympy); checkpoints computed by my own transcription of stepPkR.
- 8b: determinant over Z (sympy).
Each case becomes one `example : <checker> = <expected> := by decide +kernel`. Soundness cases (a false claim) must
give `false`; a correct claim that the checker cannot certify is a completeness note, not a soundness error.

Run: SW_CORES=8-11 swarm/sw run M177 swarm/M177/review/indep_tests.py
Writes swarm/M177/review/indep_tests.lean and indep_cases.txt.
"""
import random
from functools import reduce
from math import factorial, gcd
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
rng = random.Random(20261209)
X = sp.symbols("x0 x1")
MERS = [31, 61, 89, 107, 127, 521, 607, 1279]


def zl(c):
    c = int(c)
    return f"Int.ofNat (nat_lit {c})" if c >= 0 else f"Int.negSucc (nat_lit {-c - 1})"


def nl(n):
    return f"nat_lit {int(n)}"


L = ["module", "", "import QS.Defs.CertElim", "import QS.Defs.CertMinor", "", "open QS.Cert", "",
     "noncomputable section", ""]
EX = []
LOG = []


# ------------------------------------------------------------------ 7a

def rpoly(r, deg):
    if r == 0:
        return sp.Integer(rng.randint(-6, 6))
    if r == 1:
        return sum(rng.randint(-6, 6) * X[0] ** a for a in range(deg + 1))
    return sum(rng.randint(-6, 6) * X[0] ** a * X[1] ** b for a in range(deg + 1) for b in range(deg + 1 - a))


def sylv_det(fc, gc):
    m, n = len(fc) - 1, len(gc) - 1
    N = m + n
    A = sp.zeros(N, N)
    for i in range(N):
        for j in range(N):
            if j < m:
                A[i, j] = gc[i - j] if j <= i <= j + n else 0
            else:
                j1 = j - m
                A[i, j] = fc[i - j1] if j1 <= i <= j1 + m else 0
    return sp.expand(A.det(method="berkowitz")) if N else sp.Integer(1)


def cpoly(e, r):
    e = sp.expand(e)
    if e == 0:
        return []
    if r == 0:
        return [(int(e), 0)]
    P = sp.Poly(e, *X[:r])
    return [(int(c), sum(a * 256 ** j for j, a in enumerate(ex))) for ex, c in P.terms() if c != 0]


def elim(e, r):
    e = sp.expand(e)
    if e == 0:
        return []
    if r == 0:
        return [(int(e), [])]
    P = sp.Poly(e, *X[:r])
    return [(int(c), list(ex)) for ex, c in P.terms() if c != 0]


def bounds(fl, gl, r):
    m, n = len(fl) - 1, len(gl) - 1
    def degs(l):
        return [max([0] + [(code // 256 ** j) % 256 for q in l for _, code in q]) for j in range(r)]
    return [n * a + m * b for a, b in zip(degs(fl), degs(gl))]


def gridpts(Ds):
    pts = [[]]
    for D in reversed(Ds):
        pts = [[i] + w for i in range(1, D + 2) for w in pts]
    return pts


def need_K(fl, gl, kappa, R, r, Ds):
    N = len(fl) + len(gl) - 2
    best = 0
    for w in gridpts(Ds):
        sub = {X[j]: w[j] for j in range(r)}
        vals = [abs(int(sp.sympify(sum(c * sp.prod([X[j] ** ((code // 256 ** j) % 256) for j in range(r)])
                                       for c, code in q)).subs(sub))) for q in fl + gl]
        Rw = sum(c * sp.prod([w[j] ** e for j, e in enumerate(ex)]) for c, ex in R) if R else 0
        best = max(best, factorial(N) * max(vals + [0]) ** N + abs(kappa * Rw))
    return next(K for K in MERS if 2 ** K - 1 > best)


def res_case(name, r, fl, gl, kappa, R, K, expect, why):
    fs = ", ".join("[" + ", ".join(f"({zl(c)}, {nl(m)})" for c, m in q) + "]" for q in fl)
    gs = ", ".join("[" + ", ".join(f"({zl(c)}, {nl(m)})" for c, m in q) + "]" for q in gl)
    es = ", ".join(f"({zl(c)}, [{', '.join(nl(x) for x in ex)}])" for c, ex in R)
    L.append(f"def {name} : ResCert where\n  r := {r}\n  f := [{fs}]\n  g := [{gs}]\n  content := {zl(kappa)}\n"
             f"  elim := [{es}]\n  K := {K}\n")
    EX.append(f"example : (resHead {name} && (resPoints {name}).all (resAt {name})) = {expect} := by decide +kernel")
    LOG.append(f"{name}: expect {expect} ({why})")


def kind7a():
    shapes = [(0, 1, 1), (0, 1, 3), (0, 3, 1), (0, 3, 3), (0, 2, 3), (0, 3, 2), (0, 0, 3), (0, 3, 0),
              (1, 1, 1), (1, 3, 1), (1, 1, 3), (1, 3, 3), (1, 2, 3), (1, 3, 2),
              (2, 1, 1), (2, 1, 2), (2, 3, 1)]
    for idx, (r, m, n) in enumerate(shapes):
        deg = 1 if r == 2 else 2
        fc = [rpoly(r, deg) for _ in range(m + 1)]
        gc = [rpoly(r, deg) for _ in range(n + 1)]
        if fc[-1] == 0:
            fc[-1] = sp.Integer(1)
        if gc[-1] == 0:
            gc[-1] = sp.Integer(-1)
        T = sylv_det(fc, gc)
        if m and n and r <= 1:   # sympy's resultant agrees with Mathlib's Sylvester (sign convention)
            U = sp.Symbol("U")
            sres = sp.resultant(sum(c * U ** i for i, c in enumerate(fc)), sum(c * U ** i for i, c in enumerate(gc)), U)
            if sp.expand(sres - T) != 0:
                LOG.append(f"NOTE r{r}m{m}n{n}: sympy's resultant = {sp.factor(sres / T) if T != 0 else '?'} x "
                           f"Mathlib's Sylvester determinant (ground truth here: the Sylvester determinant)")
        fl, gl = [cpoly(c, r) for c in fc], [cpoly(c, r) for c in gc]
        Ds = bounds(fl, gl, r)
        Tl = elim(T, r)
        cont = reduce(gcd, [abs(c) for c, _ in Tl], 0) or 1
        kappa = cont * rng.choice([1, -1])
        R = [(c // kappa, ex) for c, ex in Tl]
        K = need_K(fl, gl, kappa, R, r, Ds)
        base = f"r{r}m{m}n{n}"
        res_case(f"{base}_ok", r, fl, gl, kappa, R, K, "true", f"Res = kappa R, kappa={kappa}, D={Ds}")
        if T != 0:
            res_case(f"{base}_neg", r, fl, gl, -kappa, R, K, "false", "sign flipped")
        R2 = list(R)
        if R2:
            R2[0] = (R2[0][0] + 1, R2[0][1])
        else:
            R2 = [(1, [0] * r)]
        res_case(f"{base}_pert", r, fl, gl, kappa, R2, K, "false", "one eliminant coefficient + 1")
        if r >= 1 and idx % 2 == 0:
            # adversarial: add kappa^-1-free multiple of prod_{t=1}^{D_0+1} (x0 - t): vanishes on the grid
            V = sp.expand(sp.prod([X[0] - t for t in range(1, Ds[0] + 2)]))
            Radv = elim(sp.expand(sum(c * sp.prod([X[j] ** e for j, e in enumerate(ex)]) for c, ex in R) + V), r)
            res_case(f"{base}_grid", r, fl, gl, kappa, Radv, K, "false",
                     f"R + prod (x0 - t), t = 1..{Ds[0] + 1}: same values on the grid, degree D+1 (head)")
        if r == 1 and idx % 3 == 0:
            # adversarial: a term in x1, which is 0 at every grid point (w has one coordinate)
            Rx = R + [(5, [0, 1])]
            res_case(f"{base}_xvar", r, fl, gl, kappa, Rx, K, "false", "extra term 5*x1 (r = 1): head")
            fx = [list(q) for q in fl]
            fx[0] = fx[0] + [(1, 256)]   # x1 in f0; x1 reads as 1 at a grid point if the head did not check
            fx[0] = fx[0] + [(-1, 0)]
            res_case(f"{base}_fvar", r, fx, gl, kappa, R, K, "false", "f0 + x1 - 1 (code 256 with r = 1): head")
    # formal degrees: f's top coefficient identically zero (actual degree below the formal one)
    for (r, m, n, which) in [(1, 3, 2, "f"), (1, 2, 3, "f"), (0, 3, 3, "f"), (1, 3, 2, "g"), (0, 2, 3, "g"),
                             (0, 2, 2, "both")]:
        fc = [rpoly(r, 2) for _ in range(m + 1)]
        gc = [rpoly(r, 2) for _ in range(n + 1)]
        fc[-1] = gc[-1] = sp.Integer(3)
        if which in ("f", "both"):
            fc[-1] = sp.Integer(0)
        if which in ("g", "both"):
            gc[-1] = sp.Integer(0)
        T = sylv_det(fc, gc)
        fl, gl = [cpoly(c, r) for c in fc], [cpoly(c, r) for c in gc]
        Ds = bounds(fl, gl, r)
        R = elim(T, r)
        K = need_K(fl, gl, 1, R, r, Ds)
        res_case(f"formal_{which}_r{r}m{m}n{n}", r, fl, gl, 1, R, K, "true",
                 f"top coefficient of {which} identically 0; Res = {'0' if T == 0 else 'nonzero'}")
        if T != 0:
            res_case(f"formal_{which}_r{r}m{m}n{n}_neg", r, fl, gl, -1, R, K, "false", "sign flipped")
    # composite modulus M = 2^128 - 1 (divisible by 3, 5, 17, ...)
    fc = [sp.Integer(c) for c in (2, 7, 3)]
    gc = [sp.Integer(c) for c in (5, 1, 1, 4)]
    T = sylv_det(fc, gc)
    fl, gl = [cpoly(c, 0) for c in fc], [cpoly(c, 0) for c in gc]
    res_case("compositeM_ok", 0, fl, gl, 1, elim(T, 0), 128, "true", f"M = 2^128 - 1 composite, Res = {T}")
    res_case("compositeM_pert", 0, fl, gl, 1, elim(T + 1, 0), 128, "false", "Res + 1, composite M")
    gc3 = [sp.Integer(c) for c in (5, 1, 1, 3)]   # lc 3 divides M: F shares a factor with M
    T3 = sylv_det(fc, gc3)
    res_case("compositeM_lc3", 0, fl, [cpoly(c, 0) for c in gc3], 1, elim(T3, 0), 128, "false",
             f"lc(g) = 3 | M: gcd(F, M) != 1 (completeness only), Res = {T3}")
    res_case("smallK", 0, fl, gl, 1, elim(T, 0), 5, "false", "M = 31 below the range bound")


# ------------------------------------------------------------------ 7b

def dense(e):
    e = sp.expand(e)
    return [int(c) for c in reversed(sp.Poly(e, X[0]).all_coeffs())] if e != 0 else []


def mulz(G, S):
    if not G or not S:
        return [] if not G else [0] * 0
    out = [0] * (len(G) + len(S) - 1)
    for i, a in enumerate(G):
        for j, b in enumerate(S):
            out[i + j] += a * b
    return out


def mulZL(G, S):   # the checker's product: [] if G = [], else length |G| + |S| - 1 (|S| >= 1), or |G| if S = []
    if not G:
        return []
    if not S:
        return [0] * len(G)
    return mulz(G, S)


def coprime_case(name, p, G1, S1, G2, S2, expect, why, P1=None, P2=None):
    P1 = mulZL(G1, S1) if P1 is None else P1
    P2 = mulZL(G2, S2) if P2 is None else P2
    def el(P):
        return "[" + ", ".join(f"({zl(c)}, [{nl(k)}])" for k, c in enumerate(P)) + "]"
    def zs(l):
        return "[" + ", ".join(zl(c) for c in l) + "]"
    L.append(f"def {name} : CoprimeCert where\n  p := {p}\n  P1 := {el(P1)}\n  P2 := {el(P2)}\n  G1 := {zs(G1)}\n"
             f"  G2 := {zs(G2)}\n  S1 := {zs(S1)}\n  S2 := {zs(S2)}\n")
    EX.append(f"example : coprimeCheck {name} = {expect} := by decide +kernel")
    LOG.append(f"{name}: expect {expect} ({why})")


def coprime_q(S1, S2):
    x = X[0]
    a = sum(c * x ** i for i, c in enumerate(S1))
    b = sum(c * x ** i for i, c in enumerate(S2))
    if sp.expand(a) == 0 and sp.expand(b) == 0:
        return False
    g = sp.gcd(sp.Poly(a, x, domain="QQ"), sp.Poly(b, x, domain="QQ"))
    return g.degree() == 0


def kind7b():
    x = X[0]
    for i, p in enumerate([65521, 7, 3, 65521, 5]):
        while True:
            S1 = dense(sum(rng.randint(-9, 9) * x ** k for k in range(4)) + rng.choice([1, 2, 4]) * x ** 4)
            S2 = dense(sum(rng.randint(-9, 9) * x ** k for k in range(5)))
            if S1[-1] % p and S2:
                break
        G1, G2 = dense(x ** 2), dense((x - 3) * x)
        truth = coprime_q(S1, S2)
        coprime_case(f"cop{i}_p{p}", p, G1, S1, G2, S2, "true" if truth else "false",
                     f"coprime over Q: {truth} (a 'false' here for a coprime pair is completeness only)")
        h = dense(rng.choice([1, 2, 3]) * x + rng.randint(-5, 5))
        A = dense(sum(rng.randint(-5, 5) * x ** k for k in range(3)) + x ** 3)
        B = dense(sum(rng.randint(-5, 5) * x ** k for k in range(3)))
        hS1, hS2 = mulz(h, A), mulz(h, B)
        if hS1[-1] % p:
            coprime_case(f"common{i}_p{p}", p, G1, hS1, G2, hS2, "false", "common factor h over Q")
    # common factor, lc(S2) divisible by p (S2 drops degree mod p)
    p = 7
    h, A, B = dense(2 * x + 1), dense(x ** 2 + 3), dense((7 * x + 1) * (x - 2))
    coprime_case("common_lcS2_0modp", p, [1], mulz(h, A), [1], mulz(h, B), "false",
                 "common factor 2x+1; lc(S2) = 14 = 0 mod 7")
    # S2 = 0
    coprime_case("S2zero_S1const", 65521, [1], [5], [1, 1], [0, 0, 0], "true", "S1 = 5 a unit, S2 = 0")
    coprime_case("S2zero_S1lin", 65521, [1], [5, 1], [1], [0, 0], "false", "S1 = x+5, S2 = 0: gcd S1")
    coprime_case("S2empty_S1const", 65521, [2], [-3], [7], [], "true", "S1 = -3, S2 = []: coprime")
    # S1 with trailing zero (lc as stored = 0)
    coprime_case("S1trail0", 65521, [1], [1, 1, 0], [1], [2, 1], "false", "stored lc of S1 is 0 (guard)")
    # lc(S1) divisible by p although coprime
    coprime_case("lcS1_0modp", 7, [1], [1, 7], [1], [2, 1], "false", "lc(S1) = 7 = 0 mod p (guard; completeness)")
    # composite p
    coprime_case("p15", 15, [1], [1, 1], [1], [2, 1], "false", "p = 15 not prime")
    # product mismatch: P2 not equal G2 S2
    S1, S2 = [1, 0, 1], [2, 1]
    P2bad = mulZL([1], S2)
    P2bad[0] += 1
    coprime_case("prod_bad", 65521, [1], S1, [1], S2, "false", "P2 != G2 S2", P2=P2bad)
    # P1 with a trailing zero coefficient as stored (zero top term): lists differ, conservative reject
    coprime_case("P1_zero_top", 65521, [1], S1, [1], S2, "false", "P1 stored with an extra zero top term",
                 P1=mulZL([1], S1) + [0])


# ------------------------------------------------------------------ 8a

W, SH = 72, 49


def pack(p, ncols, rows, rowSel, omit):
    N = ncols - len(omit)
    kept = [j for j in range(ncols) if j not in omit]
    out = []
    for k, i in enumerate(rowSel):
        R = ((k + 1) * 40503) % p
        for col, v in rows[i]:
            if col in omit:
                continue
            R += (v % p) << ((N - kept.index(col)) * W)
        out.append(R)
    return out


def steps(p, N, k, ln, rows):
    mu = (1 << SH) // p
    MQ = ((1 << (W - SH)) - 1) * (((1 << ((N + 1) * W)) - 1) // ((1 << W) - 1))
    for _ in range(k):
        piv, out = None, []
        for R in rows:
            h, T = R >> (ln * W), R & ((1 << (ln * W)) - 1)
            if h % p == 0:
                out.append(T)
            elif piv is None:
                piv = (h, T)
            else:
                V = piv[0] * T + (2 * p - h) * piv[1]
                out.append(V - (((V * mu) >> SH) & MQ) * p)
        if piv is None:
            return None
        rows, ln = out, ln - 1
    return rows


def minor_case(name, p, ncols, rows, rowSel, omit, cps, expect, why):
    rl = "[" + ", ".join("[" + ", ".join(f"({nl(j)}, {zl(v)})" for j, v in r) + "]" for r in rows) + "]"
    cs = "[" + ", ".join(f"({s}, [{', '.join(nl(x) for x in l)}])" for s, l in cps) + "]"
    L.append(f"def {name} : MinorCert where\n  p := {p}\n  ncols := {ncols}\n  rows := {rl}\n  rowSel := {rowSel}\n"
             f"  omitCols := {omit}\n  cps := {cs}\n")
    segs = " && ".join(f"minorSeg {name} {k}" for k in range(len(cps) + 1))
    EX.append(f"example : (minorHead {name} && {segs}) = {expect} := by decide +kernel")
    LOG.append(f"{name}: expect {expect} ({why})")


def kind8a():
    for t, p in enumerate([65521, 32771, 65519, 65521]):
        assert sp.isprime(p)
        nr, nc = 8, 7
        A = [[rng.choice([0, 0, rng.randint(-10 ** 7, 10 ** 7), p, -2 * p]) for _ in range(nc)] for _ in range(nr)]
        rowSel = sorted(rng.sample(range(nr), 5))
        omit = sorted(rng.sample(range(nc), 2))
        kept = [j for j in range(nc) if j not in omit]
        for i in rowSel:
            for j in kept:
                if A[i][j] == 0 and rng.random() < 0.5:
                    A[i][j] = rng.randint(-50, 50)
        A[rowSel[0]][kept[0]] = 3 * p   # first head 0 mod p: pivot search
        rows = [[(j, A[i][j]) for j in range(nc) if A[i][j]] for i in range(nr)]
        sub = sp.Matrix([[A[i][j] for j in kept] for i in rowSel])
        ok = sub.det() % p != 0
        packed = pack(p, nc, rows, rowSel, omit)
        N = len(kept)
        cp1 = steps(p, N, 1, N, packed)
        cp2 = steps(p, N, 2, N - 1, cp1) if cp1 is not None else None
        cps = [(1, cp1), (2, cp2)] if cp2 is not None else []
        minor_case(f"minor{t}", p, nc, rows, rowSel, omit, cps, "true" if ok else "false",
                   f"det mod p = {sub.det() % p}, {len(cps)} checkpoints")
        if cps:
            bad = [(1, cp1), (2, [cp2[0] + 1] + cp2[1:])]
            minor_case(f"minor{t}_badcp", p, nc, rows, rowSel, omit, bad, "false", "checkpoint 2, first row + 1")
            bad2 = [(2, cp1), (1, cp2)]
            minor_case(f"minor{t}_badsteps", p, nc, rows, rowSel, omit, bad2, "false", "step counts swapped")
        # singular mod p: last selected row := first selected row + p * random
        A2 = [list(r) for r in A]
        for j in range(nc):
            A2[rowSel[-1]][j] = A2[rowSel[0]][j] + p * rng.randint(-3, 3)
        rows2 = [[(j, A2[i][j]) for j in range(nc) if A2[i][j]] for i in range(nr)]
        sub2 = sp.Matrix([[A2[i][j] for j in kept] for i in rowSel])
        assert sub2.det() % p == 0
        minor_case(f"minor{t}_sing", p, nc, rows2, rowSel, omit, [], "false", "two rows equal mod p")
    # integer-singular although the omitted columns differ
    p = 65521
    A = [[1, 2, 3, 4], [2, 4, 6, 9], [0, 1, 0, 5]]
    rows = [[(j, v) for j, v in enumerate(r) if v] for r in A]
    minor_case("intsing", p, 4, rows, [0, 1, 2], [3], [], "false", "rows 0, 1 proportional on kept columns 0..2")
    minor_case("intsing_omit0", p, 4, rows, [0, 1, 2], [0], [], "true",
               f"kept columns 1..3: det = {sp.Matrix([[2,3,4],[4,6,9],[1,0,5]]).det()}")
    # duplicate column in a selected row (entryOf would sum): packing must reject
    rows_dup = [[(0, 1), (0, 1), (1, 1)], [(0, 1), (1, 3)]]
    minor_case("dupcol", p, 2, rows_dup, [0, 1], [], [], "false", "selected row with column 0 twice")
    # unselected row with garbage (unsorted, column >= ncols): irrelevant
    rows_g = [[(0, 1), (1, 1)], [(5, 7), (0, 2), (0, 9)], [(0, 1), (1, 3)]]
    minor_case("garbage_unsel", p, 2, rows_g, [0, 2], [], [], "true", "unselected row 1 is garbage; det = 2")
    # selected row with a column >= ncols
    rows_o = [[(0, 1), (1, 1), (2, 5)], [(0, 1), (1, 3)]]
    minor_case("colout", p, 2, rows_o, [0, 1], [], [], "false", "selected row with column 2 >= ncols")
    # rowSel not ascending
    minor_case("rowsel_desc", p, 2, [[(0, 1), (1, 1)], [(0, 1), (1, 3)]], [1, 0], [], [], "false", "rowSel descending")
    # p out of range / composite
    minor_case("p_small", 65537 - 65537 + 30011, 2, [[(0, 1)], [(1, 1)]], [0, 1], [], [], "false", "p = 30011 < 2^15")
    minor_case("p_comp", 65535, 2, [[(0, 1)], [(1, 1)]], [0, 1], [], [], "false", "p = 65535 composite")
    # N = 0
    minor_case("empty", p, 2, [[(0, 1)]], [], [0, 1], [], "true", "0 x 0 minor, det 1")


# ------------------------------------------------------------------ 8b

def det_case(name, K, mat, d, expect, why):
    ms = "[" + ", ".join("[" + ", ".join(zl(c) for c in r) + "]" for r in mat) + "]"
    L.append(f"def {name} : DetCert where\n  K := {K}\n  mat := {ms}\n  det := {zl(d)}\n")
    EX.append(f"example : detCheck {name} = {expect} := by decide +kernel")
    LOG.append(f"{name}: expect {expect} ({why})")


def kind8b():
    for t, (N, K) in enumerate([(1, 31), (2, 31), (3, 61), (4, 61), (5, 89), (3, 11), (3, 23), (3, 29)]):
        Mod = 2 ** K - 1
        fac = sorted(sp.factorint(Mod)) if not sp.isprime(Mod) else []
        cmax = 3 if K == 11 else 9
        mat = [[rng.choice([0, rng.randint(-cmax, cmax)]) for _ in range(N)] for _ in range(N)]
        if fac and K > 11:
            mat[0][0] = fac[0]   # head shares a factor with M: pivot search must skip row 0
        d = int(sp.Matrix(mat).det())
        bound = factorial(N) * max([abs(x) for r in mat for x in r] + [0]) ** N + abs(d)
        exp_ok = bound < Mod
        det_case(f"det{t}_N{N}_K{K}", K, mat, d, "true" if exp_ok else "false",
                 f"det = {d}, M = 2^{K}-1 {'prime' if not fac else 'composite ' + str(fac)}; range ok {exp_ok}")
        det_case(f"det{t}_N{N}_K{K}_p1", K, mat, d + 1, "false", "det + 1")
        if d != 0:
            det_case(f"det{t}_N{N}_K{K}_neg", K, mat, -d, "false", "det negated")
    perm = [[0, 0, 2], [0, 3, 0], [5, 0, 0]]   # odd permutation, pivot search at every step
    det_case("perm3", 31, perm, -30, "true", "anti-diagonal: det = -30")
    det_case("perm3_neg", 31, perm, 30, "false", "sign")
    perm4 = [[0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1], [1, 0, 0, 0]]
    det_case("perm4", 31, perm4, int(sp.Matrix(perm4).det()), "true", f"cyclic: det = {sp.Matrix(perm4).det()}")
    det_case("perm4_neg", 31, perm4, -int(sp.Matrix(perm4).det()), "false", "sign")
    det_case("detEmpty", 31, [], 1, "true", "0 x 0, det 1")
    det_case("detEmpty0", 31, [], 0, "false", "0 x 0, det 0 claimed")
    det_case("ragged", 31, [[1, 2], [3]], -2, "false", "row of length 1")
    det_case("singular", 31, [[1, 2], [2, 4]], 0, "false", "det 0: no pivot in column 1 (completeness only)")


kind7a()
kind7b()
kind8a()
kind8b()
L.append("end\n")
(HERE / "indep_tests.lean").write_text("\n".join(L + EX) + "\n")
(HERE / "indep_cases.txt").write_text("\n".join(LOG) + "\n")
print(len(EX), "kernel checks written")
