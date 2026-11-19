Last updated 2026-11-19 01:27 by M43 (Claude Opus 5.5)

# M43 result: generic validity of (AX)(i): exact slice done, reduction to stage 9, infinity not cleared

Brief: `MISSION.md` (revised after `PRIOR_ART.md`). Statements and proofs: `theorem.md`. Log: `NOTES.md`. Evidence
words as in `rules/COMMON.md`. Nothing refereed.

## Outcome

Generic validity of (AX)(i) is NOT proved. Step 1 of the brief is done exactly: the stage-<=10 system at
p0 = (1, -2, 3/2) in the M31 model has no solution (certificate over Q, two independent checkers). Lemma 2 reduces
M42's Lemma 1 to the symbolic stage-9 core alone ((b9): no point of its closure at infinity over p0) plus a pivot
condition (c) on the four stage-10 unknowns, which the cluster request CORE10 settles. (b9) is not proved: C5 is
cleared except special points, and the round-1 bad set at infinity is located exactly (five pieces), but C1, O*, z5,
z_axis, z6 and the persistence of C2, C6 remain. New: the drop plane h0 = s0 does NOT escape to O* but to the torus
orbit z5 on the sextic C2; M42's numerical evidence for O* as a sink is void. Steps 5-6 (theorem, assembly) not
reached.

## Results

| # | Statement | Evidence | File |
|---|---|---|---|
| 1 | Prop 1: the 53 raw stage-<=10 conditions of (AX)(i) at p0 (M31 exporter, 24 unknowns) have no common zero over C: 18 pivot substitutions with rational pivots give M42's 18 slice polynomials g_i, and 1 = sum a_i g_i (10 cofactors, 2494 terms, coefficients up to 10343 digits). M42 Lemma 1 (a) holds in this model. | exact (certificate; flint and Singular checkers, fault injection caught by both) | theorem.md Sec. 1; cert_slice.py, check_cert_flint.py, check_cert_singular.py, runs/cert_p0_recipe.json, runs/cert_p0_pivots.json |
| 2 | Lemma 2: (a) + (b9) + (c) imply p0 not in cl(E), so E lies in a proper Q-closed subset. (c) holds along the slice at p0 (constant pivots) and on the referee's line; not checked symbolically. s5v occurs in three raw stage-9 rows. | proved (short proof); (c) open | theorem.md Sec. 2; rawpiv.py; cluster/README.md (CORE10) |
| 3 | Lemma 3 (first residual): at a rank-3 point of a persistent boundary component with a non-zero first residual, no point of X9 is near. | proved | theorem.md Sec. 3 |
| 4 | Round-1 bad set at infinity over p, exact over Q at p0, (1,-2,1), (3,5,7): z_axis, O*(p), z6(p), the curve C1, the orbit z5(p) = {s1 = -2 ni2, s2 = 2 ni2^2/h0, nr2^2 = -h0 ni2/2, nr3 = -2 nr2 ni2/(3 h0)} | exact at 3 points; for all p CLAIM | bad1.py |
| 5 | C5 over p0 is not in Z9 except at O*, z_axis (and C1 n C5, other chart): residuals 2304 (I2+16)^4, 18432 (I2+16)^4 (3 I2^2 + 256 I2 - 49920). | proved (exact at p0 + exact persistence) | resid_c5.py |
| 6 | O*: (2,1,1)-regime obstructed at weight 6 after an exact hidden syzygy at all 9 test points (p0, 3 on h0 = s0, 3 on other drop planes, 2 random); four boundary branches through O*; near the branch tangent to a = 0, regimes sigma ~ b^3, b^4 have no solution at p0 and at (1,-2,1). Other regimes open. | exact at each point; uniformity in p CLAIM | ostar.py, dir211.py, branch0.py, branch_w.py, branch_res.py |
| 7 | The h0 = s0 escape goes to z5 (sigma ~ eps^2, S - z5 ~ eps, at eps = 1e-2, 1e-3, 1e-4), not to O*. M42 result row 10 (sink_num) followed a root that does not move with eps (B-norm 1.74e10 at eps = 0.1 ... 1e-4). | numerical | esc_num.py, esc_match.py, runs/esc_all_*.json |
| 8 | z5: rank J0 = 2 at p0, s0 = 2, 7/3 (h0 = 1, g0 = -2), rank 1 on h0 = s0 at (1,-2,1); at p0 the (2,1,1)-initial forms have no common zero with sigma != 0. | exact at those points | zpt2.py |
| 9 | Mod 32003: the 13 stage-10 polys alone are unit (1.2 s); minimal unit subset {g2, g7, g10, g11, g12, g15}; six stage-10 polys lie in the stage-9 ideal. | CLAIM (one prime) | subsets.py |

## What failed and why

- Singular std over Q of the 13 stage-10 polynomials at p0: no answer in 600 s (degree 14). The modular-support +
  exact linear algebra route (row 1) took 70 s.
- The brief's positive control (O* as the h0 = s0 sink, phi_k divisible by h0 - s0) does not exist: the (2,1,1)
  directions at O* are obstructed at every test point, and the escape goes to z5 (rows 6-8). The "decisive first
  test" of PRIOR_ART therefore cannot pass or fail at O*; the corresponding test belongs at z5.
- Local multiplicity at z5 by Singular (ds ordering): wrong idea (z5 lies on C2, not isolated); stopped.
- Lemma 3 needs persistence, i.e. the boundary components over Q(h0, g0, s0): only C1, C5 (and z5, O* as points)
  are known symbolically.

## Open ends

1. (b9): persistence of C2, C6 and the isolated orbits (minAssGTZ over Q(h0,g0,s0) of the five symbolic B-faces, not
   tried); rank-4 test at isolated orbits; full local analyses (all regimes, uniform in p) at O*, z5, z_axis, z6,
   C1 n C5 and along C1 (fails round 1 at stage 9). At z5 the natural decisive test is the regime along the boundary
   curve through z5 (direction 7a = 2b), where the rank drop on h0 = s0 must show up.
2. Cluster request CORE10 (symbolic stage-10 core, 1 core, 64 GB, 4 h; registered, not yet answered): settles (c)
   and gives stage-10 B-faces (at p0 stage-10 round 1 leaves only O* and C1 n C5, M42).
3. Other drop planes (4h0 + 5g0 = 0, g0 = 2h0, 2h0 + s0 = 0): sinks not located (`esc_num.py`, `esc_match.py`).
4. Assembly (step 6) not reached. Generic (AX) would read: Theorem 1 (in outline) for crossing data off
   E' = cl(E_i) u {h0 g0 = 0} u ({s0 = 0} x (E_iia u E_iib)), with E_iib containing 16 h0 + g0 = 0 (M31, exact) and
   (ii-a) a CLAIM mod p (first target open, AX11R); E_i is not explicit and its properness is exactly (b9).

Pending cluster request: CORE10 (`cluster/README.md`). Local-only files (> 2 MB, regenerate with `cert_slice.py`, 70 s):
`runs/cert_p0_cof.out` (sha256 d6a338b9a7188b5db02dda19ade6f0c3f916cd337382d554cb83c1916520da3f),
`runs/cert_p0_full.json.gz.out`.
