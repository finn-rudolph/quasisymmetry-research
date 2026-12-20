STATUS 13:48 | now: done; final sync | since last: control at X151 arc place: Y double pole excluded (-(31/2)y^3), arc branch open; V6 cross-check of Proposition M (X162 raw rows mod p + M126) PASS; result.md written; NEW exact exclusions for two free functions: K ~ l^m with x ~ xi/l, xi(1+xi) != 0, impossible for every real m < 1 (Q2 + C32); zeros of K of order > 1 impossible (Q2); simple pole of K with x regular impossible (C32 = 3i kap0/2 after Q2); x regular at a pole of K of order 3, 4, 5, 6: C32 leaves -(3m(3m-2)/4) y^3 != 0 (random rational points; one formula, which at m = -2 is G's -12y(1+y^2)); y = 0 of G consistent through order 5 | next: final sync by 14:45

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
10. `genpole_y0c.py`: order 5 on y = 0: after pp (E2; coefficient 4(n^2+x0^2)/3) and kap3 (E3; 128 n^2), C5 is
   linear in x4 with coefficient -49152 n^2 (n^2+x0^2); after x4, M5 = 0 identically. No condition through order 5;
   the c-constants have not entered yet.
11. `genpole_mixed.py` (integer m = -6..2) and `genpole_mixed_m.py` (symbolic real m): K ~ kap0 l^m, x ~ xi/l with
   xi(1+xi) != 0, Y ~ -kap0 xi(1+xi)/(2n) l^(m-2). Leading groups unique on all of m < 1:
   [l^(2m-6)]Q2 = kap0^2 xi^2 (1+xi)^2 (xi^2 + (23-11m) xi + 4(m-2)(m-5))/(6n^2) (hand value confirmed),
   [l^(3m-8)]C32 = kap0^3 xi^2(1+xi)^2 c(m,xi)/(48 n^3), Res_xi = 144(m-5)^2(m-2)^3(4m-9)(13m-31)^2: no root m < 1.
   So these places are impossible for every real m < 1 (poles of K, K regular, zeros of order < 1). With Q3 instead
   of C32 one root m = -1.5231... would survive.
12. `genpole_zero_m.py`: m > 1, any xi: [l^(-4m)]Q2 = n^4/(6 kap0^4) != 0 (Q2 alone). 0 < m < 1, x = o(1/l):
   [l^-4]Q2 = (2/3) m^2 (m+3) != 0. 1/2 < m < 1, xi = -1: 5m(m-2)^2/6 != 0.
13. m = 1 (`genpole_mixed.txt`, `m1_third.py`, `genpole_m1.py`): leading coefficients of all three rows contain
   (kap0^2 xi^2 + n^2)(kap0^2 (xi+1)^2 + n^2); the third factors have no common root (needs Q3; Q2 + C32 alone leave
   xi = -44/29). F1 (n = i kap0 xi): the three lowest orders of all rows vanish identically. F2 (n = i kap0 (xi+1)):
   second order carries (w - 1/2)(i kap1 w^2 + n x0), w = xi + 1. On F1 and F2 one complex strain p +- iY is regular.
14. `genpole_xreg_m.py`: x regular, K ~ kap0 l^m, m < 0, Y ~ y l^s (s >= m): -1 < m < 0 impossible ((2/3)m^2(m+3));
   m < -2 with s != m/2 impossible; regime B (-2 < m <= -1, s = -1): Q2 gives y = +- i m/2; regime C (m < -2,
   s = m/2): kap0 = -4 y^2; in B and C the leading C32, Q3 coefficients are multiples of the Q2 one.
15. `genpole_BC.py B1 +-1` (m = -1, y = +- i/2): after Q2 is solved for x2, x4, x5: [l^-4]C32 = +- 3 i kap0/2 != 0.
   A simple pole of K with x regular is impossible.
16. `genpole_BC.py C4|C6|C3h|C5h ... fast` (regime C, m = -4, -6, -3, -5; the odd ones in mu = l^(1/2)): exact
   elimination at 3 random rational points each. Q2 is solved through its known orders; the first non-zero C32
   coefficient, at l^(3m/2-2), equals -(3m(3m-2)/4) y^3 at every point (all other data random). In the form
   (3m(3m-2)/16) y kap0 it also gives G's -12 y(1+y^2) at m = -2 (kap0 = -4(1+y^2)). CLAIM-level (random points,
   not a symbolic identity), but the agreement is exact at 12 points for 4 values of m.
   Pitfalls met: (i) leave the newest unknowns symbolic, give the base data random values, else a coefficient is not
   constant; (ii) evaluate solved expressions repeatedly (compose is one pass); (iii) sympy factoring over Q(i) of
   coefficients with many variables takes > 15 min: factor only small ones.
17. `check_mixed_modp.py` (V6): Proposition M at m = 0, -2, -4 on the raw rows with the mod-p engine of V5 (formulas
   hold), and in M126 for m = 0, -2: C3's first order moves up at the root of q_m, and w11 != 0 there at C32's order.
   w11's leading coefficient is not a multiple of c_m (non-zero at a root of c_m, mod 200017). m = -4 needs N > 18.
18. Control at X151's arc type of place (`genpole_BC.py D2`, `D2y0`): m = -2, residue -1. Q2 forces x0 = 0 (hand:
   lowest group (2/3) m (4m-5) y^2 at Y ~ l^(m-1)). Then Y = y l^-2 + ...: C32 leaves -(31/2) y^3 after Q2 (3 random
   points), so y = 0. With y = 0 ([l^-4]Q2 fixes pp): the first surviving C32 coefficient ([l^-5]) is not a
   function of the residue y1 alone. Open; contains the arc (Y regular). The method does not exclude the arc.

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
- Open places (proof.md §6.2 table): x with residue -1 at a pole of K (contains X151's arc at m = -2) and at a zero of
  order <= 1/2; x regular with -2 < m < -1 (Puiseux); m = 1 families F1, F2; the y = 0 branch of G beyond order 5;
  x with a pole of order > 1.
- Turn the regime-C formula -(3m(3m-2)/4) y^3 into a symbolic identity for all real m < -2 (weights with symbolic m
  as in genpole_mixed_m.py, carried two orders further).
- (done, V5) Cross-check G' (pole of x) in a second engine.
