"""M298 referee: the slow s-transport at zero pairing, and the W-free constraint at zeros of H.

Uses the lane's rows (review/copy/rows_r.py re-derives them from the metric).  Checks:
  S1  M1 has zero s and h rows (s, h are slow), and the slow manifold ker M1 is
      y = e = 0, d = A^2 chi H s/Delta, u = -A beta H s/Delta (so d, u = O(A)).
  S2  The weight-0 s-row M0[s] on the slow manifold: coefficient of h equals I' exactly;
      the coefficient of s (after substituting the slow manifold) vanishes at A = 0.
      Hence at zero pairing, in the clock d tau = I' dl and phase-removed:  s~' = h~ + O(A) + O(1/Lambda).
  S3  The scaled constraint: lam^5 part is J s + H W; the lam^4 part (C_- U) has no W, R.
      So at a zero of H the constraint reads J s + Lambda^-1 C_- U = E, with no W and no R.
Run: SW_CORES=6-7 swarm/sw run M298 swarm/M298/review/slow_s.py
"""
import os, sys, time
import sympy as sp
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "copy"))
import rows_r as R  # noqa: E402
T0 = time.time()
y, d, u, e, s, h, w, rh, A, lam = R.y, R.d, R.u, R.e, R.s, R.h, R.w, R.rh, R.A, R.lam
M0, M1 = R.M0, R.M1
ok = True
def check(cond, label):
    global ok
    print(("ok " if cond else "FAIL ") + label, f"({time.time()-T0:.0f}s)")
    ok = ok and bool(cond)
# S1
check(sp.expand(M1[s]) == 0 and sp.expand(M1[h]) == 0, "S1 M1 has zero s and h rows")
null = {y: 0, e: 0, d: A**2*R.chi*R.H*s/R.Delta, u: -A*R.beta*R.H*s/R.Delta}
for var in (y, d, u, e):
    val = sp.cancel(sp.together(M1[var].xreplace(null)))
    check(val == 0, f"S1 slow manifold kills the {var} row of M1")
# S2
srow = sp.expand(M0[s])
check(sp.cancel(srow.coeff(h) - R.Ip) == 0, "S2 M0[s] h-coefficient = I'")
check(not srow.has(w) and not srow.has(rh), "S2 M0[s] has no W, R")
on_slow = sp.together(srow.xreplace(null).subs(h, 0))
coef_s = sp.cancel(on_slow/s)
check(sp.cancel(coef_s.subs(A, 0)) == 0, "S2 s-coefficient on the slow manifold vanishes at A = 0")
print("   s-coefficient on slow manifold (factored):", sp.factor(coef_s))
# S3
row0 = R.row0
lead5 = sp.expand(row0.coeff(lam, 5))
check(sp.expand(lead5 - R.J*s - R.H*w) == 0, "S3 lam^5 part = J s + H W")
low = [sp.expand(row0.coeff(lam, k)) for k in range(5)]
check(all(not c.has(w) and not c.has(rh) for c in low), "S3 lower parts of the constraint have no W, R")
print("ALL OK" if ok else "SOME CHECK FAILED", f"({time.time()-T0:.0f}s)")
sys.exit(0 if ok else 1)
