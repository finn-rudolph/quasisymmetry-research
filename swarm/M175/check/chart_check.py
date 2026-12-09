"""Test of QS.ChartIdentities (lean/QS/Statements/ChartIdentities.lean) at random exact points: the stored jet rows
(lean/QS/Data/JetRows*.lean, read from the Lean files) against the frozen derivation D and rows R_0..R_3 of (T*_4)
(lean/QS/Data/TStar4.lean, read by the loader of swarm/M171/check/convention_check.py).

Jets of a curve with (L2) and its barred form (barred symbols independent), C3 = 0 and W11 = 0 on an interval:
  free data at a point: K, Kbar, g, gbar, Q, Qbar, Q', Qbar' (Gaussian rationals), eta, 13 rational constants;
  delta := K gbar - Kbar g;
  d/ds acts on the symbols of the rows by K' = g - 2 Kbar Q, Kbar' = gbar - 2 K Qbar, g' = h_F K - 2 gbar Q,
    gbar' = h_F Kbar - 2 g Qbar, Q_j' = Q_{j+1}, Qbar_j' = Qbar_{j+1};
  C3 = 0 and eta give Q_2, Qbar_2; (d/ds)^(j-2) C3 = 0 and (d/ds)^(j-3) W11 = 0 give Q_j, Qbar_j for j = 3..6
    (each pair of equations is affine in the two new jets; this is checked).
Then, with P = QS.chartPoint(K, Kbar, g, Q, Qbar, Q', Qbar', Q_2, Qbar_2):
  (1) P' = D(P) in the seven components (P' computed from the jets by the rules above)
  (2) the frozen rows R_0, R_1, R_2, R_3 at P against the stored rows H03, W12, W21, H04 at the jets: the quotient
      R_j(P) / row_j(jets) is printed, and tested against the unit found (a constant times a power of K): so the
      four stored rows vanish along the curve if and only if R_0..R_3 vanish at P.
Negative controls: the same with one convention changed must fail.

Run: swarm/sw run M175 swarm/M175/check/chart_check.py
"""
import importlib.util
import random
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm/M171/check"))
import convention_check as cc171  # noqa: E402  (M171's file: first on the path)
from convention_check import C  # noqa: E402

_spec = importlib.util.spec_from_file_location("m175_convention_check",
                                               Path(__file__).resolve().parent / "convention_check.py")
cc = importlib.util.module_from_spec(_spec)      # this lane's file of the same name: for its loader of the rows
_spec.loader.exec_module(cc)

CONSTS = "hF hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG".split()
I_, K_, KB, U0, UB0, G_, GB = range(7)
HF = 7


def qi(j):
    return 20 + 2 * j


def qbi(j):
    return 21 + 2 * j


def mono(*idx):
    m = 0
    for i in idx:
        m += 1 << (8 * i)
    return m


def padd(p, q, s=1):
    r = dict(p)
    for m, c in q.items():
        v = r.get(m, 0) + s * c
        if v:
            r[m] = v
        else:
            r.pop(m, None)
    return r


def pmul(p, q):
    r = {}
    for m1, c1 in p.items():
        for m2, c2 in q.items():
            m = m1 + m2
            v = r.get(m, 0) + c1 * c2
            if v:
                r[m] = v
            else:
                r.pop(m, None)
    return r


def rule(i):
    """d/ds of the symbol x_i, a polynomial in the symbols."""
    Kp = {mono(G_): Fraction(1), mono(KB, qi(0)): Fraction(-2)}
    Kbp = {mono(GB): Fraction(1), mono(K_, qbi(0)): Fraction(-2)}
    if i == K_:
        return Kp
    if i == KB:
        return Kbp
    if i == U0:
        return pmul({mono(U0, U0): Fraction(-1)}, Kp)
    if i == UB0:
        return pmul({mono(UB0, UB0): Fraction(-1)}, Kbp)
    if i == G_:
        return {mono(HF, K_): Fraction(1), mono(GB, qi(0)): Fraction(-2)}
    if i == GB:
        return {mono(HF, KB): Fraction(1), mono(G_, qbi(0)): Fraction(-2)}
    if i >= 20:
        return {mono(i + 2): Fraction(1)}
    return {}


def dds(p):
    out = {}
    for m, c in p.items():
        i, mm = 0, m
        while mm:
            e = mm & 255
            if e:
                r = rule(i)
                if r:
                    rest = m - (1 << (8 * i))
                    for m2, c2 in r.items():
                        k = rest + m2
                        v = out.get(k, 0) + c * e * c2
                        if v:
                            out[k] = v
                        else:
                            out.pop(k, None)
            mm >>= 8
            i += 1
    return out


