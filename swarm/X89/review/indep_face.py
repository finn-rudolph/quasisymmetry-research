"""X89 referee: own implementation of the collision analysis at q (proof.md sections 4-5) at rational profiles.

Rows: the second exporter (indep_rows.py, from X88's raw.py), chart a=1, radial line (1,C0,D0)/z, each row
multiplied by C0*D0 (X89's printed normalization). Algebra elements p + q x with x^2 = s0 + s1 x. Unknowns
v=(v0,v1), eta=(e0,e1), (s0,s1). The 6x6 Jacobian at the base point (v=-x, eta=x, x^2=0) is computed here by
extracting the linear part of the residual map (not from X89's dual-number columns). Weight-graded Newton steps
with weights (wz, wh). Then A_i + B_i x = rem_i / h, the norm F of A_1 + B_1 x and the minors D_1j.
Checks the printed face polynomials of verify.txt at the given profiles (k != 0: weights (4,5); k = 0: (2,3)).
Usage: indep_face.py CASE C0 D0 [CASE C0 D0 ...]
"""
import sys
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

from flint import fmpq, fmpq_mat, fmpq_mpoly_ctx

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from indep_rows import rows as export  # noqa: E402
from indep_checks import CASES, DEG, SDEG, PROF, gk, profval  # noqa: E402

PARAMS = ("g", "k", "b", "hF", "hFF", "hFFF", "hFFFF", "omG", "lFF", "lGG", "mFFF", "mFFG", "mGGG")


def set_ctx(params):
    global CTX, Z, H, ZERO, ONE, PAR
    CTX = fmpq_mpoly_ctx.get(("z", "h", *params))
    Z, H = CTX.gens()[:2]
    PAR = dict(zip(params, CTX.gens()[2:]))
    ZERO, ONE = CTX.constant(0), CTX.constant(1)


set_ctx(())


def F(x):
    x = Fraction(x)
    return fmpq(x.numerator, x.denominator)


def line_rows(R, case, C0, D0):
    vals = {p: Fraction(x) for p, x in CASES[case].items()}
    out = []
    for i, row in enumerate(R):
        acc = defaultdict(lambda: defaultdict(Fraction))
        for (T, C, Dd, a, u, v, e, *prof), co in row.items():
            pv = profval(prof, vals)
            if not pv:
                continue
            vd = a + u + v + 2 * e
            zz = SDEG[i] - (T + C + Dd) - vd
            assert zz >= 0
            acc[(u, v, e)][(zz, DEG[i] - vd)] += Fraction(int(co.p), int(co.q)) * Fraction(C0) ** C * \
                Fraction(D0) ** Dd * pv
        out.append({m: CTX.from_dict({k: F(c) for k, c in d.items() if c}) for m, d in acc.items()})
    return out


def line_rows_symbolic(R, C0, D0, kzero):
    """Profiles symbolic: omF = 4 + g, lFG = (k - omF omG)/2, mFGG = b - omF lGG (k = 0 if kzero)."""
    set_ctx(tuple(p for p in PARAMS if not (kzero and p == "k")))
    img = {p: PAR[p] for p in PROF if p in PAR}
    img["omF"] = 4 + PAR["g"]
    kk = ZERO if kzero else PAR["k"]
    img["lFG"] = (kk - img["omF"] * img["omG"]) / 2
    img["mFGG"] = PAR["b"] - img["omF"] * img["lGG"]
    cache = {}

    def pval(prof):
        if prof not in cache:
            v = ONE
            for p, e in zip(PROF, prof):
                if e:
                    v *= img[p] ** e
            cache[prof] = v
        return cache[prof]
    out = []
    for i, row in enumerate(R):
        acc = defaultdict(lambda: ZERO)
        for (T, C, Dd, a, u, v, e, *prof), co in row.items():
            vd = a + u + v + 2 * e
            zz = SDEG[i] - (T + C + Dd) - vd
            hz = DEG[i] - vd
            c = co * F(Fraction(C0) ** C * Fraction(D0) ** Dd)
            acc[(u, v, e)] += c * pval(tuple(prof)) * Z ** zz * H ** hz
        out.append({m: p for m, p in acc.items() if p})
    return out


