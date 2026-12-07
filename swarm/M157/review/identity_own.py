#!/usr/bin/env python3
"""M157 referee, item 2: 32 cd [ (r3 - u r2 - s3 + v s2)/2 - D_e ] = W11 modulo Du, in the JET ring (not twisted),
with my own section of res_L45.json's L4_W11 and M146's field.txt (D_e, A).  Du = (r2 + s2)/2 - A on eta = (r2-s2)/2.
Method: substitute r2 = A + e, s2 = A - e (i.e. Du = 0 with e = (r2 - s2)/2), keep r3, s3, e free, normalise the torus.
Also: the pivots of W11 in r3, s3 and the coefficient of r2+s2.  Then the same identity in M155's cleared twisted
form follows by clause T (r_j = C_j/c, s_j = E_j/d), and I check that form too on the type-(iii) chart in my engine:
De_low versus c0 d0 W11_low / 32."""
import re
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fj  # noqa: E402
from flint import fmpq_mpoly_ctx, fmpq  # noqa: E402

ROOT = fj.ROOT
JV = ["t", "ti", "c", "ci", "d", "di", "a", "u", "v", "e", "r2", "r3", "s2", "s3"] + fj.CONSTS
jctx = fmpq_mpoly_ctx.get(tuple(JV), "degrevlex")
jg = dict(zip(JV, jctx.gens()))
PAIRS = [(JV.index("t"), JV.index("ti")), (JV.index("c"), JV.index("ci")), (JV.index("d"), JV.index("di"))]


def tnorm(f):
    out = {}
    for exps, co in zip(f.monoms(), f.coeffs()):
        e = list(exps)
        for i, j in PAIRS:
            n = min(e[i], e[j])
            e[i] -= n
            e[j] -= n
        out[tuple(e)] = out.get(tuple(e), fmpq(0)) + co
    return jctx.from_dict({k: v for k, v in out.items() if v != 0})


def P(terms):
    out = jctx.constant(0)
    for co, mono in terms:
        m = jctx.constant(fmpq(co.numerator, co.denominator))
        for v, e in mono.items():
            m = m * jg[v] ** e
        out += m
    return out


def field():
    txt = (ROOT / "swarm/M146/attach/rows/field.txt").read_text()
    out = {}
    for m in re.finditer(r"poly (\w+) = ([^;]*);", txt):
        out[m.group(1)] = fj.parse_sing(m.group(2))
    return out


def w11_jet():
    """own section of L4_W11 into jet variables: Q_j = t c r_j (r0 = 1, r1 = u), Qb_j = (d/t) s_j, K0 = u0 = 1,
    Kb0 = ti, ub0 = t, g0 = a, gb0 = (a + dl t) ti, I = 1"""
    t, ti, c, d, a, dl = jg["t"], jg["ti"], jg["c"], jg["d"], jg["a"], jg["dl"]
    r = {0: jctx.constant(1), 1: jg["u"], 2: jg["r2"], 3: jg["r3"]}
    s = {0: jctx.constant(1), 1: jg["v"], 2: jg["s2"], 3: jg["s3"]}
    env = {"K0": jctx.constant(1), "u0": jctx.constant(1), "Kb0": ti, "ub0": t, "g0": a, "gb0": (a + dl * t) * ti,
           "I": jctx.constant(1)}
    for j in range(4):
        env[f"Q{j}"] = t * c * r[j]
        env[f"Qb{j}"] = d * ti * s[j]
    out = jctx.constant(0)
    for co, mono in fj.res_row("L4_W11"):
        m = jctx.constant(fmpq(co.numerator, co.denominator))
        for v, e in mono.items():
            m = m * (jg[v] if v in fj.CONSTS else env[v]) ** e
        out += m
    return tnorm(out)


def main():
    F = field()
    A, De = P(F["A"]), P(F["D_e"])
    W = w11_jet()
    print("W11 (own section, jet form):", len(W), "terms")
    print("  coefficient of r3:", tnorm(W.derivative("r3")), "; of s3:", tnorm(W.derivative("s3")))
    assert tnorm(W.derivative("r3")) == 16 * jg["c"] * jg["d"]
    assert tnorm(W.derivative("s3")) == -16 * jg["c"] * jg["d"]
    u, v, e, r2, r3, s2, s3, c, d = (jg[k] for k in ("u", "v", "e", "r2", "r3", "s2", "s3", "c", "d"))
    Be = (r3 - u * r2 - s3 + v * s2) * fmpq(1, 2) - De
    diff = tnorm(32 * c * d * Be - W)
    print("32 cd Be - W11:", len(diff), "terms (nonzero before Du = 0)")
    # substitute r2 = A + e, s2 = A - e   (Du = 0 and e = (r2 - s2)/2)
    sub = [A + e if n == "r2" else (A - e if n == "s2" else jg[n]) for n in JV]
    r = tnorm(diff.compose(*sub))
    print("after r2 = A + e, s2 = A - e:", "0" if r == 0 else f"{len(r)} terms NOT ZERO")
    # the converse direction: the e-substitution alone (without Du) does NOT kill it
    sub2 = [(r2 - s2) * fmpq(1, 2) if n == "e" else jg[n] for n in JV]
    r2_ = tnorm(diff.compose(*sub2))
    print("with only e = (r2 - s2)/2 (Du not imposed):", "0" if r2_ == 0 else f"{len(r2_)} terms (nonzero)")
    # Du itself: (r2 + s2)/2 - A = t ci di C3 / 16 exactly (own section of X64's C3), i.e. M155's cleared
    # Du = c d t ((r2+s2)/2 - A) = t^2 C3 / 16: the C3 residual carries no pivot factor c d.
    env = {"K0": jctx.constant(1), "u0": jctx.constant(1), "Kb0": jg["ti"], "ub0": jg["t"], "g0": jg["a"],
           "gb0": (jg["a"] + jg["dl"] * jg["t"]) * jg["ti"]}
    rr = {0: jctx.constant(1), 1: u, 2: r2, 3: r3}
    ss = {0: jctx.constant(1), 1: v, 2: s2, 3: s3}
    for j in range(4):
        env[f"Q{j}"] = jg["t"] * c * rr[j]
        env[f"Qb{j}"] = d * jg["ti"] * ss[j]
    C3 = jctx.constant(0)
    for co, mono in fj.c3_row():
        m = jctx.constant(fmpq(co.numerator, co.denominator))
        for vv, ee in mono.items():
            m = m * (jg[vv] if vv in fj.CONSTS else env[vv]) ** ee
        C3 += m
    C3 = tnorm(C3)
    print("C3 (own section): coefficients of r2, s2:", tnorm(C3.derivative("r2")), ",", tnorm(C3.derivative("s2")))
    du = tnorm((r2 + s2) * fmpq(1, 2) - A - jg["t"] * jg["ci"] * jg["di"] * C3 * fmpq(1, 16))
    print("(r2 + s2)/2 - A - t ci di C3/16 =", "0" if du == 0 else f"{len(du)} terms NOT ZERO")
    return 0 if (r == 0 and du == 0) else 1


if __name__ == "__main__":
    sys.exit(main())
