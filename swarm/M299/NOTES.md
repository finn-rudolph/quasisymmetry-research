STATUS 12:45 | now: resumed on Opus after the usage stop (12:24-12:40; no runs were open); y = 0 tower at order 5, then the mixed place | since last: G' cross-checked on X162 raw rows and in M126 (V5, check_alpha_modp.txt: [l^-5]w11 = -72 y(1+y^2)); on the y = 0 branch of G the order-4 conditions follow from orders 2, 3 (genpole_y0b.txt) | next: order 5 on y = 0; mixed place K ~ l^-2, x ~ xi/l with X151's arc as control; final result.md by 15:00

# M299 notes

Start 11:00 EST, deadline 15:00 EST (20 Dec 2026). Result: [result.md](result.md). Proof: [proof.md](proof.md).

## Conventions
- w := u/2 - n (so G = w^2 e^2; w = 0 is G = 0; conic: w = omega - n constant).
- Stratum coordinates: K and S := -K sigma = e sin(phi) on the conic S^2 = -K^2 + 2AK - 1. D K = -S u, D S = (K-A) u.
  (p, Y) = w (a, b), a = -S/K, b = A - 1/K, x = n S / K.  e never appears, only e^2 = A^2 - 1.
- M_B = Rot(alpha) M_0 Rot(-beta), phi = 2 beta, alpha' = I_2 + w A (Lemma 1 of M277 on the stratum).
- lambda = l - l0 at a singular place. [lambda^j] F = Laurent coefficient.

## Done (each with file; evidence in result.md)
1. `rows.py`: the three rows on the stratum as polynomials (Q2 42 terms, C32 365, Q3 1154). V1 `check_rows.py`.
2. `pole.py`, `lowest.py`: Laurent expansion at a pole of w; the identity
   [l^-5]C32 = (e^2/n)[l^-1]Q2 + (i e^2 (6 a0 + 7n)/n)[l^-2]Q2 + 12 i A (A^2-1).   V2 `check_pole_modp.py` (raw rows).
3. `reduce.py`, `show_g.py`, `algebraic.py`: g1 quadratic in v; Res_v(g1, X g1) of degree 13 in w, Res_v(g1, g2) of
   degree 16; top coefficients non-zero for all constants.  => algebraicity.
4. `q2form.py`: Q2 in collected form (proof.md (1.1)); resonance polynomial 4 i e^2 (r-1)(r+1)(r-2)/r.
5. `m126_pole.py` (V3): same obstruction in M126's vacuum hierarchy: [l^-5] w11 = 96 i A (A^2-1).
6. `polesys.py`, `polesub.py`: msolve unit ideal mod 65521 for the Laurent system (first sign of the theorem).
7. General data (no stratum): `genpole.py` (Laurent coefficients, exact), `genpole3.py` (identity (6.1)),
   `genpole_x1.py` (Y has at most a simple pole), `check_genpole_modp.py` (V4, X162 raw rows + M126 vacuum),
   `genpole_alpha.py` (pole of x, K regular: -9 y (1+y^2)), `genpole_y0.py` (the branch y = 0 through order 5),
   `genpole2.py` (first order-by-order look; superseded by genpole3.py), `genpole_ser.py` (series class).
8. `check_alpha_modp.py` (V5): G' on X162's raw rows (own Laurent engine mod 1000033) and in M126's vacuum hierarchy
   ([l^-5]w11 = -72 y (1+y^2) after C3 is solved for x1), 4 trials. PASS.
9. `genpole_y0b.py`: on y = 0, E2 = [l^-2]Q2 is linear in pp; E3 = [l^-1]Q2 and [l^-5]C32, [l^-6]Q3, [l^-4]C32,
   [l^-5]Q3 are linear in (kap3, x4); the order-4 conditions C4 - (kap1+2x0)E3, M4 - (3kap1 x0-20n^2-28x0^2)E3
   vanish modulo E2. Order 4 is dependent. (Correction: the earlier sentence "six c-free equations on six pole
   data" in result_1.md / proof.md §6 was a count, not a computation, and is wrong at order 4.)

## General pole: leading balance by hand (matches genpole.py)
Raw Q2 (M277 q2_print.txt). Simple pole of k, x regular: p = -1/lambda, Y = y/lambda, K = kappa/lambda^2.
Order lambda^-4: (8/3)(pp''+YY'') = (16/3)(1+y^2); (8/3)(p'^2+Y'^2) = (8/3)(1+y^2); -(16/3)p^2 p' = -16/3;
-(16/3) p Y Y' = -(16/3) y^2; (2/3) K p' = (2/3) kappa.  Sum (8/3)(1+y^2) + (2/3) kappa = 0: kappa = -4(1+y^2).
Y ~ Y2/lambda^2 is impossible: [lambda^-6]Q2 = 16 Y2^2.

## Dead ends
- msolve on the general pole system (positive dimension, 15-19 unknowns): SIGSEGV at 2.3 GB, twice. Replaced by the
  order-by-order identity. Do not repeat on the workstation; if wanted, a cluster job with 64 GB.
- `genpole2.py` takes numerators equation by equation; its "constraint" carries spurious factors
  (y^3 (1+y^2)^7 (14 x0 (1+y^2) - kap1)^2). The clean statement is genpole3.py's identity with polynomial multipliers.

## Next steps (if a fresh agent continues)
- Mixed places for general data (K and x both singular), zeros of K: same scripts with another ansatz in `build()`.
- The tower on y = 0 of Proposition G: solve the six c-free equations of orders 2..5 (`genpole_y0.py`) for the pole
  data; then orders 6.. give conditions on the constants. Control: X151's arc.
- (done, V5) Cross-check G' (pole of x) in a second engine.
