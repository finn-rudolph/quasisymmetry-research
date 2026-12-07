#!/usr/bin/env python3
"""M157 brief writer: 32*De - c*d*t*W11 vanishes on the torus tcd != 0 once Du = 0 (substitution, no Groebner basis).

Du (M155's cleared C3 residual) is affine in E2 with coefficient c*t/2 (checked below).  Solve Du = 0 for E2 on the
torus (division by c and t only), substitute into diff = 32*De - c*d*t*W11 and normalise the Laurent monomials
(c*ci = d*di = t*ti = 1).  Zero means: diff lies in the ideal of Du in the Laurent ring, i.e. De = c d t W11 / 32
modulo the C3 residual.  Same inputs as de_identity.py.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(ROOT / "swarm/M155/review"))
from w11_raw_iii import twisted  # noqa: E402
from engine import load_twisted, CONSTS, parse_terms  # noqa: E402
from flint import fmpq_mpoly_ctx, fmpq  # noqa: E402

TWV = ["t", "ti", "c", "ci", "d", "di", "a", "T1", "A1"] + [f"C{j}" for j in range(1, 8)] + [f"E{j}" for j in range(1, 8)]
ctx = fmpq_mpoly_ctx.get(tuple(TWV + CONSTS), "degrevlex")
g = dict(zip(TWV + CONSTS, ctx.gens()))
PAIRS = [(TWV.index("t"), TWV.index("ti")), (TWV.index("c"), TWV.index("ci")), (TWV.index("d"), TWV.index("di"))]


def P(s):
    out = ctx.constant(0)
    for co, mono in parse_terms(s):
        t = ctx.constant(fmpq(co.numerator, co.denominator))
        for v, e in mono.items():
            t = t * g[v] ** e
        out = out + t
    return out


def normal(f):
    out = {}
    for exps, co in zip(f.monoms(), f.coeffs()):
        e = list(exps)
        for i, j in PAIRS:
            n = min(e[i], e[j])
            e[i] -= n
            e[j] -= n
        out[tuple(e)] = out.get(tuple(e), fmpq(0)) + co
    return ctx.from_dict({k: v for k, v in out.items() if v != 0})


tw = load_twisted()
w11, gw, _ = twisted("L4_W11")
De, Du, W = P(tw["De"]["poly"]), P(tw["Du"]["poly"]), P(w11)
iE2 = TWV.index("E2")
assert Du.degrees()[iE2] == 1
# Du = alpha*E2 + beta
alpha = normal(Du.derivative("E2"))
beta = normal(Du - alpha * g["E2"])
print("Du: coefficient of E2 =", alpha)
assert alpha == g["c"] * g["t"] / 2, alpha
E2sol = normal(-2 * beta * g["ci"] * g["ti"])
diff = normal(32 * De - g["c"] * g["d"] * g["t"] * W)
print("terms of 32 De - c d t W11:", len(diff))
args = [E2sol if v == "E2" else g[v] for v in TWV + CONSTS]
r = normal(diff.compose(*args))
print("after E2 from Du = 0:", "0" if r == 0 else f"{len(r)} terms (NOT zero)")
r0 = normal((32 * De).compose(*args))
print("for comparison, 32 De after E2 from Du = 0:", "0" if r0 == 0 else f"{len(r0)} terms (nonzero, as expected)")
sys.exit(0 if r == 0 else 1)