class Solver:
    def __init__(self, rows, wz, wh, top):
        self.rows, self.wz, self.wh, self.top = rows, wz, wh, top

    def cut(self, p, n):
        return CTX.from_dict({m: c for m, c in zip(p.monoms(), p.coeffs()) if self.wz * m[0] + self.wh * m[1] <= n})

    def part(self, p, n):
        return CTX.from_dict({m: c for m, c in zip(p.monoms(), p.coeffs()) if self.wz * m[0] + self.wh * m[1] == n})

    def residual(self, vals, n, which):
        (v0, v1), (e0, e1), (s0, s1) = vals

        def mul(a, b):
            p, q = a
            r, s = b
            qs = self.cut(q * s, n)
            return self.cut(p * r + qs * s0, n), self.cut(p * s + q * r + qs * s1, n)
        powx, powv, powe = [(ONE, ZERO)], [(ONE, ZERO)], [(ONE, ZERO)]
        out = {}
        for i in which:
            A = B = ZERO
            for (u, v, e), c in self.rows[i].items():
                c = self.cut(c, n)
                if not c:
                    continue
                for lst, base, k in ((powx, (ZERO, ONE), u), (powv, (v0, v1), v), (powe, (e0, e1), e)):
                    while len(lst) <= k:
                        lst.append(mul(lst[-1], base))
                m = mul(mul(powx[u], powv[v]), powe[e])
                A += self.cut(m[0] * c, n)
                B += self.cut(m[1] * c, n)
            out[i] = (self.cut(A, n), self.cut(B, n))
        return out

    def jacobian(self, pivots):
        """6x6 linear part of (v0,v1,e0,e1,s0,s1) -> (A_i,B_i)_pivots at z=h=0, by polynomial extraction."""
        ctxe = fmpq_mpoly_ctx.get(("y0", "y1", "y2", "y3", "y4", "y5"))
        y = ctxe.gens()
        # constant (z^0 h^0) parts of the rows as polynomials in u,v,e
        base = [(-0 * y[0] + y[0], -1 + y[1]), (y[2], 1 + y[3])]
        s0, s1 = y[4], y[5]
        cols = []
        for i in pivots:
            # multiply in k[y][x]/(x^2 - s1 x - s0), keep terms of y-degree <= 1
            def lin(p):
                return ctxe.from_dict({m: c for m, c in zip(p.monoms(), p.coeffs()) if sum(m) <= 1})

            def mul(a, b):
                p, q = a
                r, s = b
                qs = lin(q * s)
                return lin(p * r + qs * s0), lin(p * s + q * r + qs * s1)
            A = B = ctxe.constant(0)
            for (u, v, e), c in self.rows[i].items():
                zero_ex = (0,) * CTX.nvars()
                c0 = c.coeffs()[c.monoms().index(zero_ex)] if zero_ex in c.monoms() else 0
                if not c0:
                    continue
                m = (ctxe.constant(1), ctxe.constant(0))
                for _ in range(u):
                    m = mul(m, (ctxe.constant(0), ctxe.constant(1)))
                for _ in range(v):
                    m = mul(m, (base[0][0], base[0][1]))
                for _ in range(e):
                    m = mul(m, (base[1][0], base[1][1]))
                A += m[0] * c0
                B += m[1] * c0
            for p in (A, B):
                d = dict(zip(p.monoms(), p.coeffs()))
                assert d.get((0,) * 6, 0) == 0, "base point does not solve the pivot rows"
                cols.append([d.get(tuple(int(j == k) for j in range(6)), fmpq(0)) for k in range(6)])
        return fmpq_mat(cols)

    def solve(self, pivots):
        J = self.jacobian(pivots)
        assert J.det() != 0
        Ji = J.inv()
        vals = [(ZERO, -ONE), (ZERO, ONE), (ZERO, ZERO)]
        for n in range(1, self.top + 1):
            r = self.residual(vals, n, pivots)
            vec = []
            for i in pivots:
                for p in r[i]:
                    assert self.cut(p, n - 1) == 0
                    vec.append(self.part(p, n))
            flat = [vals[0][0], vals[0][1], vals[1][0], vals[1][1], vals[2][0], vals[2][1]]
            for j in range(6):
                flat[j] -= sum((Ji[j, k] * vec[k] for k in range(6)), ZERO)
            vals = [(flat[0], flat[1]), (flat[2], flat[3]), (flat[4], flat[5])]
        rem = self.residual(vals, self.top, range(24))
        for i in pivots:
            assert rem[i] == (ZERO, ZERO)
        AB = {}
        for i, (a, b) in rem.items():
            if i in pivots:
                continue
            for p in (a, b):
                assert all(m[1] >= 1 for m in p.monoms())
            AB[i] = (a // H if a else ZERO, b // H if b else ZERO)
        return vals, AB


def face_terms(p, wz, wh):
    d = defaultdict(dict)
    for m, c in zip(p.monoms(), p.coeffs()):
        d[wz * m[0] + wh * m[1]][tuple(int(x) for x in m)] = c
    w0 = min(d)
    return w0, d[w0]


P1 = [fmpq(81, 16), fmpq(1058599010304, 245), fmpq(42245543994977157120, 49)]
Q1 = [fmpq(-14487026688, 35), fmpq(-533313500219965440, 7)]
P0 = {(3, 5): ["99029*g**4 + 84084*g**3 - 12348*g**2",
               "80945424000*g**3 - 17472672000*g**2 + 17556134400*g - 2656281600",
               "5543607361536000*g**2 + 4108229458329600*g - 294320082124800",
               "413166673754062848000*g + 34797869427326976000", "5069465279397258854400000"],
      (2, 3): ["176792*g**4 + 104370*g**3 - 11025*g**2",
               "17566956288*g**3 - 1215448416*g**2 + 2879634240*g - 419126400",
               "238690414559232*g**2 + 132720701313024*g - 4700390446080",
               "2413133950759206912*g + 284467571074400256", "5253456367599665283072"]}
Q0 = {(3, 5): ["41636*g**3 - 86184*g**2 + 39753*g - 5670", "-2815856280*g**2 - 1375516080*g + 476357760",
               "62755654348800 - 202892389401600*g", "-28638333665280000"],
      (2, 3): ["1053248*g**3 - 2162160*g**2 + 993825*g - 141750",
               "-11397814272*g**2 - 5226004224*g + 1855846080", "37796780556288 - 125137339416576*g",
               "-14778540453003264"]}


def proportional(d1, d2):
    keys = set(d1) | set(d2)
    if set(d1) != set(d2):
        return None
    k0 = next(iter(keys))
    lam = d1[k0] / d2[k0]
    return lam if all(d1[k] == lam * d2[k] for k in keys) else None


def run_case(R, case, C0, D0):
    g, k = gk(case)
    pos = (C0, D0)
    if k != 0:
        wz, wh, fw, dw = 4, 5, 40, 35
    else:
        wz, wh, fw, dw = 2, 3, 24, 21
    rows = line_rows(R, case, C0, D0)
    s = Solver(rows, wz, wh, fw + wh)
    vals, AB = s.solve((0, 3, 6))
    (s0, s1) = vals[2]
    A1, B1 = AB[1]
    Fn = s.cut(A1 * A1 + A1 * B1 * s1 - B1 * B1 * s0, fw)
    Dm = {j: s.cut(A1 * b - B1 * a, dw) for j, (a, b) in AB.items() if j != 1}
    wF, fF = face_terms(Fn, wz, wh)
    print(f"case {case} (g,k)=({g},{k}) line (1,{C0},{D0}) weights ({wz},{wh}): lowest weight of F {wF}", flush=True)
    if k != 0:
        kk = F(k)
        pred = {(10 - 5 * j, 4 * j): P1[j] * kk ** (2 - j) for j in range(3)}
        print("   F face == k^2 P(H^4/k) (printed P):", wF == 40 and fF == {m: c for m, c in pred.items() if c},
              flush=True)
        wD, fD = face_terms(Dm[2], wz, wh)
        predD = {(5 - 5 * j, 3 + 4 * j): Q1[j] * kk ** (1 - j) for j in range(2)}
        print("   D12 lowest weight", wD, "face == H^3 k Q(H^4/k):", wD == 35 and fD == predD, flush=True)
    else:
        gg = F(g)
        if pos not in P0:
            return
        Pc = [F(eval(c, {"g": Fraction(g)})) for c in P0[pos]]
        Qc = [F(eval(c, {"g": Fraction(g)})) for c in Q0[pos]]
        predF = {(12 - 3 * j, 2 * j): Pc[j] for j in range(5) if Pc[j]}
        lam = proportional(fF, predF) if wF == 24 else None
        print("   F face at weight 24 proportional to printed P(H^2,g):", lam is not None, "factor", lam, flush=True)
        Dstar = 20 * Dm[2] - 9 * Dm[4] + 9 * Dm[7]
        wD, fD = face_terms(Dstar, wz, wh)
        predD = {(9 - 3 * j, 1 + 2 * j): Qc[j] for j in range(4) if Qc[j]}
        lamD = proportional(fD, predD) if wD == 21 else None
        print("   D* = 20 D12 - 9 D14 + 9 D17: lowest weight", wD, "face proportional to H Q(H^2,g):",
              lamD is not None, "factor", lamD, flush=True)
        for j in (2, 4, 7):
            wj, fj = face_terms(Dm[j], wz, wh)
            print(f"   D1{j}: lowest weight {wj}, {len(fj)} face terms", flush=True)
        if g == 0:
            b10 = {int(m[0]): c for m, c in zip(B1.monoms(), B1.coeffs()) if m[1] == 0}
            print("   g=k=0: B1(z,0) coefficients", {e: str(c) for e, c in sorted(b10.items())},
                  "; A_i(z,0)=0 for all i:", all(all(m[1] >= 1 for m in a.monoms()) for a, b in AB.values()),
                  flush=True)


def face_poly(p, wz, wh):
    w0, d = face_terms(p, wz, wh)
    return w0, CTX.from_dict(d)


def run_symbolic(R, C0, D0, kzero):
    import time
    t0 = time.time()
    rows = line_rows_symbolic(R, C0, D0, kzero)
    wz, wh, fw, dw = (2, 3, 24, 21) if kzero else (4, 5, 40, 35)
    s = Solver(rows, wz, wh, fw + wh)
    vals, AB = s.solve((0, 3, 6))
    (s0, s1) = vals[2]
    A1, B1 = AB[1]
    Fn = s.cut(A1 * A1 + A1 * B1 * s1 - B1 * B1 * s0, fw)
    Dm = {j: s.cut(A1 * b - B1 * a, dw) for j, (a, b) in AB.items() if j != 1}
    g = PAR["g"]
    tag = f"symbolic profiles, line (1,{C0},{D0}), weights ({wz},{wh}), {'k = 0' if kzero else 'k free'}"
    if not kzero:
        k = PAR["k"]
        wF, fF = face_poly(Fn, wz, wh)
        pred = sum((P1[j] * k ** (2 - j) * H ** (4 * j) * Z ** (10 - 5 * j) for j in range(3)), ZERO)
        wD, fD = face_poly(Dm[2], wz, wh)
        predD = sum((Q1[j] * k ** (1 - j) * H ** (3 + 4 * j) * Z ** (5 - 5 * j) for j in range(2)), ZERO)
        print(f"{tag}: lowest weight of F {wF}, face == k^2 P(H^4/k): {wF == 40 and fF == pred}; "
              f"lowest weight of D12 {wD}, face == H^3 k Q(H^4/k): {wD == 35 and fD == predD}  "
              f"[{time.time()-t0:.0f}s]", flush=True)
        return
    pos = (C0, D0)
    Pp = sum((eval(c, {"g": g}) * H ** (2 * j) * Z ** (12 - 3 * j) for j, c in enumerate(P0[pos])), ZERO)
    Qp = sum((eval(c, {"g": g}) * H ** (1 + 2 * j) * Z ** (9 - 3 * j) for j, c in enumerate(Q0[pos])), ZERO)
    wF, fF = face_poly(Fn, wz, wh)
    lamF = fF.coeffs()[0] / dict(zip(Pp.monoms(), Pp.coeffs()))[fF.monoms()[0]]
    Dstar = 20 * Dm[2] - 9 * Dm[4] + 9 * Dm[7]
    wD, fD = face_poly(Dstar, wz, wh)
    lamD = fD.coeffs()[0] / dict(zip(Qp.monoms(), Qp.coeffs()))[fD.monoms()[0]]
    others = [w for w in (face_poly(Dm[j], wz, wh) for j in (2, 4, 7))]
    nuis = [any(sum(m[2:]) != m[2] for m in f.monoms()) for _, f in others]
    print(f"{tag}: lowest weight of F {wF}, face == {lamF} * P(H^2,g) printed: {wF == 24 and fF == lamF * Pp}; "
          f"D* = 20 D12 - 9 D14 + 9 D17: lowest weight {wD}, face == {lamD} * H Q(H^2,g) printed: "
          f"{wD == 21 and fD == lamD * Qp}; single D12, D14, D17 faces involve profiles other than g: {nuis}",
          flush=True)
    b = {tuple(int(x) for x in m): c for m, c in zip(B1.monoms(), B1.coeffs()) if m[0] == 3 and m[1] == 0}
    b0 = {m: c for m, c in b.items() if m[2] == 0}
    print(f"   B1: z^3 h^0 coefficient at g = 0: {[(m[2:], str(c)) for m, c in b0.items()]}; A_i(z,0) at g = 0 "
          f"vanish for all i: {all(all(m[1] >= 1 or m[2] >= 1 for m in a.monoms()) for a, _ in AB.values())}"
          f"  [{time.time()-t0:.0f}s]", flush=True)


def main():
    R = export(None, log=lambda s: None)
    args = sys.argv[1:]
    if args and args[0] == "symbolic":
        for C0, D0, kz in ((3, 5, False), (3, 5, True), (2, 3, True)):
            run_symbolic(R, C0, D0, kz)
        return
    for j in range(0, len(args), 3):
        run_case(R, args[j], int(args[j + 1]), int(args[j + 2]))


if __name__ == "__main__":
    main()
