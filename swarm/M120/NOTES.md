STATUS 08:30 | now: building exact line certificates in a weighted formulation with NO guards (found: the 29 equations are weighted-homogeneous; r2 is in the radical mod p at every point tried, also at g = 0, b = 0 and at infinity) | since last: weights found, msolve with Kummer weights does the whole line b = 0 in 0.7 s without any guard | next: cofactor supports on a line; the pencil of lines through the origin as a one-parameter family over P^1 with no excluded value

# M120 notes

(started 2026-11-29 07:20; limit 17:20)

## Findings so far (all CLAIM unless marked)

1. **Weighted homogeneity (exact, `lane/hom.py`).** With kappa = d_x d_y chi(0) restored (normalised to 1 by (N2)),
   the 29 selected stage-15 equations at a = 0 are weighted-homogeneous: kappa, b, g of weight 1; r_k, i_k, b_k, t_k1
   of weight k. Degrees 4..12 (the step k of Delta P_k). Reason: chi_lambda(p) = chi(lambda p)/lambda keeps (N1) and
   multiplies degree-k data by lambda^k. Each equation also has a z-parity (b, g, i_k, b_k, t_k odd).
   So the (h0, g0)-plane at kappa = 1 is the chart kappa != 0 of P^2 = {(kappa : b : g)}; lines through the origin
   of the (b, g)-plane are the cheap direction (the line coordinate is the grading variable).
2. **No guard is needed (CLAIM, msolve mod 65521 and 65519, `lane/ms_raw.py`, `scratch/lane/pt_test*.py`).** On the
   raw 29 equations, Rabinowitsch target r2 gives `[1]` at (kappa, b, g) = (1,1,0), (1,0,0), (1,0,1), (1,1,1), (1,1,8),
   (1,-1,4), (0,1,1), (0,1,0), (0,0,1), (0,1,-3), (0,2,7), (0,1,8), (0,1,-1), (0,0,0): also at g = 0 and at infinity
   (kappa = 0). t2j1 is `[1]` at all of these except (0,0,1). So the conjecture: r2 lies in the radical of the
   homogeneous ideal I^h outright.
3. **Weights make lines trivial for F4.** The raw line b = 0 (kappa = 1, g an unknown, no guard), target r2:
   unweighted msolve is killed at 3 GB; with the Kummer substitution v -> v^weight it is `[1]` in 0.7 s and 0.05 GB,
   F4 matrices at most 4318 x 5635, S-pair degree at most 11 (`scratch/lane/ms_lineb0_K_v2.log`).
   The whole plane (b and g unknowns) with weights: killed at 3.5 GB after 150 s: not a result (cluster candidate).
4. Linearisation along the symmetric family S = {r = i = t = 0}: the 29 x 15 Jacobian has rank 15 at generic points
   of S (rank 12 = full for levels <= 5 from groups <= 5; rank 8 < 9 from groups <= 4) (`scratch/lane/lin_rank.py`).
5. At infinity (kappa = 0, b and g free): r2^4 is in the ideal already in weighted degree 8 (Singular mod 32003,
   `lane/radprobe.py --fix k=0`).

## Dead ends
- Homogeneous truncated std (Singular, raw system, saturation by kappa and g on the fly): no element divisible by
  kappa or g up to degree 14, first at 15; too slow beyond 16 (`lane/satstd.py`).
- Singular `lift` mod p in the brief's (sigma) chart with dp order: more than 1.4 GB and 30 min, killed.

## Plan
- Line certificates (pencil of lines through the origin, parameter (b : g) in P^1, nothing excluded): supports from
  a cofactor computation mod p, then M112's rank certificate with the parameter in the coefficient field, and the
  rank-drop set controlled mod one prime (reduction P^1(Qbar) -> P^1(Fpbar) is everywhere defined, so no
  p-integrality problem).
