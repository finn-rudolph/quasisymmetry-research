"""X89 referee: own cross-checks on the rows of the second exporter (indep_rows.py, from X88's raw.py).

Modes
  boundary            velocity boundary b_i(a,u,v,eta,G) with symbolic positions (single-unit check), the five
                      X89 syzygies sum A_i b_i = 0, the 3x3 matrix at q (rows 0,3,6, G=0) and its determinant,
                      the g=k=0 first-h identity at q (all positions symbolic).
  closed C0 D0        closed fibre z=0 at direction (1,C0,D0): Singular degree of the corrected scheme on the cover,
                      local lengths of J0, I0:h, I0:h^2, I0:h^3 at p_v, p_u, q (local ordering ds).
  branch CASE         p_v and p_u at a fixed rational position and profile CASE: local lengths of I:h^j and the
                      four-jet dimensions (Singular, ds).
  line CASE C0 D0     q on the radial line (1,C0,D0)/z, chart a=1, ring (u,v,e,h,z) ds: dim and vdim of I:h.
Singular through qslib.singular.run (fail-closed). Characteristic 0 unless CHAR is set in the environment.
"""
import os
import sys
import time
from collections import defaultdict
from fractions import Fraction
from math import comb
from pathlib import Path

from flint import fmpq, fmpq_mpoly_ctx, fmpq_mat

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from indep_rows import rows as export  # noqa: E402
from qslib import singular  # noqa: E402