def ev(p, x):
    cache = {}

    def power(i, e):
        if (i, e) not in cache:
            r = x[i]
            for _ in range(e - 1):
                r = r * x[i]
            cache[(i, e)] = r
        return cache[(i, e)]
    total = C(Fraction(0), Fraction(0))
    for m, c in p.items():
        prod = C(Fraction(c), Fraction(0))
        i = 0
        while m:
            e = m & 255
            if e:
                prod = prod * power(i, e)
            m >>= 8
            i += 1
        total = total + prod
    return total


def stored(rows, name):
    terms, den = rows[name]
    return {m: Fraction(c, den) for c, m in terms}


def run_point(rng, rows, tables, derivs, control=None, verbose=True):
    out = []
    say = out.append
    ok = True
    zero = C(Fraction(0), Fraction(0))

    def check(label, value):
        nonlocal ok
        good = value == zero
        ok = ok and good
        say(f"    {'ok  ' if good else 'FAIL'} {label}" + ("" if good else f": {value}"))

    def rnd():
        while True:
            z = C(Fraction(rng.randint(-4, 4)), Fraction(rng.randint(-4, 4)))
            if z != zero:
                return z
    frq = lambda: Fraction(rng.randint(-5, 5), rng.randint(1, 3))
    K, Kb, g, gb, Q0, Qb0, Q1, Qb1 = (rnd() for _ in range(8))
    eta = C(frq(), frq())
    cs = {k: frq() for k in CONSTS}
    dl = K * gb - Kb * g
    if dl == zero:
        return None
    x = [C(Fraction(0), Fraction(1)), K, Kb, K.inv(), Kb.inv(), g, gb] + [C(cs[k], Fraction(0)) for k in CONSTS] \
        + [zero] * 16
    x[qi(0)], x[qbi(0)], x[qi(1)], x[qbi(1)] = Q0, Qb0, Q1, Qb1

    def solve_pair(eqs, j):
        """The two equations are affine in (Q_j, Qbar_j): solve."""
        nonlocal ok
        base = list(x)
        vals = []
        for (qa, qb) in ((0, 0), (1, 0), (0, 1), (1, 1)):
            base[qi(j)], base[qbi(j)] = C(Fraction(qa), Fraction(0)), C(Fraction(qb), Fraction(0))
            vals.append([ev(e, base) for e in eqs])
        sol = None
        rows_ = []
        for n in range(len(eqs)):
            f0, f1, f2, f3 = (vals[k][n] for k in range(4))
            a, b = f1 - f0, f2 - f0
            if f3 != f0 + a + b:
                ok = False
                say(f"    FAIL equation {n} for jets {j} is not affine")
            rows_.append((a, b, zero - f0))
        if len(eqs) == 2:
            (a1, b1, r1), (a2, b2, r2) = rows_
            det = a1 * b2 - a2 * b1
            if det == zero:
                return False
            sol = ((r1 * b2 - r2 * b1) / det, (a1 * r2 - a2 * r1) / det)
        return rows_, sol

    # Q_2, Qbar_2: C3 = 0 and eta = (Q_2/Q - Qbar_2/Qbar)/2
    (rw,), _ = solve_pair([derivs["C3"][0]], 2)
    a1, b1, r1 = rw                                   # a1 Q2 + b1 Qb2 = r1;  Q2/Q0 - Qb2/Qb0 = 2 eta
    a2, b2, r2 = Q0.inv(), zero - Qb0.inv(), eta * 2
    det = a1 * b2 - a2 * b1
    if det == zero:
        return None
    x[qi(2)], x[qbi(2)] = (r1 * b2 - r2 * b1) / det, (a1 * r2 - a2 * r1) / det
    for j in range(3, 7):
        res = solve_pair([derivs["C3"][j - 2], derivs["W11"][j - 3]], j)
        if res is False:
            return None
        x[qi(j)], x[qbi(j)] = res[1]
    check("C3 = 0 at the jets", ev(derivs["C3"][0], x))
    check("W11 = 0 at the jets", ev(derivs["W11"][0], x))
    Qs = [x[qi(j)] for j in range(7)]
    Qbs = [x[qbi(j)] for j in range(7)]
    if control == "Q', Qbar' exchanged":
        Qs[1], Qbs[1] = Qbs[1], Qs[1]
    # ---- the chart point QS.chartPoint and its derivative along the curve
    half = Fraction(1, 2)
    Kp, Kbp = g - Kb * Qs[0] * 2, gb - K * Qbs[0] * 2
    gp = K * cs["hF"] - gb * Qs[0] * 2
    P = dict(t=(K * Kb).inv(), c=Qs[0] * Kb / K, d=Qbs[0] * K / Kb, a=g / K, u=Qs[1] / Qs[0], v=Qbs[1] / Qbs[0],
             e=(Qs[2] / Qs[0] - Qbs[2] / Qbs[0]) * half)
    if control == "eta sign":
        P["e"] = zero - P["e"]
    dP = dict(t=zero - (Kp * Kb + K * Kbp) / (K * Kb * K * Kb),
              c=Qs[1] * Kb / K + Qs[0] * Kbp / K - Qs[0] * Kb * Kp / (K * K),
              d=Qbs[1] * K / Kb + Qbs[0] * Kp / Kb - Qbs[0] * K * Kbp / (Kb * Kb),
              a=gp / K - g * Kp / (K * K),
              u=Qs[2] / Qs[0] - Qs[1] * Qs[1] / (Qs[0] * Qs[0]),
              v=Qbs[2] / Qbs[0] - Qbs[1] * Qbs[1] / (Qbs[0] * Qbs[0]),
              e=(Qs[3] / Qs[0] - Qs[2] * Qs[1] / (Qs[0] * Qs[0])
                 - Qbs[3] / Qbs[0] + Qbs[2] * Qbs[1] / (Qbs[0] * Qbs[0])) * half)
    if control == "delta sign":
        dl = zero - dl
    z = [P[k] for k in "tcdauve"] + [P["t"].inv(), P["c"].inv(), P["d"].inv(), dl] + [C(cs[k], Fraction(0)) for k in CONSTS]
    conv = lambda q: C(q, Fraction(0))
    for k in "tcdauve":
        check(f"(1) P' = D(P), component {k if k != 'e' else 'eta'}", cc171.table_eval(tables["D_" + k], z, conv) - dP[k])
    # ---- (2) the rows
    units = {"R0_Xi": ("H03", lambda: C(Fraction(6), Fraction(0)) / (K * K * K)),
             "R1_W12": ("W12", None), "R2_W21": ("W21", None), "R3_H04": ("H04", None)}
    info = {}
    for rname, (mine, unit) in units.items():
        Rv = cc171.table_eval(tables[rname], z, conv)
        mv = ev(stored(rows, mine), x)
        if mv == zero:
            return None
        info[rname] = (Rv / mv, K, Kb)
    if verbose:
        print("\n".join(out))
    return ok, info


