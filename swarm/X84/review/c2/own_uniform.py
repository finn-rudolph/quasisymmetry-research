"""Referee's own frozen-speed check of the affine forced tie for arbitrary speed (X84 balanced_affine.md, first part).

e is a constant of the differentiation (E = e D), substituted by t^p afterwards. q = sqrt(t), L = e/t, X = e x / q,
U = e Dc, V = e Dd (units), z = e^2 D^2 c, n = 16 U V - L (U + V) - w4 X^2 with w4 = omF - 4 (so omF is a function
of the coordinates and E omF = 0 is checked). L is kept as an indeterminate coefficient.
A raw monomial t^i x^a with total jet order j becomes q^(2i + a + 2l) L^l X^a prod(e^k D^k), l = j0 - a - j, where j0
is the row's largest a + j; the row is then divided by its least power of q.
Checks: (i) every row's q^0 part vanishes for every L; (ii) the (n, z) minor of W30, W31; (iii) the augmented
first-order determinant with the regular part of H30 vanishes identically in L; (iv) the q^2 coefficient of the regular
H30 at L = 0 after the normal solve; (v) the Laurent part of H30.
"""
import sys
import time
from flint import fmpq
from own_lib import TR, raw_table, solve_linear, solve_normals, PROFILES


def main():
    order = 3
    params = [p for p in PROFILES if p != "omF"] + ["L", "Y", "Y3"]
    r = TR(["c", "d", "U", "V", "X"], {"q": 1, "n": 1, "z": 1}, params, order)
    g = r.g
    q, c, d, U, V, X, n, z, L = (g[s] for s in ("q", "c", "d", "U", "V", "X", "n", "z", "L"))
    w4X2 = 16 * U * V - L * (U + V) - n            # w4 X^2
    prof = {p: g[p] for p in PROFILES if p != "omF"}
    prof["omF"] = r.red(4 + w4X2 * g["iX"] ** 2)
    field = {}

    def put(k, v):
        field[k] = r.red(v)
        if k in r.units:
            field["i" + k] = r.red(-field[k] * g["i" + k] ** 2)

    def E(f):
        out = r.zero
        for k, v in field.items():
            if v != 0:
                df = f.derivative(k)
                if df != 0:
                    out += r.red(df * v)
        return r.red(out)

    s = c + d
    Hs = g["hF"] + 2 * g["b"] * q**2 * (c - d) - g["b"] ** 2 * q**4
    put("q", q * (L * q**2 * s - q * X))
    put("L", -2 * L * (L * q**2 * s - q * X))
    put("X", -L * q**2 * s * X + L**2 * q**3 * Hs)
    put("c", U)
    put("d", V)
    put("U", z)
    put("V", g["Y"])
    put("z", g["Y3"])

    def set_n():
        EW = 16 * (field["U"] * V + U * field["V"]) - field["L"] * (U + V) - L * (field["U"] + field["V"])
        put("n", EW - 2 * w4X2 * field["X"] * g["iX"])
    set_n()

    def jets(kmax):
        J = {}
        for nm, f in (("c", c), ("d", d)):
            cur = f
            for k in range(kmax + 1):
                J[f"{nm}{k}"] = cur
                cur = E(cur)
        return J

    def row(name, J):
        tab = raw_table(name)
        j0 = max(a + j for i, a, j, jm, pm, co in tab)
        pw = [2 * i + a + 2 * (j0 - a - j) for i, a, j, jm, pm, co in tab]
        s0 = min(pw)
        out = r.zero
        for (i, a, j, jm, pm, co), sp in zip(tab, pw):
            if sp - s0 > order:
                continue
            val = co * q ** (sp - s0) * L ** (j0 - a - j) * X ** a
            for v, e in pm:
                val = r.red(val * prof[v] ** e)
            for v, e in jm:
                for _ in range(e):
                    val = r.red(val * J[v])
            out += r.red(val)
        return r.red(out), s0, [(i, a, j, pm) for (i, a, j, jm, pm, co), sp in zip(tab, pw) if sp == s0]

    Y0, a0 = solve_linear(r, row("C3", jets(3))[0], "Y")
    print("C3 pivot on e^2 D^2 d:", a0, flush=True)
    put("V", Y0)
    set_n()
    Y3, a3 = solve_linear(r, row("W11", jets(3))[0], "Y3")
    print("W11 pivot on e^3 D^3 c:", a3, flush=True)
    put("z", Y3)
    set_n()
    J = jets(6)
    assert row("C3", J)[0] == 0 and row("W11", J)[0] == 0
    assert E(prof["omF"]) == 0
    rows = {}
    for k in ("W30", "W31", "H30"):
        f, s0, lowest = row(k, J)
        rows[k] = f
        print(k, "least q-power monomials (i, a, j, profile):", lowest[:4], "...", len(lowest), flush=True)
        print("  q^0 part at n = z = 0:", r.subs(r.coeff(f, "q", 0), {"n": r.zero, "z": r.zero}), flush=True)
    # Laurent monomials: h = i - i0 + l < 0 relative to the pure-jet face (i0, a = 0, j = j0); computed here
    tab = raw_table("H30")
    j0 = max(a + j for i, a, j, jm, pm, co in tab)
    i0 = min(i for i, a, j, jm, pm, co in tab if a == 0 and j == j0)
    lau = [(i, a, j, jm, pm, co) for i, a, j, jm, pm, co in tab if i - i0 + (j0 - a - j) < 0]
    print("H30 raw monomials with h < 0 (i, a, j, jets, profiles, coeff):", lau, flush=True)
    s_face = 2 * i0
    part = r.zero
    for i, a, j, jm, pm, co in lau:
        val = co * q ** (2 * i + a + 2 * (j0 - a - j) - s_face) * L ** (j0 - a - j) * X ** a
        for v, e in pm:
            val = r.red(val * prof[v] ** e)
        for v, e in jm:
            for _ in range(e):
                val = r.red(val * J[v])
        part += r.red(val)
    part = r.red(part)
    Kc = r.red(2 * g["lFG"] + prof["omF"] * g["omG"])
    print("Laurent part of H30:", part.factor() if len(part) < 30 else part, flush=True)
    print("  equals -(4/3) K q L X^3 with K = 2 lFG + omF omG:", r.red(part + fmpq(4, 3) * Kc * q * L * X**3) == 0,
          flush=True)
    Hreg = r.red(rows["H30"] - part)
    origin = {"q": r.zero, "n": r.zero, "z": r.zero}
    for k, f in (("W30", rows["W30"]), ("W31", rows["W31"]), ("Hreg", Hreg)):
        print(k, "at q=n=z=0:", r.subs(f, origin), flush=True)
    M = [[r.subs(f.derivative(u), origin) for u in ("n", "z", "q")] for f in (rows["W30"], rows["W31"], Hreg)]
    minor = r.red(M[0][0] * M[1][1] - M[0][1] * M[1][0])
    print("(n, z) minor of W30, W31:", minor.factor(), flush=True)
    aug = r.red(M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1]) - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
                + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))
    print("augmented 3x3 determinant (identically in L):", aug, flush=True)
    # second order at L = 0
    at0 = {"L": r.zero}
    W30, W31, H0 = (r.subs(f, at0) for f in (rows["W30"], rows["W31"], Hreg))
    sol, det = solve_normals(r, [W30, W31], ["n", "z"])
    print("normal determinant at L = 0:", det, flush=True)
    Hs_ = r.subs(H0, sol)
    print("regular H30 after the normal solve, at L = 0: q^1 coefficient", r.coeff(Hs_, "q", 1), flush=True)
    print("regular H30 after the normal solve, at L = 0: q^2 coefficient", r.coeff(Hs_, "q", 2), flush=True)
    print("complete", flush=True)


if __name__ == "__main__":
    t0 = time.time()
    main()
    print("time", round(time.time() - t0, 1), "s")
