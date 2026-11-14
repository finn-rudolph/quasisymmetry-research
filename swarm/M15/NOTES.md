# M15 NOTES: class (b) at chart stage 11 (continues M2, M9)

STATUS (14 Nov 13:45): started. Read M2, M9, M8 results, L5 chart_system, referee round 3 (M2, M8, M9 sections).

## Setting (from M2/M9)
s-gauge chart (p, b, s), u = d_s, sfix layout (`swarm/M2/m2lib.sfix_chart`), fixed slice C0 = .7, |u0| = 1,
e_s(0) = 1 (free slice: C0, |u0| free). Stage N = equations of level <= N. Stage N affine in levels > N/2.
Known: pi_6(Z_10) is a 6-dim (8 free) family at M2's point and on M9's branch b1; stage 11 adds 19 conditions
(elimination rank 805 of M11 870 x 845; 65 = 46 + 19 conditions on the 6-jet). Local residual .021 (M2 point),
2.06 (b1, larger coefficients). Files: swarm/M2/fh_fs10_N10_mp.npy (M2 stage 10), swarm/M9/runs/brr_b1_N10.npy (b1).

## Plan
1. Global search of pi_6(Z_10): constrained Gauss-Newton on Z_10 (full 10-jet, F10 = 0 kept exactly) for the
   level-11 conditions g = Q^T F11_new(y + 0) (Q = cokernel of the top block T11, which depends on the 1-jet only);
   many starts (branches, random moves along the family), rho-scaled coordinates.
2. Exact statements mod p where possible (counts, forcing identity).
3. Relate the stage-11 count to M8's codimensions.

## Results
(none yet)

## Dead ends
(none yet)