def main():
    rows = cc.load_rows()
    tables = cc171.load_tables()
    derivs = {}
    for name, n in (("C3", 5), ("W11", 4)):
        ds = [stored(rows, name)]
        for _ in range(n - 1):
            ds.append(dds(ds[-1]))
        derivs[name] = ds
        print(f"{name} and its s-derivatives: {[len(d) for d in ds]} terms")
    rng = random.Random(175)
    results, infos = [], []
    n = 0
    while n < 4:
        r = run_point(rng, rows, tables, derivs)
        if r is None:
            continue
        n += 1
        print(f"== point {n}: {'all ok' if r[0] else 'FAILED'}")
        results.append(r[0])
        infos.append(r[1])
    # the units: R_j(P) = u_j * row_j(jets); try u_j = q * K^a * Kbar^b with small integers a, b
    print("== (2) the quotients R_j(P) / row_j(jets)")
    good_units = True
    for rname in ("R0_Xi", "R1_W12", "R2_W21", "R3_H04"):
        found = None
        for a in range(-8, 9):
            for b in range(-8, 9):
                vals = []
                for inf in infos:
                    rho, K, Kb = inf[rname]
                    v = rho
                    for _ in range(abs(a)):
                        v = v * K if a < 0 else v / K
                    for _ in range(abs(b)):
                        v = v * Kb if b < 0 else v / Kb
                    vals.append(v)
                if all(v == vals[0] for v in vals):
                    found = (a, b, vals[0])
                    break
            if found:
                break
        if found:
            print(f"    ok   {rname} at P = ({found[2]}) * K^{found[0]} * Kbar^{found[1]} * (the stored row at the jets), "
                  f"at all {len(infos)} points")
        else:
            good_units = False
            print(f"    FAIL {rname}: the quotient is not a constant times K^a Kbar^b; values: "
                  f"{[str(inf[rname][0]) for inf in infos]}")
    print()
    print("negative controls (each must FAIL):")
    neg = []
    for control in ("Q', Qbar' exchanged", "eta sign", "delta sign"):
        rng2 = random.Random(175)
        r = None
        while r is None:
            r = run_point(rng2, rows, tables, derivs, control=control, verbose=False)
        print(f"  control '{control}': {'passes (!)' if r[0] else 'fails'}")
        neg.append(r[0])
    print()
    if all(results) and good_units and not any(neg):
        print("ALL CHECKS PASS; every negative control fails")
        return 0
    print("CHECK FAILED")
    return 1


if __name__ == "__main__":
    sys.exit(main())
