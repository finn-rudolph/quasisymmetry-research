Last updated 2026-11-19 06:10 by M50 (Claude Opus 5.5)

# M50 result: a second engine for hypothesis (c) (CORE10) of generic validity of (AX)(i)

DRAFT (step 3 running).

## Summary

| # | Statement | Evidence | Files |
|---|---|---|---|
| 1 | An independently written exporter `e50.py` of the raw stage-<=10 conditions of (AX)(i): chi built from the adapted jets, B, F, G, H, T, W, D in Cartesian Taylor series, conditions = Taylor coefficients of T, D of degree w-4; own c-jet elimination. Same counts as qexp: 1, 2, 8, 8, 18, 18 = 55. | tool | `e50.py` |
| 2 | The coordinate map (a, m, s) -> (c_1, c_3) is the dictionary of M25 Lemma 3: on l, u = grad F x grad G / W from the Cartesian field gives u.B = 1, u_y B_z - u_z B_y = a(X), F'/(2F) = k(X), W/(2kb^6) = g(X) of (E0) to X^7, identically in the jets. | exact (over Q, at p0 and (7/3, 11/5, -13/6)) | `linecheck_q.py`, `runs/linecheck_q.txt` |
| 3 | Raw ideals agree: at p0 and three random rational points, mod 2147483629 (one also mod 2147483587): I_9(e50) = I_9(qexp), and the 18 stage-10 rows of both span the same 9-dimensional space modulo I_9. Two injected faults are detected. | CLAIM (mod p, 4 sample points) | `cmp2.py`, `step2_all.sh`, `runs/step2.txt` |
| 4 | Line p0 + t(2,3,5): ... | ... | `e50line.py`, `elim_line.py`, `cmp_core.py` |
| 5 | Patch proposal: hash check of the CORE10 cache in `swarm/M46/m46lib.py` `load_core`. | tested on a copy | `m46lib_hash.patch` |
