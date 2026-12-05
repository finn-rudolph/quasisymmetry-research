"""Referee check (X87 session 2), two passes in M23's engine lineage: the level-6 k^4 unit at a bounded pole.

Pass A (symbolic germ): PoleEngine of m23_pole.py with every germ coefficient x1..x7, l1..l7 symbolic (odd powers
included), jet-weight cut 7 (exact for weight <= 7), the pivot constants b02, c30, j2, I4 symbolic and the other lower
profile constants random rationals.  All coefficients of Q2, C32, Q3 at scaled orders 0..6 are solved by unit pivots.
This finds which germ coefficients are free and checks that the odd ones vanish.

Pass B (exact numeric germ): the free germ coefficients get random rationals, the pivots their solved values in Q(J);
the rows through level 6 are computed exactly (no truncation) with e40, e31, e22 symbolic.  The level-5 rows at scaled
orders 0..6 are solved, the level-6 rows are checked to vanish at scaled orders 0..5, and their k^4 coefficients are
compared with X87's formulas (bounded.md) and with 12 [k^4]C52 + 18 J [k^4]C53 = nu^3.

Usage: swarm/sw run X87 swarm/X87/review/s2/m23_pole2.py --r -1/2 --nu 3/2 --seed 1
"""
import argparse
import random
import sys
import time

sys.path.insert(0, "swarm/X87/review/s2")
from flint import fmpq  # noqa: E402
from m23_pole import PoleEngine, Solver, ROWS  # noqa: E402
from m23_laurent_compare import LOWER  # noqa: E402

PIV_A = ["b02", "c30", "j2", "I4", "c03"]   # c03: kept symbolic to satisfy the unsolved Q3 equation afterwards
PIV_B = ["e40", "e31", "e22"]


def q(s):
    return fmpq(*map(int, s.split("/"))) if "/" in s else fmpq(int(s))


def as_pair(E, p):
    """element a + b J of Q(J) (constant polynomial) -> (a, b)."""
    iJ = E.idx["J"]
    a = b = fmpq(0)
    for m, c in p.to_dict().items():
        assert all(d == 0 for i, d in enumerate(m) if i != iJ), p
        if m[iJ] == 0:
            a = c
        else:
            b = c
    return (a, b)


def build(E, levels, t0):
    E.setB()
    E.first_order()
    rows = {}
    for m in range(2, levels + 1):
        c, ode = E.level(m)
        for j in range(2, m):
            rows["C%d%d" % (m, j)] = c[j]
        rows["Q%d" % m] = ode
        print("  level %d built, %.0fs, terms %s" % (m + 1, time.time() - t0, [len(rows[s]) for s in ROWS[m]]),
              flush=True)
    return rows


