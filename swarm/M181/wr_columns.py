"""M181: where the fields w and r enter the closed system of swarm/X155/determinant.md (used in infinite.md).

Run from the repository root:  swarm/sw run M181 swarm/M181/wr_columns.py

Rows from poly_rows.py (rules of swarm/X155/check_rows.py, A free, n stands for D).  Checked:
 1. the P-rows of (y, d, u, e, s, h) contain neither w nor r;
 2. P w contains w with coefficient p_u = 2 eta t and r with a coefficient c_r = n I' + (free of n), printed;
    P r contains neither;
 3. the constraint row C contains w with coefficient exactly H = rho (g - eta t), and no r.
Hence, by C_{i+1} = T C_i + C_i M, the w and r columns of every C_i are combinations of H, TH, ..., T^i H:
    (C_{i+1})_w = (T + p_u)(C_i)_w,   (C_{i+1})_r = T (C_i)_r + c_r (C_i)_w,   (C_0)_w = H, (C_0)_r = 0.
Exit 3 if a check fails.
"""
import sys
from sympy import diff, expand, cancel, factor
from poly_rows import rows, C, vars8, n, rho, c, q, t, A, eta, b, g

y, d, u, e, s, w, h, r = vars8
P = dict(zip(vars8, rows))
ok = True


def check(val, name):
    global ok
    good = expand(val) == 0 or cancel(val) == 0
    print(("OK   " if good else "FAIL ") + name)
    ok &= good


for v in (y, d, u, e, s, h):
    check(diff(P[v], w), f"P {v}: no w")
    check(diff(P[v], r), f"P {v}: no r")
check(diff(P[w], w) - 2 * eta * t, "P w: w coefficient = p_u")
cr = expand(diff(P[w], r))
print("P w: r coefficient =", factor(cr))
check(diff(cr, n) - 1 / (b * rho**2), "P w: r coefficient = n I' + (a term free of n)")
check(diff(P[r], w), "P r: no w")
check(diff(P[r], r), "P r: no r")
H = rho * (g - eta * t)
check(diff(C, w) - H, "C: w coefficient = H")
check(diff(C, r), "C: no r")
if not ok:
    print("a check failed"); sys.exit(3)
print("all checks passed")
