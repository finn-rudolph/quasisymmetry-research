# M32 result: why the strain vanishes where the axis crosses the symmetry line

Status (17 Nov 2026): **(AX)(i) and (ii-a) are NOT proved for all parameters.** What is new: (1) the exact meaning of
the parameters and of (AX)(i) (near-axis dictionary; proved); (2) an exact first-order structure on every magnetic axis
(the axis lemma; proved), (3) the mechanism by which stage 10 removes the jets with strain (proved implication; its
finite input (TR_9) verified exactly mod p on slices, which re-proves (AX)(i) there from stage-9 data by an independent
engine); (4) a reduction of the GENERAL vacuum case (no stellarator symmetry) near an elliptic axis to one pointwise
statement (AXG') about jets at axis points (proved implication; the statement is open, first evidence only).
No field was constructed or excluded unconditionally. Jets and formal expansions are not fields.
Statements and proofs: `theorem.md`. Log: `NOTES.md`. Cluster jobs: `cluster/README.md`.

## 1. Proved (LEMMA level: hand proofs in theorem.md, identities machine-checked)

| Statement | Where | Check |
|---|---|---|
| **Axis lemma.** On an axis Gamma of a vacuum field with normalised witness (u = B/F0 on Gamma), in the Frenet frame, with Hess_perp chi = B0 [[-P,-T],[-T,P]], S_perp = [[s1,s2],[s2,-s1]]: (a) d_b u_n = -tau/B0; (b) kappa' = -B0 kappa s1; (c) (tau + B0 s2)' = 2 B0 (P s2 - T s1); (d) Hess_perp psi = [[-T-tau-2 B0 s2, P+B0 s1],[P+B0 s1, T-tau]], W = -4 F0^3 kappa^2 (T - tau); (e) (P + B0 s1)' = -2 B0 s2 (T - tau); (f) (T + B0 s2)' = 2 B0 (P s2 - tau s1). Source: (B.grad) grad u = (u.grad) Hess chi + [Hess chi, grad u]. | theorem.md Lemmas 1, 2 | `x1_axis_check.py` (ALL OK): (a)-(f) exactly, mod p, on random GENERAL stage-4 jets with non-zero strain; identity of Lemma 1 symbolically |
| Zero strain on the axis => curvature and torsion constant (helix); closed => circle with det Hess_perp psi <= 0. P = s1 = 0 on an arc with W != 0 => S = 0 on the arc. | Cor. 3, 4 | from the lemma |
| **Near-axis dictionary.** In Landreman-Sengupta first order: s1 = -kappa'/kappa, s2 = kappa^2 sigma'/(2 etabar^2), P = kappa'/kappa - nu sigma, T = tau + nu etabar^2/kappa^2; the symmetry of Hess_perp chi is the Riccati equation. At the crossing (k = 1): tau = g/2 - h, nu etabar^2 = -g/2, nu/etabar^2 = 2h - 2s - g/2, s = sigma'/(2 etabar^2); (E0) at x0 IS the Riccati equation. So **(AX)(i) <=> sigma'(x0) = 0 <=> the cross-section does not rotate against the Frenet frame at x0 (Mercier value of the torsion) <=> Hess_perp chi = (\|B\|/2)[J, Hess_perp psi] at x0.** The orchestrator's (*) is right, without a d/dtheta term. | Sec. 2 | `x1_axis_check.py` Part B (consistency with the lemma) |
| **Re-centring lemma and mechanism.** The first-order translate of a stage-(L+1) jet is a tangent vector of the scheme of stage-L jets. Along the axis its second-jet part has d(P + u11)/dl = -2 s2 (T - tau) (= g s at the crossing). Hence: if the tangent space of the general stage-9 jets at an invariant stage-9 jet J_0 with g s != 0 lies in {dP + du11 = 0} [(TR_9) at J_0], then no stage-10 jet lies over J_0. (TR_9) on all invariant stage-9 jets over (h,g,s) => (AX)(i) at (h,g,s). | Lemma 5, Prop. 6, Cor. 7 | proofs by hand |
| **Theorem G (general case, no symmetry).** If every real stage-L jet at an axis-type point with W != 0 has S(0) = 0, or P = 0 and s1 = 0 [(AXG'_L)], then a vacuum field with a C^(L-1) normalised witness has no closed elliptic axis (its axis would be a circle with indefinite transverse Hessian). No stellarator symmetry, no Lemma F, no propagation lemma, no analyticity of u; only the strain AT the axis point is needed (the analogue of part (i) alone). | Sec. 3 | proof by hand |

## 2. The explanation of (AX)(i) (direction 4 of the brief)

- For s != 0 all coefficients a_j of the flux function along the line are slaved (pivot 8 s a_2 at stage 5, ...); through
  stage 8 no condition is left; stage 9 is 5 equations in the 5 unknowns (s'(x0), U(x0), U'(x0)) = the data of Lemma F:
  a zero-dimensional system with 535-536 solutions over the algebraic closure (three engines agree: M25's line engine,
  M31's Q-exporter, the (chi,u) jet engine of M16/M21 in a parity-adapted basis) and 55 real ones at (1, 6, 1)
  (msolve over Q). So neither a count nor reality decides (i) at stage 9.
- Stage 10 = stage 9 at the neighbouring axis points to first order (re-centring). By the axis lemma (e) the second jet
  of the re-centred jet leaves the stellarator-symmetric type (P = s1 = 0) at the rate g s. For general jets over a second
  jet that is NOT of that type the stage-9 conditions are overdetermined: in parity-adapted coordinates there are as many
  odd equations as odd directions including the two odd parameters (P, u11) (a square matrix M(e), 6 x 6 or 7 x 7), and
  M is invertible at the invariant jets. Hence g s must vanish: these are exactly the guards of (AX)(i), and the stage
  is 9 + 1.
- In formulas: on the stage-9 invariant variety the stage-10 conditions read M(e) r(e) = 0 with r the re-centring vector,
  whose (P + u11)-component is g s; stage-10 jets can only lie over {det M = 0}.

## 3. Decided by computation (CLAIM level: exact mod p unless stated)

| Statement | Result | Files |
|---|---|---|
| (TR_9) on slices: ideal (invariant stage-9 equations in 5 unknowns, det M) | **unit ideal** on every slice tested (list below); so (AX)(i) holds there by stage-9 data + Prop. 6, independently of M25 / M27's stage-10 runs; includes X29's exact-Q second jet (1, -2, 3/2). 20-25 s per slice | `gx7_export_sym.py`, `gx10_lin.py`, `gx11_tr.sh`, `runs/gx11.txt` |
| number of invariant stage-9 jets over (h,g,s), s != 0 | 535 at (1,6,1) (M25's engine mod 65521 and the (chi,u) engine mod 32003), 536 at the other slices; over Q at (1,6,1): 55 real | `ad2_dim.py`, `q2_stage9.py`, `runs/q2_L9.ms.real` |
| transversal rigidity at single F_p-rational invariant jets (p = 17, 19, slice (1,6,1)) | odd Jacobian 28 x 32 of rank 28; dP = du11 = 0 and all level-3,4 odd coordinates vanish on the kernel | `gx9_recentre.py` |
| general (no parity) axis-type second jet (P,T,u11,u12,u21) = (1,2,1,3,-1), stage 9 | 11 equations in 9 unknowns after elimination (stage 10: 25 equations); with one unknown fixed: unit ideal (59 s): the fibre is finite or empty; full run > 2 GB (cluster job G9a) | `gx1_export.py`, `gx2_reduce.py`, `gx4_fix.py` |
| F_p-rational points of stage-9 fibres, small p (statistical test of "generic fibre empty") | generic slice (1,2,1,3,-1): none for p = 11, 13, 17, 19, 23, 29, 31, 37; random second jets not of symmetric type, p = 11 and 13: none in any fibre (counts below); random second jets of symmetric type, p = 11: about one point per fibre, all invariant; slice (1,6,1) of symmetric type: 0, 0, 1, 1, 0 points for p = 11..23, equal to the counts of the invariant system from the independent engine | `gx5_fp_points.py`, `gx6_langweil.sh`, `q3_fp_count.py`, `runs/gx5.txt`, `runs/gx6.txt` |

TR slices and Lang-Weil counts: see the end of this file (filled from `runs/gx11.txt`, `runs/gx6.txt`).

## 4. What is not decided, and what the structure suggests

1. (AX)(i) for all real (h, g, s): not proved. (TR_9) proves it off the image H of {det M = 0} in the parameter space;
   H is an unknown hypersurface (det M has degree 34 on a variety of degree 536). Whether H has real points with
   g s != 0 is not known. On H the remaining stage-10 conditions M r = 0 are needed.
2. (AX)(ii-a) (s = 0 => U(x0) = 0): not treated. For s = 0 the symmetric type is preserved to first order along the
   axis; the analogous mechanism would start at third order in the arclength (rate proportional to g times the second
   derivative of the strain along the axis). With Theorem G, (ii-a) and (ii-b) are not needed at all.
3. (AXG'_9): expected by the count (5 parameters + 9 unknowns - 11 equations = 3 = the dimension of the invariant
   family); evidence: finiteness on one slice, F_p-point statistics. Open: emptiness on slices (cluster), other
   components of the exceptional set of second jets, and any parametric statement. If the exceptional set at stage 9
   has other real components, the same theorem holds with (AXG'_L) for larger L (the set shrinks with L).
4. Directions of the brief: (1) done; (2) no grading found (the stage-5 condition is not homogeneous for any weights
   with weight 0 on the symmetric coordinates); (3) no positivity found: real stage-9 jets exist, and on the s-line
   through (3,5) there is no complex exception either (M25); (4) done (Section 2).

## 5. Suggested next steps

1. Cluster: `cluster/README.md` (jobs G9a-e, I9, I10): emptiness of the stage-9 fibre over general second jets; number
   of stage-9 jets over a second jet of symmetric type (535/536 = all invariant).
2. A symbolic-parameter engine for general axis-type jets ((T, u12, u21), or all five parameters, symbolic in
   `gx7_export_sym.py`: only the constants of level <= 2 change) to decide (AXG'_9) on parameter planes, and (TR_9)
   parametrically: the hypersurface H, then M r = 0 on H. This is a different, possibly lighter, route to (AX)(i) than
   the stage-10 Groebner runs: one polynomial det M on the stage-9 variety instead of five stage-10 equations.
3. The same axis lemma with pressure (S_v B = 0 for the normalised field, Hess chi replaced by grad B): a statement
   (AXG'_p) for the general case with pressure; and at W = 0 (M34's setting) the lemma gives det Q = -(P + B0 s1)^2.

## Files (swarm/M32/)
`theorem.md`, `result.md`, `NOTES.md`, `cluster/README.md`;
axis lemma: `x1_axis_check.py`; invariant jets, adapted variables: `ad_gen.py`, `ad1_look.py`, `ad2_dim.py` (M25's engine
by path), `qad.py`, `q1_low.py`, `q2_stage9.py`, `q3_fp_count.py` (M31's Q-exporter by path), `msreal.sh`, `msparse.py`;
general jets at an axis-type point: `gx1_export.py` (copy of M21's export21.py with axis-type second jets), `gx2_reduce.py`,
`gx3_degrees.py`, `gx4_fix.py`, `gx5_fp_points.py`, `gx5_run.sh`, `gx6_langweil.sh`; parity-adapted model with symbolic
(P, u11): `gx7_export_sym.py`, `gx8_reduce_sym.py`, `gx9_recentre.py`, `gx10_lin.py` (TR test), `gx11_tr.sh`;
helpers `m32lib.py`, `msrun.sh`.

Reproduce the central items (repository root):

    swarm/sw run M32 swarm/M32/x1_axis_check.py                                   # axis lemma (a)-(f), dictionary: ALL OK
    swarm/sw run M32 swarm/M32/gx7_export_sym.py --p 32003 --L 9 --tag t -- -1 -2 4     # (h,g,s) = (1,6,1); 13 s
    swarm/sw run M32 swarm/M32/gx10_lin.py t                                      # (invariant eqs, det M) = [1], VDIM0 535; 25 s
    swarm/M32/gx11_tr.sh 32003 "1,-2,3/2" "3,5,7"                                 # TR test on other slices
    swarm/sw run M32 swarm/M32/q2_stage9.py --L 9 && swarm/M32/msreal.sh swarm/M32/runs/q2_L9.ms   # 55 real stage-9 jets over Q

## Appendix: the runs behind Section 3 (state of 17 Nov, 09:50)

TR test, ideal (invariant stage-9 equations, det M) (`runs/gx11.txt`; p = 32003 unless stated):

| (h, g, s) | size of M | det M (terms, degree) | invariant stage-9 jets | ideal |
|---|---|---|---|---|
| (1, 6, 1) (elliptic; g = 6h) | 7 x 7 | 26304, 34 | 535 | [1] |
| (1, -2, 3/2) (X29's second jet, excluded over Q at stage 10) | 6 x 6 | 26306, 34 | 536 | [1], also mod 65521 |
| (3, 5, 7) | 6 x 6 | 26306, 34 | 536 | [1], also mod 65521 |
| (2, -4, 1) | 6 x 6 | 26303, 34 | 536 | [1] |
| (1, 2, -1) (hyperbolic; g = 2h, torsion 0) | 7 x 7 | 492936, 62 | 534 | [1] |
| (5, -3, 1) | 6 x 6 | 559765, 41 | 536 | [1] |
| (4, 1, -2) | 5 x 5 | 26305, 34 | 536 | [1] |
| (2, 10, -1/2) | 6 x 6 | 26307, 34 | 536 | [1] |
| (1/3, 7/5, 2/7) | 6 x 6 | 26307, 34 | 536 | [1] |
| (-2, 3, -5) | 6 x 6 | 26307, 34 | 536 | [1] |
| (0, 5, 2) (h = 0) | 12 x 12 after constant-pivot elimination | not computed (cofactor expansion too slow) | - | not decided by this script |

(The size of M and of det M depends on which pivots are constants on the slice; the statement tested is the same.
The determinant-free form "M w = 0, dP + du11 = 1 has no solution on the invariant jets" (`gx10_lin.py --ker`,
`gx12_trker.sh`) exceeds 2 GB in msolve already at (1, 6, 1): not usable locally. Two more runs at 65521 could not start:
the machine had less than 1 GB free.)

Also at single F_p-rational invariant jets over (1, 6, 1), p = 17 and p = 19 (`gx9_recentre.py`): the full odd Jacobian
(28 x 32) has rank 28 and its kernel has no component along dP, du11 or the odd coordinates of levels 3, 4.

F_p-rational stage-9 jets in fibres over second jets (P, T, u11, u12, u21) (`runs/gx5.txt`, `runs/gx6.txt`):

| second jets | primes | fibres | F_p-rational points |
|---|---|---|---|
| (1, 2, 1, 3, -1) (general) | 11, 13, 17, 19, 23, 29, 31, 37 | 8 | 0 |
| random, P u11 s2 W != 0 (general) | 11 | 10 | 0 |
| random, P u11 s2 W != 0 (general) | 13 | 8 | 0 |
| random of symmetric type (P = u11 = 0), s2 W != 0 | 11 | 6 | 6 (1, 1, 1, 2, 0, 1), all with the odd coordinate c3_6 = 0 |
| (0, -1, 0, -2, 4) = (h, g, s) = (1, 6, 1) (symmetric type) | 11, 13, 17, 19, 23 | 5 | 2 (0, 0, 1, 1, 0) = the counts of the invariant system from M31's Q-exporter (`q3_fp_count.py`) |

Reading: a finite cover has on average about one F_p-rational point per fibre (observed on the symmetric type); 26
fibres over general second jets have none. This is statistical evidence that the stage-9 fibre over a general
axis-type second jet is EMPTY (so that jets with strain exist at stage 9 only over second jets of symmetric type), not a
proof; the full Groebner run for one general slice is cluster job G9a.
