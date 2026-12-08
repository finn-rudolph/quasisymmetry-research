"""M160-a referee: the lane's slice screening (dxi5/slice.sing) on the rows of a second exporter.

Rows 0-8 come from swarm/X89/review/indep_rows.py (X88's lane engine raw.py, section K = 1, delta = 1, charged
derivatives D + m(a - 2c)), cached by review/indep9.py; not from M148's files and not through the lane's Dx.
Charged and plain derivatives generate the same ideal (triangular, unit diagonal), so V(rows 0-8) is the lane's.

For a profile (random integers mod P from a seed, or the Q = 0 family's profile) and a line L in (t, c, d)-space,
Singular std of rows 0-8 restricted to L, with the guard t c d w = 1 (the chart). Reports dim (-1 = empty).
Control on the same line: rows 0, 3, 6 and two random linear forms in (a, u, v, e): expected finite and nonempty
(vdim > 0), so the set-up does not produce (1) by itself.

Usage: dxi5_indep.py P SEED LINE [q0]
  LINE = cd:A:B (c = A, d = B fixed, t free) | tc:A:B | td:A:B | rand (a random line t0 + al s, c0 + be s, d0 + ga s)
"""
import random
import sys
import time
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm" / "M160" / "review"))
import indep9  # noqa: E402
from qslib import singular  # noqa: E402

PROF = "hF hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG".split()


def modq(x, P):
    from fractions import Fraction
    x = Fraction(x)
    return x.numerator * pow(x.denominator, -1, P) % P


def profile(seed, q0, P):
    rnd = random.Random(1000 + seed)
    vals = {n: rnd.randint(-30, 30) or 1 for n in PROF}
    if q0:   # X73's Q = 0 family (M160 dom/q0_family.py; delta = 1 here)
        vals.update(hF=0, hFF=0, hFFF=0, omF="17/4", omG=0, lFG=0, mFFG=0, lFF="-73/16", mFFF="317/32")
        vals["mFGG"] = -5 * vals["lGG"]
    return vals, [modq(vals[n], P) for n in PROF]


def specialise(row, pv, P):
    acc = defaultdict(int)
    for key, (p, q) in row.items():
        T, C, D, a, u, v, e, *ex = key
        c = p * pow(q, -1, P)
        for x, k in zip(pv, ex):
            if k:
                c = c * pow(x, k, P)
        acc[(T, C, D, a, u, v, e)] = (acc[(T, C, D, a, u, v, e)] + c) % P
    acc = {k: c for k, c in acc.items() if c}
    mT, mC, mD = (min(k[j] for k in acc) for j in range(3))
    names = "tcdauve"
    terms = []
    for k, c in acc.items():
        k = (k[0] - mT, k[1] - mC, k[2] - mD) + k[3:]
        mono = "*".join(f"{names[j]}^{k[j]}" for j in range(7) if k[j])
        terms.append(f"{c}*{mono}" if mono else str(c))
    return "+".join(terms), len(acc)


def main():
    P, seed, line = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    q0 = len(sys.argv) > 4 and sys.argv[4] == "q0"
    vals, pv = profile(seed, q0, P)
    print("profile (delta = 1):", vals, flush=True)
    t0 = time.time()
    R = indep9.get_rows()[:9]
    rows = [specialise(r, pv, P) for r in R]
    print(f"rows 0-8 specialised mod {P}: term counts {[n for _, n in rows]} [{time.time()-t0:.0f}s]", flush=True)
    rnd = random.Random(2000 + seed)
    if line == "rand":
        t0_, c0, d0, al, be, ga = (rnd.randint(1, P - 1) for _ in range(6))
        img = f"{t0_}+{al}*s, {c0}+{be}*s, {d0}+{ga}*s"
        guard = f"({t0_}+{al}*s)*({c0}+{be}*s)*({d0}+{ga}*s)*w-1"
    else:
        tag, A, B = line.split(":")
        A, B = int(A), int(B)
        img = {"cd": f"s, {A}, {B}", "tc": f"{A}, {B}, s", "td": f"{A}, s, {B}"}[tag]
        guard = "s*w-1"
    print("line (t, c, d) =", img, flush=True)

    def lin():
        return "+".join(f"{rnd.randint(1, P - 1)}*{x}" for x in "auve") + f"+{rnd.randint(1, P - 1)}"
    src = [f"ring A = {P}, (t,c,d,a,u,v,e), dp;"]
    src += [f"poly r{i} = {txt};" for i, (txt, _) in enumerate(rows)]
    src += [f"ring B = {P}, (s,w,a,u,v,e), dp;",
            f"map L = A, {img}, a, u, v, e;",
            "ideal I = " + ", ".join(f"L(r{i})" for i in range(9)) + ";",
            "int i; for (i = 1; i <= 9; i++) { if (I[i] == 0) { printf(\"row %s vanishes on the line\", i-1); } }",
            f"poly g = {guard};",
            "int t0 = timer;",
            "ideal G = std(I + ideal(g));",
            "printf(\"rows 0-8 + guard: dim %s, vdim %s, %s s\", dim(G), vdim(G), timer - t0);",
            f"poly l1 = {lin()}; poly l2 = {lin()};",
            "t0 = timer;",
            "ideal C = std(ideal(I[1], I[4], I[7], l1, l2, g));",
            "printf(\"control rows 0, 3, 6 + two random linear forms in (a,u,v,e) + guard: dim %s, vdim %s, %s s\", "
            "dim(C), vdim(C), timer - t0);"]
    res = singular.run("\n".join(src), timeout=900, max_rss_gb=1.6, cores="8-11")
    print(res.summary())
    print("\n".join(l for l in res.output.splitlines() if not l.startswith("QSLIB_END")))
    if not res.ok:
        print("FAILED", res.reason, res.error_lines[:5])
        raise SystemExit(3)


if __name__ == "__main__":
    main()