def residue_mode(E, rows, r, nu):
    """level-5 and level-6 rows at scaled orders 0..4 on the numeric germ; X87's h^2 formulas (bounded_residues.txt)."""
    J = E.g["J"]
    lane = {"C42": -fmpq(4, 5) * nu ** 3 * (r + 1) ** 2 * (2 * r + 1),
            "C43": -fmpq(4, 15) * J * nu ** 3 * (r + 1) ** 2 * (2 * r + 1),
            "Q4": -fmpq(4, 5) * nu ** 4 * (r + 1) ** 2 * (2 * r - 3) * (2 * r + 1),
            "C52": fmpq(2, 15) * nu ** 5 * (r + 1) ** 2 * (2 * r + 1) * (16 * r ** 3 + 20 * r ** 2 - 24 * r - 9),
            "C53": fmpq(2, 45) * J * nu ** 5 * (r + 1) ** 2 * (2 * r - 1) * (2 * r + 1) * (32 * r + 13),
            "C54": -fmpq(1, 45) * nu ** 5 * (r + 1) ** 2 * (2 * r + 1) * (26 * r + 1),
            "Q5": fmpq(8, 15) * nu ** 6 * (r + 1) ** 2 * (2 * r + 1) * (32 * r ** 4 - 56 * r ** 3 + 10 * r ** 2 + 15 * r + 2)}
    allok = True
    for s in ["C42", "C43", "Q4", "C52", "C53", "C54", "Q5"]:
        m = int(s[1])
        lowz = all(E.power(rows[s], 2 * m - j).is_zero() for j in range(4))
        val = E.power(rows[s], 2 * m - 4)
        ok = lowz and E.red0(val - lane[s]).is_zero()
        allok &= ok
        print("  %s: scaled 0..3 zero %s; scaled 4 = %s; lane h^2 formula %s" % (s, lowz, val, "MATCH" if ok else "DIFFER"),
              flush=True)
    print("  RESIDUES_MATCH" if allok else "  RESIDUE_MISMATCH", flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--r", default="-1/2")
    ap.add_argument("--nu", default="3/2")
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--deg", type=int, default=7)
    ap.add_argument("--upper", action="store_true", help="pass B: the 8 level-6 constants symbolic")
    ap.add_argument("--zero", default="", help="comma list of free germ coefficients set to 0 instead of random")
    ap.add_argument("--S", type=int, default=6, help="scaled order of the lower equations (4: residue mode)")
    o = ap.parse_args()
    t0 = time.time()
    rr, nn = q(o.r), q(o.nu)
    rnd = random.Random(o.seed)
    rat = lambda: fmpq(rnd.randint(-60, 60), rnd.randint(1, 17))
    fixed = {c: rat() for c in LOWER if c not in PIV_A + PIV_B}
    print("r = %s, nu = %s, seed %d; random constants %s" % (rr, nn, o.seed, {c: str(v) for c, v in fixed.items()}),
          flush=True)

    # ---------------- pass A
    print("pass A: symbolic germ to T^%d, weight cut %d, levels <= 4" % (o.deg, o.deg), flush=True)
    EA = PoleEngine(rr, nn, o.deg, o.deg, None, o.deg, upper=False, fixed=dict(fixed, e40=0, e31=0, e22=0))
    rows = build(EA, 3, t0)
    odd = [s for s in EA.alljets if int(s[1:]) % 2]
    order = odd + ["b02", "l2", "c30", "j2", "l4", "I4", "l6", "x6", "x2", "x4"]
    order = [s for s in order if s in EA.idx] + [s for s in EA.alljets if s not in order]
    if o.S == 7:
        order = [s for s in order if s != "l3"]   # r = -1: keep the resonant odd jet l3 free
    sol = Solver(EA, order)
    z = EA.red((EA.tau - EA.g["I2"]) * EA.nui)
    for e in (2, 1):
        print("  z pole k^%d: %s" % (e, sol.impose("z_k%d" % e, EA.power(z, e))), flush=True)
    regular = True
    for j in range(o.S + 1):
        for s in ["Q2", "C32", "Q3"]:
            m = int(s[1])
            raw = EA.power(rows[s], 2 * m - j)
            regular &= EA.weight(raw) <= j
            print("  scaled %d %s: %s" % (j, s, sol.impose("%s_s%d" % (s, j), raw)), flush=True)
    print("  pass A pivots:", sol.pivots, flush=True)
    for lab, v in sol.pivots:
        if v in odd:
            print("  odd jet %s = %s" % (v, sol.val[v]), flush=True)
    print("  unsolved:", [(lab, len(p)) for lab, p in sol.left], flush=True)
    for lab, p in sol.left:
        if len(p) < 12:
            print("    %s = %s" % (lab, p), flush=True)
    print("  pass A coefficients at scaled order j have jet weight <= j:", regular, flush=True)
    pivoted = {v for lab, v in sol.pivots}
    free = [s for s in EA.alljets if s not in pivoted]
    print("  free germ coefficients:", free, flush=True)
    fv = {s: (fmpq(0) if s in o.zero.split(",") else rat()) for s in free}
    print("  random values:", {s: str(v) for s, v in fv.items()}, flush=True)
    sub = [EA.ctx.constant(fv[n]) if n in fv else EA.g[n] for n in EA.names]
    left = [(lab, EA.red0(p.compose(*sub))) for lab, p in sol.left]
    ic = EA.idx["c03"]
    for lab, p in left:
        if p.degrees()[ic] == 1 and sol.val["c03"] == EA.g["c03"]:
            a = p.derivative(ic)
            c03 = EA.red0(-(p - EA.g["c03"] * a) * sol.unit_inverse(a))
            print("  %s solved for c03 at the random point: c03 = %s" % (lab, c03), flush=True)
            sub[ic] = c03
            break
    for n in PIV_A:
        if n not in pivoted and sub[EA.idx[n]] == EA.g[n]:
            sub[EA.idx[n]] = EA.ctx.constant(rat())
            print("  unpivoted constant %s set to %s" % (n, sub[EA.idx[n]]), flush=True)
    val = {n: EA.red0(sol.val[n].compose(*sub)) for n in EA.alljets + PIV_A}
    jetvals = {n: as_pair(EA, val[n]) for n in EA.alljets}
    consts = dict(fixed)
    consts.update({n: as_pair(EA, val[n]) for n in PIV_A})
    left = [(lab, EA.red0(p.compose(*sub))) for lab, p in sol.left]
    print("  unsolved pass-A equations at the random point:", [(lab, str(p)[:80]) for lab, p in left], flush=True)
    Zsym = sol.image(EA.power(z, 0))
    Z = as_pair(EA, EA.red0(Zsym.compose(*sub)))
    print("  Z = %s = %s" % (Zsym, Z), flush=True)

    # ---------------- pass B
    print("pass B: exact numeric germ, e40, e31, e22 symbolic, levels <= 6", flush=True)
    EB = PoleEngine(rr, nn, o.deg, o.deg, None, None, upper=o.upper, fixed=consts, jetvals=jetvals)
    rows = build(EB, 5, t0)
    solB = Solver(EB, PIV_B)
    zB = EB.red((EB.tau - EB.g["I2"]) * EB.nui)
    assert all(EB.power(zB, e).is_zero() for e in (1, 2)), "z unbounded"
    ok_low = True
    if o.S < 6:
        residue_mode(EB, rows, rr, nn)
        print("done %.0fs" % (time.time() - t0))
        return
    if o.S == 7:
        # r = -1: X87's odd-jet identity 5 [t^7](h^4 C42) + 4 nu [t^7](h^3 Q3) = -6 J nu^3 l3 (bounded_one.py)
        for j in range(7):
            for s in ["C42", "C43", "Q4"]:
                solB.impose("%s_s%d" % (s, j), EB.power(rows[s], 2 * int(s[1]) - j))
        print("  pass B pivots:", solB.pivots, " unsolved:", [(lab, str(p)[:60]) for lab, p in solB.left], flush=True)
        J, nu = EB.g["J"], EB.nu
        a = solB.image(EB.power(rows["Q3"], 6 - 7))
        b = solB.image(EB.power(rows["C42"], 8 - 7))
        l3 = EB.ctx.constant(jetvals["l3"][0]) + EB.ctx.constant(jetvals["l3"][1]) * J
        print("  [k^-1]Q3 = %s, [k^1]C42 = %s, l3 = %s" % (a, b, l3), flush=True)
        comb = EB.red0(5 * b + 4 * nu * a + 6 * J * nu ** 3 * l3)
        print("  5 [k]C42 + 4 nu [k^-1]Q3 + 6 J nu^3 l3 =", comb, " ->", "MATCH" if comb.is_zero() else "DIFFER")
        print("done %.0fs" % (time.time() - t0))
        return
    for j in range(7):
        for s in ["Q2", "C32", "Q3", "C42", "C43", "Q4"]:
            m = int(s[1])
            res = solB.impose("%s_s%d" % (s, j), EB.power(rows[s], 2 * m - j))
            if m < 4:
                ok_low &= res == "0"
            if res != "0":
                print("  scaled %d %s: %s" % (j, s, res), flush=True)
    print("  pass B pivots:", solB.pivots, " unsolved:", [(lab, str(p)[:60]) for lab, p in solB.left], flush=True)
    print("  levels <= 4 at scaled <= 6 vanish on the numeric germ:", ok_low, flush=True)
    out = {}
    for s in ROWS[5]:
        for j in range(7):
            p = solB.image(EB.power(rows[s], 10 - j))
            if j < 6:
                print("  level 6 %s scaled %d: %s" % (s, j, "0" if p.is_zero() else str(p)[:80]), flush=True)
            else:
                out[s] = p
    g, J, nu = EB.g, EB.g["J"], EB.nu
    print("  [k^4] level-6 rows:", {s: str(p) for s, p in out.items()}, flush=True)
    unit = EB.red0(12 * out["C52"] + 18 * J * out["C53"])
    print("  12 [k^4]C52 + 18 J [k^4]C53 = %s ; nu^3 = %s ; equal: %s" % (unit, nu ** 3, (unit - nu ** 3).is_zero()))
    if rr != fmpq(-1, 2):
        print("done %.0fs" % (time.time() - t0))
        return
    Zp = EB.ctx.constant(Z[0]) + EB.ctx.constant(Z[1]) * J
    D = EB.red0(J * g["b11"] + 6 * nu * g["I2"] + 2 * g["b20"] + 12 * nu ** 2 * Zp + g["pp"])
    expect = {"C52": nu ** 3 * D / 12, "C53": J * nu ** 3 * (D - 1) / 18,
              "C54": -nu ** 3 * (D - 2) / 72, "Q5": -nu ** 4 * (4 * D + 5) / 18}
    for s in ROWS[5]:
        print("  lane formula [k^4]%s: %s" % (s, "MATCH" if EB.red0(out[s] - expect[s]).is_zero() else "DIFFER"),
              flush=True)
    print("done %.0fs" % (time.time() - t0))


if __name__ == "__main__":
    main()