PROF = "hF hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG".split()
D0 = (4, 5, 5, 6, 6, 6, 6, 6)       # X88 table, velocity degree
B0 = (8, 8, 7, 11, 10, 9, 8, 7)     # X88 table, state degree
NU = (2, 1, 0, 3, 2, 1, 0, -1)      # boundary position unit t^nu c d
DEG = [D0[i // 3] + i % 3 for i in range(24)]
SDEG = [B0[i // 3] + i % 3 for i in range(24)]
CHAR = int(os.environ.get("CHAR", "0"))
LOG = []


def say(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    LOG.append(s)


def F(x):
    return fmpq(Fraction(x).numerator, Fraction(x).denominator)


CASES = {
    # g = omF - 4, k = 2 lFG + omF omG
    "rand": dict(zip(PROF, ["3/7", "-2/5", "5/3", "1/2", "7/3", "-4/9", "2/7", "5/11", "-3/4", "6/5", "-1/3", "9/7",
                            "2/9"])),
    "zero": {p: "0" for p in PROF},
}
CASES["hF0"] = dict(CASES["rand"], hF="0")
CASES["g0"] = dict(CASES["rand"], omF="4")                       # g = 0, k != 0
CASES["k0"] = dict(CASES["rand"], lFG=str(-Fraction(CASES["rand"]["omF"]) * Fraction(CASES["rand"]["omG"]) / 2))
CASES["gk0"] = dict(CASES["rand"], omF="4", lFG=str(-2 * Fraction(CASES["rand"]["omG"])))
CASES["gk0hF0"] = dict(CASES["gk0"], hF="0")
CASES["bad35"] = dict(CASES["rand"], omF=str(4 + Fraction(6, 47)))  # k=0, g=6/47: a zero of P(0,g) at (3,5)
CASES["bad35"]["lFG"] = str(-Fraction(CASES["bad35"]["omF"]) * Fraction(CASES["rand"]["omG"]) / 2)
CASES["bad23"] = dict(CASES["rand"], omF=str(4 + Fraction(15, 164)))  # k=0, g=15/164: a zero of P(0,g) at (2,3)
CASES["bad23"]["lFG"] = str(-Fraction(CASES["bad23"]["omF"]) * Fraction(CASES["rand"]["omG"]) / 2)
CASES["curv"] = dict(CASES["rand"], omF="40/9")                  # X73 curvature-end relations
CASES["curv"]["lFG"] = str(-Fraction(40, 9) * Fraction(CASES["rand"]["omG"]) / 2)
CASES["curv"]["mFGG"] = str(-Fraction(CASES["rand"]["lGG"]) * Fraction(40, 9))


def gk(case):
    v = {p: Fraction(x) for p, x in CASES[case].items()}
    return v["omF"] - 4, 2 * v["lFG"] + v["omF"] * v["omG"]


def profval(prof, vals):
    out = Fraction(1)
    for p, k in zip(PROF, prof):
        if k:
            out *= vals[p] ** k
    return out


def to_singular_poly(d, names):
    terms = []
    for ex, c in d.items():
        if c == 0:
            continue
        mono = "*".join(f"{n}^{e}" if e > 1 else n for n, e in zip(names, ex) if e)
        cs = f"({Fraction(c).numerator}/{Fraction(c).denominator})" if Fraction(c).denominator != 1 else \
            f"({Fraction(c).numerator})"
        terms.append(cs + ("*" + mono if mono else ""))
    return "+".join(terms) if terms else "0"


def ideal_text(polys, names, name="I"):
    return f"ideal {name} = " + ",\n".join(to_singular_poly(p, names) for p in polys) + ";"


def run(src, timeout=900, rss=2.0):
    v = singular.run("\n".join(src), timeout=timeout, max_rss_gb=rss)
    say(v.summary())
    if not v.ok:
        say("SINGULAR FAILED", v.reason, v.error_lines[:4])
        sys.exit(3)
    return v.values


# ---------------------------------------------------------------- boundary
def boundary(R):
    """b_i in Q[a,u,v,e,G]; asserts the single position unit t^nu c d after omF = 4 + 16 G t c d."""
    out = []
    for i, row in enumerate(R):
        acc = defaultdict(Fraction)
        for (T, C, Dd, a, u, v, e, *prof), co in row.items():
            if a + u + v + 2 * e != DEG[i]:
                continue
            k = prof[PROF.index("omF")]
            assert sum(prof) == k, "boundary term with a profile other than omF"
            for j in range(k + 1):
                acc[(T + j - NU[i // 3], C + j - 1, Dd + j - 1, a, u, v, e, j)] += \
                    Fraction(int(co.p), int(co.q)) * comb(k, j) * 4 ** (k - j) * 16 ** j
        acc = {m: c for m, c in acc.items() if c}
        assert all(m[:3] == (0, 0, 0) for m in acc), "more than one position monomial"
        out.append({m[3:]: c for m, c in acc.items()})
    return out


def check_boundary(R):
    import json
    B = boundary(R)
    say("boundary: single unit t^nu c d verified for all 24 rows at symbolic positions")
    ctx = fmpq_mpoly_ctx.get(("a", "u", "v", "e", "G"))
    Bp = [ctx.from_dict({m: F(c) for m, c in b.items()}) for b in B]
    rels = json.loads((HERE.parent / "lifts.json").read_text())
    for r in rels:
        s = ctx.constant(0)
        degs = set()
        for i, A, U, V, E, j, n in r:
            s += ctx.from_dict({(A, U, V, E, j): F(n)}) * Bp[i]
            degs.add(DEG[i] + A + U + V + 2 * E)
        assert len(degs) == 1 and s == 0
    say("five lifts.json syzygies vanish on own boundary forms; sizes", [len(r) for r in rels])
    # chart a=1 at G=0: columns P_v, P_e at x=0 and coefficient of x^2 in P(x,-x,x)
    def cols(b):
        pv = pe = q2 = Fraction(0)
        for (a, u, v, e, j), c in b.items():
            if j:
                continue
            dd = u + v + e
            if dd == 1:
                pv += c * v
                pe += c * e
            if dd == 2:
                q2 += c * (-1) ** v
        return [pv, pe, q2]
    M = [cols(B[i]) for i in (0, 3, 6)]
    det = fmpq_mat([[F(x) for x in r] for r in M]).det()
    say("3x3 matrix at q, rows 0,3,6 (normalized boundary, G=0):", [[str(x) for x in r] for r in M], "det", det)
    # boundary at h=0 in chart a=1 vanishes on v=U-x, e=x-U/2, x^2=U x with U=4G/3 (all 24 rows)
    ctx2 = fmpq_mpoly_ctx.get(("x", "G"))
    x, G = ctx2.gens()
    U = G * F("4/3")
    bad = 0
    for b in B:
        val = ctx2.constant(0)
        for (a, u, v, e, j), c in b.items():
            val += F(c) * x ** u * (U - x) ** v * (x - U / 2) ** e * G ** j
        # reduce mod x^2 - U x
        rem = defaultdict(lambda: ctx2.constant(0))
        for (ex, gx), c in zip(val.monoms(), val.coeffs()):
            # x^n = U^(n-1) x for n>=1
            if ex == 0:
                rem[0] += ctx2.from_dict({(0, gx): c})
            else:
                rem[1] += ctx2.from_dict({(0, gx): c}) * U ** (ex - 1)
        bad += any(rem[k] != 0 for k in rem)
    say("boundary rows vanish on the two isolated directions (x^2=Ux, v=U-x, e=x-U/2) for all 24:", bad == 0)
    return B, M


def axis_identity(R, M):
    """g=k=0: h-coefficient of each row at q (a=1,u=v=e=0) plus columns * tangent; tangent from rows 0,3,6."""
    rem = [p for p in PROF if p not in ("omF", "lFG")]
    ctx = fmpq_mpoly_ctx.get(("t", "ti", "c", "ci", "d", "di", *rem))
    g = ctx.gens()
    B = boundary(R)
    cols = []
    rhs = []
    for i, row in enumerate(R):
        acc = defaultdict(Fraction)
        for (T, C, Dd, a, u, v, e, *prof), co in row.items():
            if DEG[i] - (a + u + v + 2 * e) != 1 or u + v + e:
                continue
            pv = dict(zip(PROF, prof))
            c = Fraction(int(co.p), int(co.q)) * 4 ** pv.pop("omF")
            l = pv.pop("lFG")
            c *= (-2) ** l
            pv["omG"] += l
            T, C, Dd = T - NU[i // 3], C - 1, Dd - 1
            key = (max(T, 0), max(-T, 0), max(C, 0), max(-C, 0), max(Dd, 0), max(-Dd, 0),
                   *(pv[p] for p in rem))
            acc[key] += c
        rhs.append(ctx.from_dict({k: F(c) for k, c in acc.items() if c}))
        b = B[i]
        pv_ = pe = q2 = Fraction(0)
        for (a, u, v, e, j), c in b.items():
            if j:
                continue
            dd = u + v + e
            if dd == 1:
                pv_ += c * v
                pe += c * e
            if dd == 2:
                q2 += c * (-1) ** v
        cols.append([F(pv_), F(pe), F(q2)])
    inv = fmpq_mat([cols[i] for i in (0, 3, 6)]).inv()
    tan = [-sum((inv[r, j] * rhs[k] for j, k in enumerate((0, 3, 6))), ctx.constant(0)) for r in range(3)]
    def nrm(p):
        out = defaultdict(lambda: fmpq(0))
        for ex, c in zip(p.monoms(), p.coeffs()):
            ex = list(ex)
            for a, b in ((0, 1), (2, 3), (4, 5)):
                m = min(ex[a], ex[b]); ex[a] -= m; ex[b] -= m
            out[tuple(ex)] += c
        return ctx.from_dict({k: v for k, v in out.items() if v})
    ok = all(nrm(rhs[i] + sum((cols[i][j] * tan[j] for j in range(3)), ctx.constant(0))) == 0 for i in range(24))
    say("g=k=0 first-h identity at q, symbolic positions and remaining profiles: all 24 vanish:", ok,
        "; d s0/dh =", nrm(tan[2]))
    say("  dv0/dh =", nrm(tan[0]))
    say("  de0/dh =", nrm(tan[1]))


# ---------------------------------------------------------------- closed fibre
def state_rows(R, C0, D0_):
    out = []
    for i, row in enumerate(R):
        acc = defaultdict(Fraction)
        for (T, C, Dd, a, u, v, e, *prof), co in row.items():
            vd = a + u + v + 2 * e
            if T + C + Dd + vd == SDEG[i]:
                assert not any(prof)
                acc[(a, u, v, e, DEG[i] - vd)] += Fraction(int(co.p), int(co.q)) * Fraction(C0) ** C * Fraction(D0_) ** Dd \
                    / (Fraction(C0) * Fraction(D0_))
        out.append({m: c for m, c in acc.items() if c})
    return out


def corrected(S):
    import json
    rels = json.loads((HERE.parent / "lifts.json").read_text())
    out = []
    for r in rels:
        acc = defaultdict(Fraction)
        for i, A, U, V, E, j, n in r:
            if j:
                continue
            for (a, u, v, e, h), c in S[i].items():
                acc[(a + A, u + U, v + V, e + E, h)] += n * c
        acc = {m: c for m, c in acc.items() if c}
        assert all(m[4] >= 1 for m in acc)
        out.append({(a, u, v, e, h - 1): c for (a, u, v, e, h), c in acc.items()})
    return out


def cover(p):
    out = defaultdict(Fraction)
    for (a, u, v, e, h), c in p.items():
        out[(a, u, v, 2 * e, h)] += c * 2 ** e
    return dict(out)


def chart(p, drop):
    """drop the coordinate index `drop` of (a,u,v,e,h) (set it to 1)."""
    out = defaultdict(Fraction)
    for m, c in p.items():
        out[m[:drop] + m[drop + 1:]] += c
    return {m: c for m, c in out.items() if c}


def closed(R, C0, D0_, part):
    S = state_rows(R, C0, D0_)
    L = corrected(S)
    J = S + L
    names5 = ("a", "u", "v", "w", "h")
    if part == "global":
        src = [singular.ring(CHAR, names5), ideal_text([cover(p) for p in J], names5),
               "ideal G = std(I);", singular.emit("dim", "dim(G)"), singular.emit("mult", "mult(G)")]
        v = run(src)
        say(f"closed fibre (1,{C0},{D0_}), char {CHAR}: corrected scheme on the cover: dim(cone) {v['dim']}, "
            f"degree {v['mult']}")
        return
    for name, drop, loc in (("p_v", 2, ("a", "u", "e", "h")), ("p_u", 1, ("a", "v", "e", "h")),
                            ("q", 0, ("u", "v", "e", "h"))):
        src = [singular.ring(CHAR, loc, order="ds"), ideal_text([chart(p, drop) for p in J], loc, "J"),
               ideal_text([chart(p, drop) for p in S], loc, "I"),
               singular.emit("J", "vdim(std(J))")]
        if part == "colon":
            for k in (1, 2, 3):
                src.append(singular.emit(f"h{k}", f"vdim(std(quotient(I,h^{k})))"))
        v = run(src)
        extra = (f"; of I0:h, I0:h^2, I0:h^3: {v['h1']}, {v['h2']}, {v['h3']}" if part == "colon" else "")
        say(f"  (1,{C0},{D0_}) char {CHAR} {name}: local length of J0 {v['J']}{extra} (before the cover)")


# ---------------------------------------------------------------- branch points, fixed position
POSITION = (Fraction(2, 3), Fraction(5, 7), Fraction(-3, 11))


def at_position(R, case, pos=POSITION):
    vals = {p: Fraction(x) for p, x in CASES[case].items()}
    out = []
    for i, row in enumerate(R):
        acc = defaultdict(Fraction)
        for (T, C, Dd, a, u, v, e, *prof), co in row.items():
            pv = profval(prof, vals)
            if pv:
                acc[(a, u, v, e, DEG[i] - (a + u + v + 2 * e))] += Fraction(int(co.p), int(co.q)) * pos[0] ** T * \
                    pos[1] ** C * pos[2] ** Dd * pv
        out.append({m: c for m, c in acc.items() if c})
    return out


def branch(R, case):
    """Global chart computations at a fixed position (dp): affine chart, and I:h^k in the charts v=1, u=1, a=1.
    In chart v=1 (resp. u=1) the only point of Y=V(I:h) expected is p_v (resp. p_u); in chart a=1 none, or q at
    g=k=0. Four-jet dimensions at p_v, p_u with the local ordering ds (truncated, cheap)."""
    P = at_position(R, case)
    say(f"branch case {case} (g,k)={tuple(map(str, gk(case)))} position {tuple(map(str, POSITION))} char {CHAR}")
    aff = ("a", "u", "v", "e")
    src = [singular.ring(CHAR, aff), ideal_text([chart(p, 4) for p in P], aff),
           singular.emit("aff", "vdim(std(I))")]
    v = run(src)
    say(f"  affine chart h=1: vdim {v['aff']} (0: empty)")
    for name, drop, loc in (("v=1 (p_v)", 2, ("a", "u", "e", "h")), ("u=1 (p_u)", 1, ("a", "v", "e", "h")),
                            ("a=1 (q)", 0, ("u", "v", "e", "h"))):
        src = [singular.ring(CHAR, loc), ideal_text([chart(p, drop) for p in P], loc)]
        for k in (1, 2, 3):
            src.append(f"ideal Q{k} = std(quotient(I,h^{k}));")
            src.append(singular.emit(f"h{k}", f"vdim(Q{k})"))
        # support check: the colon scheme sits at the origin of the chart
        src.append(singular.emit("orig", "vdim(std(Q1+maxideal(1)^20))"))
        v = run(src)
        say(f"  chart {name}: lengths of I:h, I:h^2, I:h^3 = {v['h1']}, {v['h2']}, {v['h3']} (before the cover); "
            f"I:h + m^20 at the origin {v['orig']}")
        if drop != 0:
            src = [singular.ring(CHAR, loc, order="ds"), ideal_text([chart(p, drop) for p in P], loc),
                   "ideal B = I + maxideal(5);", singular.emit("T", "vdim(std(B))")]
            for k in (1, 2, 3):
                src.append(singular.emit(f"T{k}", f"vdim(std(B+ideal(h^{k})))"))
            v = run(src)
            say(f"    four-jet T_4, /h, /h^2, /h^3 = {v['T']}, {v['T1']}, {v['T2']}, {v['T3']}")


# ---------------------------------------------------------------- q on the radial line
def line(R, case, C0, D0_):
    """Chart a=1 on the radial line (1,C0,D0)/z over F(z) (z a ring parameter): length of I:h (global, dp)."""
    vals = {p: Fraction(x) for p, x in CASES[case].items()}
    polys = []
    for i, row in enumerate(R):
        acc = defaultdict(Fraction)
        for (T, C, Dd, a, u, v, e, *prof), co in row.items():
            pv = profval(prof, vals)
            if not pv:
                continue
            vd = a + u + v + 2 * e
            zz = SDEG[i] - (T + C + Dd) - vd
            assert zz >= 0
            acc[(u, v, e, DEG[i] - vd, zz)] += Fraction(int(co.p), int(co.q)) * Fraction(C0) ** C * \
                Fraction(D0_) ** Dd * pv
        polys.append({m: c for m, c in acc.items() if c})
    names = ("u", "v", "e", "h", "z")
    loc = ("u", "v", "e", "h")
    say(f"line case {case} (g,k)={tuple(map(str, gk(case)))} direction (1,{C0},{D0_}) char {CHAR}")
    t0 = time.time()
    src = [f"ring r = ({CHAR},z), (u,v,e,h), dp; short = 0;", ideal_text(polys, names),
           "ideal Q = std(quotient(I,h));", singular.emit("vdim", "vdim(Q)"),
           singular.emit("orig", "vdim(std(Q+maxideal(1)^20))")]
    v = run(src, timeout=1800, rss=2.0)
    say(f"  chart a=1 over F(z): length of I:h = {v['vdim']}; of I:h + m^20 at u=v=e=h=0: {v['orig']}"
        f"  [{time.time()-t0:.0f}s]")


def main():
    mode = sys.argv[1]
    R = export(None, log=say)
    if mode == "boundary":
        B, M = check_boundary(R)
        axis_identity(R, M)
    elif mode == "closed":
        closed(R, int(sys.argv[2]), int(sys.argv[3]), sys.argv[4])
    elif mode == "branch":
        for case in sys.argv[2:]:
            branch(R, case)
    elif mode == "qpos":
        # chart a=1 and affine chart at the position (1,C0,D0)/z0 on the radial line, several z0
        case, C0, D0_ = sys.argv[2], Fraction(sys.argv[3]), Fraction(sys.argv[4])
        for z0 in sys.argv[5:]:
            z0 = Fraction(z0)
            pos = (1 / z0, C0 / z0, D0_ / z0)
            P = at_position(R, case, pos)
            loc = ("u", "v", "e", "h")
            aff = ("a", "u", "v", "e")
            src = [singular.ring(CHAR, aff), ideal_text([chart(p, 4) for p in P], aff, "A"),
                   singular.emit("aff", "vdim(std(A))"),
                   singular.ring(CHAR, loc, name="s"), ideal_text([chart(p, 0) for p in P], loc),
                   "ideal Q = std(quotient(I,h));", singular.emit("q", "vdim(Q)"),
                   singular.emit("orig", "vdim(std(Q+maxideal(1)^20))")]
            v = run(src)
            say(f"qpos case {case} (g,k)={tuple(map(str, gk(case)))} line (1,{C0},{D0_}) z0={z0} char {CHAR}: "
                f"affine vdim {v['aff']}; chart a=1 length of I:h {v['q']} (at u=v=e=h=0: {v['orig']})")
    elif mode == "line":
        line(R, sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
    say("done")


if __name__ == "__main__":
    main()
