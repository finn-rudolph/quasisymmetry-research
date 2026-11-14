"""Validate chartp.ChartExact (exact Q arithmetic) against the float JAX residual of m2lib.sfix_chart (fixed slice) at a
random rational jet; and F_p vs Q (reduction of the rational residual mod p)."""
import sys, numpy as np, jax.numpy as jnp
from fractions import Fraction
from chartp import ChartExact, FieldP, FieldQ
from m2lib import sfix_chart, closure_drop
N = int(sys.argv[1]) if len(sys.argv) > 1 else 4
rng = np.random.default_rng(3)
CQ = ChartExact(N, FieldQ())
S = CQ.S
yq = np.array([Fraction(int(rng.integers(-9, 10)), int(rng.integers(1, 6))) for _ in range(S.ny)], dtype=object)
o = S.off
yq[o[3]] = Fraction(11, 10)                                # beta(0) != 0
for k, mono in ((0, (1, 0, 0)), (1, (0, 1, 0))):           # X_p(0), X_b(0) components: keep Delta(0) != 0
    j = np.where(S.xfree[k] == S.A.index[mono])[0]
    yq[o[k] + j[0]] = Fraction(1)
rq = CQ.residual(yq)
yf = np.array([float(v) for v in yq])
Sf = sfix_chart(N, fix_Xe=1.0, fix_C=0.7, fix_es=1.0)
keep = np.ones(len(np.asarray(Sf.F(jnp.asarray(yf)))), bool); keep[closure_drop(Sf)] = False
rf = np.asarray(Sf.F(jnp.asarray(yf)))[keep]
rqf = np.array([float(v) for v in rq])
print(f"N={N}: rows {len(rq)} vs {len(rf)}; max |float - exact| = {np.max(np.abs(rf - rqf)):.2e}, max |exact| = {np.max(np.abs(rqf)):.2e}")
for p in (67108859, 33554393):
    K = FieldP(p)
    CP = ChartExact(N, K)
    yp = np.array([K.c(v) for v in yq], dtype=np.int64)
    rp = CP.residual(yp)
    rq_p = np.array([K.c(v) for v in rq], dtype=np.int64)
    print(f"p={p}: F_p residual == (Q residual mod p): {np.array_equal(rp, rq_p)}")
