# Referee log, X86 session 2 (continuation: K0 != 0 at the four rate points)

Referee (Opus), 5 Dec 13:45-, cores 0-7, at most 3 GB (runs at 1 GB each). All commands from the repository root.

## Reruns of the lane's transcripts (`rerun.sh`)

`SW_CORES=<c> SW_MEM_GB=1 swarm/sw run X86 <script> <args>`; all six byte-identical to the committed transcripts
(`rerun_times.txt`): kappa_chart lane -1 0 (20 s), physical (5 s); kappa_fibre lane (14 s), physical (4 s);
kappa_compare (29 s); kappa_screen (8 s).

## Own engine (no lane chart code, no fork F code)

Rows: fork E's physical engine `review/E/own_phys.py` (X84 referee rows `eng.py`, physical E = tD, Laurent part
returned separately), built at truncation order 4. Written here: the Laurent conversion P/T, the physical
J = (3 E(H30 full) + W31)/A with E(P/T) = (E P - 2 lam P)/T, T = w A^2/(F_b + n), the rate substitution
h = (1+r)/(3r-1) + eps, and the solve.

- `own_cubic.py <profiles> <target>`: the six RAW rows W30, W31, H30, J, H41, H42 (no covector projection), solved
  order by order in z with n, A, eps as series and r symbolic; pivot minors chosen to be units at the target;
  residuals of the other rows; at order 3 the combinations that annihilate the order-2 residual vector identically
  in r.
  - `rand1 P3`, `rand1 P4` (326 s each, sharing one core): order 1 consistent for all r (n1 = 16c/(3r-1) - 8d,
    a1 = 0). Order 2 residuals of W31, H41, H42 on the (W30, H30, J) graph are r(r+1)(29r^2+14r+5)/D times a
    vector: NOT identically zero, vanishing at r = -1, 0 to first order. The combinations annihilating them
    identically in r have multipliers (3c+2d)/(128cd), -(3c-2d)/(128cd) at P3 (the lane's covector b of H41, H42
    there) and give at P3: 6(c-2d)/(cd), -2(3c+16d)/(cd); at P4: 48(2c-d)/(cd), -16(16c+3d)/(cd). Exactly the
    lane's P_H41, P_H42 cubics.
  - `rand1 P89`, `rand2 P89` (62 s each), `sym P89` (all 13 profiles symbolic, 182 s): identical outputs. On the
    (W30, W31, H30) graph: a2 = -256/(kap q) mod p; H41, H42 order-2 residuals identically 0; order-3 residuals
    48(r-1)^2(+-2c+(3r-1)d)/(cd(3r-1)^2 q) (the lane's). J's order-2 residual is
    -32(29r^2+14r+5)/((3r-1)q), a unit at both roots of p (mod p: 1552(3r-1) / (23(111r-29)/4)).
  - `rand2 P34` (218 s) and `sym P34` (all profiles symbolic, 478 s): both points in one run; identical to the
    rand1 values (a2, e1, multipliers, the four cubic coefficients).
- `lane_J_fibre.py lane|physical`: the same J z^2 coefficient on the lane's own graph in both lane engines
  (`lane_J_fibre_lane.txt`, `lane_J_fibre_physical.txt`).
- `own_screen.py 5 ordinary|U0|V0|D2`: first-order kappa screening with clock A. Ordinary: H30 residual
  kap(hr-1)/12 = -(4/3) kap F_b; physical J 28 kap F_b (the lane's frozen J has -4 kap F_b; the two differ by
  -24 (s/A) H30, s/A -> -1). U0: W30 -kap(h+1)(3h+1)/(128d). V0: W30 kap(r+1)(3r+1)/(128c). D2: J
  -kap(r^2+4r+1)/(8(4r+1)) = -2 kap F_b. All vanish at kap = 0. Equal to the lane's and REVIEW_1's.
- `cmp_J.py`: at (r, h) = (2/7, 5/3) and fixed rational profiles, the linear coefficients of W30, W31, H30, D H30,
  J in the lane's frozen and physical tables and the own frozen J agree coefficient for coefficient.

## A pitfall met here

A first version of `own_screen.py` and `cmp_J.py` built fork E's engine at truncation order 3. Then E(P) for the
Laurent numerator P = -(4/3) K0 A^3 (degree 4) is truncated to zero, and J loses its term 28 kap F_b A: the J
residuals came out 0 (ordinary) and -15x the lane's (D2). Rebuilt at order 4, everything agrees. `own_cubic.py` was
always at order 4. Rule: for a divided derivative row the engine order must be at least one above the weight
of the divided row, and the Laurent numerator must be differentiated before truncation.
