# M38 NOTES

**Status (17 Nov, 12:50): started. Engine design fixed (Sec. 1); nothing computed yet.**

## 0. Reading done
Guide Sec. 2.4, 3.3, 4, Q5; M36 result/theorem/engine (`jetsys.py`, `jetlib.py`); M21 result; X12, X13 results; M18 theorem;
M16 result; K1 notes (exact stage-10 runs at one second jet all out of memory).

## 1. Plan: engine at generic points in KERNEL COORDINATES (feasible in the level structure)

Normal form at a generic point: B0 = e_z, u0 = (a, 0, 1) (3 rotations + chi-scaling used), dilation used for |S(0)| = 1:
second jet p2 = (a, H11, H12, H13, H23, theta, omega), S(0) = [[s,t,0],[t,-s,0],[0,0,0]], (s,t) = (cos theta, sin theta),
H33 = -a H13, H22 = -H11 + a H13, U = grad u(0) = [[s, t-omega, (Hu0)_x],[t+omega, -s, (Hu0)_y],[-(Hu0)_x, -(Hu0)_y, 0]].
G0 = -2 a H13; W0 = F_x G_y - F_y G_x at 0 (needs level 3).

Levels n >= 3: level-n equations A_n(a) x_n + b_n(lower) = 0 (M36's `JetSys` rows/cols, imported read-only).
- structural ROW basis (independent of a): all rows except br_z rows with z-exponent >= 1 (implied by the divergence
  syzygy) and dot rows with z-exponent >= 3 (these carry the C(n-2,2) genuine conditions);
- structural FREE columns (n+5 kernel coordinates, valid for a != 0): u_x[x^i y^(n-1-i)] (n), u_y[x^(n-1)] (1),
  chi[x^n], chi[x^(n-1) y], chi[x^(n-1) z], chi[x^(n-2) y z] (4);
- x_n[dep] = - A_n[piv,dep]^-1 (b_n[piv] + A_n[piv,free] c_n): square solve, exact derivatives by propagation.
Conditions q_n = C_n R_n(X), C_n = Laplace(d_z e_dot + e_br,z) (M18 Lemma 1), n = 4..10: 84 conditions in the 84
parameters (p2; c_3..c_9) (5 of them level-9 junk: the effective count is 84 on 79).
Search: staged Gauss-Newton / LM in these 84 parameters (10 ms per iteration expected), many thousand starts, real and
complex; classification of limits by (residual, a, G0, W0, |c|); deflation of {G0 = 0}, {W0 = 0}.

## 2. Log
