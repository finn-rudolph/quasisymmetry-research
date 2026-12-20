STATUS 07:52 | now: closure along the new curve Gamma_3 (cubic index one + shear on the lambda=2 conic) | since last: exact conic run with free j2: Q2[-2,0] now fixes j2 = W(H W^2-1)/2 instead of W, two equations F_s=G_s=0 in (A,v,W) remain -> a CURVE of moving cubic-first P5 geometries (X158's point is its j2=0 section) | next: half-turn closure on the curve; lambda=4/3; circle fibre (item 2); theorem

# M278 notes

Started 2026-12-20 06:56 EST. Deadline 10:56 EST.

## Log

- 07:50 `conic_shear.py`, `conic_solve.py` (X87 engine on X158's conic ring, `Sources(r, dict(j4=0))`): at lambda = n/omega = 2
  with both cubic pairs and free j2 the index-three pair vanishes (C43[6,0], C42[6,0]); after the lower pivots
  Q2[-2,0] = -(16/3) W (j2 - W (H W^2 - 1)/2), H = A v^2 + 5A + 6v, I2 = W (v + A). So j2 is solved and W is free.
  All other P5 Laurent coefficients are multiples of one polynomial F_s (from Q3[-2,0]) except G_s (Q4[-2,0]).
  Exact, internally checked. Conditional on the conic ansatz (X158 Lemma L is proved only at j2 = 0).
- Convention point found while reading X166 Sec. 2: forcing j2 = 0 from a first addition of degree j uses the radial
  force equation at degree j + 2. For j = 2 that is the beta_4 equation (solvability only; its right side reads b
  through 4). The brief's jet has beta through 3. So "quadratic first => j2 = 0" needs the solvability of the
  degree-4 radial equation as part of the notion of a fourth-order jet. To be stated in the theorem.
