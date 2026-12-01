"""
The kernel of the Jacobian of Theorem 5 at the Killing jet with Q = 0 (K = 1, tau0 = 1), exactly (result.md, Theorem 5(c)(i)).
Output: rank = dim - 11, and a basis of the kernel obtained by Gaussian elimination.  The free columns are
gb (frame rotation), the 8 constants, and the TOP jets Q_m, Qb_m; the kernel vectors belonging to Q_m, Qb_m are the unit
vectors d/dQ_m, d/dQb_m: at Q_0 = 0 no prolonged constraint contains the top jet at first order.
Run: python3 code/q0_kernel.py [m]     (default 11; 3 s)
"""
import sys, io, contextlib
from fractions import Fraction as Fr
import rigidity_cert as rc
from rigidity_cert import GQ, IM, rank_exact
m = int(sys.argv[1]) if len(sys.argv) > 1 else 11
with contextlib.redirect_stdout(io.StringIO()):
    rc.main(m, tau0=Fr(1), Q0=GQ(0), K=GQ(1))
cols = rc.main.last['cols']; env = rc.main.last['env']; n = m + 1
ncols = len(cols); nrow = len(cols[0])
Jrows = [[cols[c][r] for c in range(ncols)] for r in range(nrow)]
Mx = [r[:] for r in Jrows]; piv = []; r0 = 0
for c in range(ncols):
    pr = next((r for r in range(r0, nrow) if not Mx[r][c].is_zero()), None)
    if pr is None: continue
    Mx[r0], Mx[pr] = Mx[pr], Mx[r0]
    inv = Mx[r0][c].inv(); Mx[r0] = [x * inv for x in Mx[r0]]
    for r in range(nrow):
        if r != r0 and not Mx[r][c].is_zero():
            f = Mx[r][c]; Mx[r] = [x - f * y for x, y in zip(Mx[r], Mx[r0])]
    piv.append(c); r0 += 1
free = [c for c in range(ncols) if c not in piv]
print("rank", len(piv), "kernel", len(free), "free columns", free)
names = ['K','Kb','g','gb'] + sum([[f'Q{j}', f'Qb{j}'] for j in range(n)], []) + list(rc.names)
print("free column names:", [names[c] for c in free])
print("constants:", {k: str(env[k]) for k in rc.names})
for fc in free:
    v = [GQ(0)] * ncols; v[fc] = GQ(1)
    for i, c in enumerate(piv):
        v[c] = GQ(0) - Mx[i][fc]
    print("--- kernel vector with free", names[fc])
    print("   ", {names[c]: str(v[c]) for c in range(ncols) if not v[c].is_zero() and (c < 12 or c >= 4 + 2 * n)})
