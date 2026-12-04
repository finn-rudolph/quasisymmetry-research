STATUS 13:53 | now: p = 7 census running (49 slices, ~40 min, controls pass); p = 11 sub-slice test | since last: census code built (P-coordinates, 9 grid coords + line solve, symbolic N_6/N_8, vectorized Hurwitz), Killing control exact per slice; FINDING: at p = 7 a 5-dim set of non-Killing survivors to order 30 that is a char-7 artefact (mod-7 Jacobian rank of N_0..N_30 saturates at 7 = p, also at X31 points, whose true dim is 3; at p = 11, 13 X31 reaches rank 9) | next: confirm at p = 11; census needs p >= 13; cluster requests for p = 13, 17

# M141 notes

## Route (13:35)
- P-coordinates: treat the odd jets P1, P3, P5, ... of P at s0 as free coordinates. Then every condition
  N_2m = D^2m Xi-hat|Fix and C3^(2m) = D^2m C3hat|Fix is affine in lam = (c30, c12, j2, I4) (D does not touch lam).
- C3^(2m) = T0 P_(2m+3) + (lower, affine in lam).
- Plan: 9 grid coordinates (k0, T0, nu, b20, b02, I2, pp, P1, P3); (lam, P5) on a line from N_0, C3^0, N_2, C3^2
  (4 affine equations in 5 unknowns); N_4 quadratic on the line; then P7, N_6, ... at the survivors.

## Results so far (13:53)
- `lane/jets.py`: N_0..N_8 and C_0..C_6 on Fix in P-coordinates (exact over Q; 415, 3228, 17067, 70542, 243345 terms;
  C: 106, 725, 4113, 18242). All affine in lam; N_4 linear in P5; C_2m = T0 P_(2m+3) + lower (checked in census.py).
- `lane/field.py`: vectorized online Hurwitz evaluator of the reduced field; agrees with brief/controls_p.py at 6
  random points to order 9 mod 10007 (`lane/test_field.py`).
- `lane/census.py`: the census. Stage 1 on the grid (k0, T0, nu) in (F_p^*)^3, (P1, P3, b20, b02, I2, pp) in F_p^6 by
  float32 matrix products (exact); (lam, P5) from N_0, C_0, N_2, C_2 by batched elimination (rank 4: a line; lower
  rank: a plane etc., all enumerated); N_4 on every F_p-point of the solution set; then P7, N_6, P9, N_8 symbolically;
  then Hurwitz to order K with consistency asserts (P3, P5, P7, P9 and N_0..N_8 equal from the two code paths).
  Positive control per slice: the Killing points counted independently by the Hurwitz code all survive (exact).
- p = 7, slice b20 = 0, b02 = 3: 224 non-Killing survivors of all orders <= 30, none X31, mostly generic orbits.
  Jacobian (`lane/jac.py`, mod p^2 differences): rank 7 at every one, tangent dim 5. The same rank 7 at all 136 X31
  points mod 7, though X31 is 3-dim; at p = 11, 13 X31's points reach rank 9 (tangent dim 3). 7-adic Newton lift
  (`lane/lift.py`) fails for both (X31 at step 2): inconclusive at degenerate points.
  Reading: in characteristic p the conditions N_n of order n >= ~2p are dependent at these points (p-curvature
  X^p is a derivation); the census mod p cuts at most ~p independent conditions. With 12 coordinates p = 7 (and
  probably p = 11) cannot decide; p >= 13 needed. Evidence: exact mod p data; mechanism heuristic.
