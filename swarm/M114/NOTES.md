Last updated 2026-11-28 01:34 by M114 (Claude Opus 5.5)

# M114: the (AX_p) statement for the user's experiment (`~/Code/astra-AXp/STATEMENT.md`): how it was checked

## What the statement is

A Cartesian, self-contained form of (AX_p) [5120c321] in the shape of `~/Code/astra-AX/STATEMENT.md`:

- jets `(B, psi, P, l)`: `B`, `psi` polynomials of degree <= L-1 (B_x odd, B_y, B_z, psi even in (y, z)), profiles
  `P`, `l` polynomials of degree <= L;
- conditions of stage <= L: the coefficients of degree <= L-2 of `R1 = F curl B + P(psi) G + l(psi) F B`,
  `R2 = div B`, `R3 = B.grad psi`, `R4 = G.grad F` (`G = B + grad psi x B = F u`; R4 is M35's `Qn`, a consequence of
  R1-R3 where P != 0 one degree higher, so it is needed at the top degree to match the engine's stage);
- normal form (N1) B(0) = e_y, (N2) d_x B_y(0) = 1, (N3) psi(0) = d_x psi(0) = 0; parameters h0 = -d_x B_z(0),
  g0 = -2 psi_zz(0), s0 = s(0), p0 = P(0), l0 = l(0); `s(x) = S_u(e_x, B x e_x)`, `m(x) = c(psi)(u_y + i u_z)` on the
  axis, `c = exp(int_0^t l)`. m is M35's m_v exactly; s is s_u = s^ + l a^2/2, equal to M35's s^ to first order, which
  is all (AX_p) and Lemma F_p use;
- the weakest form Theorem A_p [190c9e49] needs, checked against M35 `theorem.md` Sec. 4-5 and X53's scope
  [4b2a142b]: each part at its own stage, the stage depending on the parameter point, parameters restricted to
  p0 != 0 and g0 (g0 - 4 hh + 4 s0) > 0 for (i), g0 (g0 - 4 hh) > 0 for (ii-a), (ii-b), hh = h0 + (p0 + l0)/2 (definite
  transverse Hessian of psi at the crossing of an elliptic axis; C(p) != 0 gives p0 != 0). The proof applies (AX_p) once,
  at a crossing, and needs exactly s^ = s^' = 0, m_v'' = m_v''' = 0 there (Lemma F_p). The jets of an analytic solution
  (normalised by a translation along l, a rotation about l, B -> alpha B, x -> lambda x with P, l transformed, and a
  constant added to psi) lie in J_L for every L; R4 vanishes on it because div u = 0 where P(psi) != 0.

## Checks (all exact over Q unless said)

1. `cartelim.py L seed [sym|num] [h0,g0,s0,p0,l0]`: written from the statement, independent of the engine except
   for the parametrisation of the line coordinates (B_y, B_z, psi and (psi_yy + psi_zz)/4 on the axis) by M35's
   adapted unknowns (dictionary of M35 Sec. 0). Every other Cartesian coefficient is solved degree by degree from the
   residuals: the linear part at each degree is a constant matrix; all non-line unknowns are pivots (asserted); the
   solution is re-verified by recomputing the residuals; parity-forbidden residual coefficients vanish (asserted). The
   left-over combinations are the conditions, polynomials in the adapted unknowns.
   - (1) Round trip: the statement's definitions on the Cartesian jet give back h0, g0, s0, d_y^2 psi(0) = 0,
     d_x^2 psi(0) = -(g0/2 - 2 hh + 2 s0), s(x) = s^ + l(psi_0) a^2/2 (to x^(L-3)) and m(x) = m_v (to x^(L-2)) as
     polynomial identities in all adapted unknowns.
   - (2) Ideal comparison with `qslib.engines.pcross` (M35's engine over Q, conditions E_n[X^r], n + r <= L-1, same
     parameters): both systems are reduced by pivoting on unknowns that occur affinely with a constant coefficient.
     Triangular in both (p = g(N)): membership is substitution, both ways (exact). Otherwise, with the same pivots:
     the Q-span test, or Groebner bases of the set-aside parts (`SING2=1`, Singular).
2. `lambda_rank.py 7`: the constant linear part of the residuals at degrees 0..7 (L <= 9), restricted to the
   non-line unknowns, has a square block whose determinant is a non-zero constant, independent of p0 (and of h0): the
   slaving is unique at every parameter point, not only at the random ones.
3. `statement_check.py jet.json`: a second reader in sympy, written from the statement's text, on exact jets
   exported by `cartelim.py` (`JET=...`): a random point of the engine's stage-L variety (pivots solved from random
   non-pivots), or a Killing jet (`KILLING=1`, s0 = 0). It checks V_L, parities, (N1)-(N3), all 6 C(L+1, 3) conditions,
   the parameters, and s_1, n_2, n_3 against the engine's values; three negative controls (one coefficient of B_x,
   psi or P changed) must break a condition.

| Run (`runs/`) | Result |
|---|---|
| L = 6, 7, 8 at random parameters (`L6_6`, `L7_7`, `L8_8`, `L8_28`, `L8_41`, `L8_42`), s0 != 0 | round trip OK; ideals equal (both triangular) |
| L = 7, 8 with s0 = 0 (`L7_43_...`, `L8_44_...`), h0 = 0 (`L8_45_...`) | round trip OK; ideals equal (triangular, or same pivots and Q-span) |
| L = 8 at (1, 6, 1/2, 1/2, -1/3), in the scope of (i) (`L8_32_i`) | ideals equal; exact jet `jet_L8_i.json` passes the second reader |
| L = 8 at (1, 6, 0, 1/2, -1/3), in the scope of (ii) (`L8_31_iib`) | ideals equal; Killing jet `jet_L8_killing.json` passes |
| L = 7, seed 7 | exact jet `jet_L7_s7.json` passes the second reader (s0 != 0, n2, n3, s1 != 0) |
| L = 9 (seeds 9, 19): first stage with level-8 conditions | round trip OK; same 14 pivots; 5 non-triangular polynomials each; equal over Q(nr2, ni2, a2, nr3) (`L9_s9_gen`, `L9_s19_gen`), i.e. at the generic point of these 4 unknowns. The full Groebner comparison in 9 variables mod 65521 is unfinished (Singular killed at its 1500 s limit, `L9_s9_mod65521_UNFINISHED.txt`) |

## Open points

- L = 9: equality shown at the generic point of (nr2, ni2, a2, nr3) only; the full comparison (a Groebner basis of
  5 polynomials of degree up to about 16 in 9 variables) did not finish in 25 min mod p. L = 6, 7, 8 are exact.
- The parenthetical after (ii-b) (the inequalities = definite transverse Hessian of psi) states a derived identity;
  strike it if it counts as a hint.
