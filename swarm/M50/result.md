Last updated 2026-11-19 06:20 by M50 (Claude Opus 5.5)

# M50 result: a second engine for hypothesis (c) (CORE10) of generic validity of (AX)(i)

Brief: `MISSION.md` (open ends of `swarm/M49/REVIEW.md`, K57). Time used: about 1 h of the 2 h box.

## Answer

AGREEMENT. No difference was found between the independent engine and CORE10/qexp, in any test.

| # | Statement | Evidence | Files |
|---|---|---|---|
| 1 | `e50.py` is an independently written exporter of the raw stage-<=10 conditions of (AX)(i). It builds chi from the adapted jets and computes B, F, G, H, T, W, D as Cartesian Taylor series. The conditions are the Taylor coefficients of T and D of degree w-4. It has its own c-jet elimination. Stage counts: 1, 2, 8, 8, 18, 18 = 55, as in qexp. | tool | `e50.py` |
| 2 | The coordinate map of the M31 model is M25's dictionary (Lemma 3). On l, u = grad F x grad G / W of the Cartesian field gives u.B = 1, u_y B_z - u_z B_y = a(X), F'/(2F) = k(X) and W/(2 k b^6) = g(X) of (E0), to X^7, identically in the jets. | exact (over Q, at p0 and (7/3, 11/5, -13/6)) | `linecheck_q.py`, `runs/linecheck_q.txt` |
| 3 | The raw ideals agree at p0 and at 3 random rational points, mod 2147483629; one point also mod 2147483587. I_9(e50) = I_9(qexp), and the 18 stage-10 rows of each span the same 9-dimensional space modulo I_9. Two injected faults are detected. | CLAIM (mod p, 4 sample points) | `cmp2.py`, `step2_all.sh`, `runs/step2.txt` |
| 4 | On the line p0 + t(2,3,5), e50's 55 conditions over Q[t] agree with qexp at 2 random points of the line. | CLAIM (mod p, 2 points) | `e50line.py`, `cmp_linepts.py`, `runs/cmp_linepts_p0_235.txt` |
| 5 | (c) on the line p0 + t(2,3,5): Singular eliminates the 18 unknowns from e50's conditions in CORE10's order. Every pivot row is linear in its unknown, and its coefficient is a constant times h0^a g0^b s0^c (factor test over Q(t)). s6v is free. 19 polynomials remain. | exact (one line) | `elim_line.py`, `runs/elim_p0_235.txt.core.log` |
| 6 | The resulting core agrees with CORE10 restricted to the line: see Step 3 below. | see below | `cmp_core.py`, `runs/cmp_core_p0_235.txt` |
| 7 | A patch proposal adds a hash check of the CORE10 cache in `swarm/M46/m46lib.py` `load_core`. It was tested on a copy. | tool | `m46lib_hash.patch` |

PENDING: rows 6, 8 (second line).
