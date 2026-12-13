STATUS 12:32 | now: last read of proof.md and infinite.md for consistency | since last: infinite.md §4 complete (Proposition C, (RFT), Lemma 5, heuristic reduction of the high modes); d6_general.py block L (flux factor, exact); result.md rewritten | next: final sync and return

# M181 notes

Started 11:09. Deadline 15:09.

## Done

* **Finite order, both pairings: rotation continues (CLAIM, internally checked).** [proof.md](proof.md).
  Theorem 1 (A(0)=0: j=1, (L), (R)); Theorem 2 (A(0)!=0, j finite: (L), (R)). Checks: `second_factor.py`,
  `rows.py`, `slope.py`, `poly_jets.py` (all exact, all pass).
  * `F_* = H/J` of X155 equals `rho T(calH) / ((1+eta) N(calH))`, `calH = p + F/2` (Lemma 1; exact on Solov'ev).
  * Its leading coefficient `F_j` is never constant on the closed meridian (Lemma 2).
  * Second factor of `a_21` for general A: `3 G'^2 - 2 G G'' - (2 pi' + pi^2) G^2`, `exp(int pi dI) = b^2` on an
    isodynamic join; degenerate only for `G = c/b^2`, excluded by periodicity. First factor: `S^ = -2t(1+eta)`.
  * Fixed modes at A != 0 (Proposition B), second version (12:00): on one meridian `u`, `h` and `h_0 * s_0` are
    slaved to `Y = (y, d, e, Pe)` by (M1)-(M4); `Y` solves X-rows without `s_0` (the row for `X(Pe)` is the
    commutator `[X,P] = ell k P + m D` on `e`; `rows.py` item 6), so Gronwall from the join. The two-point
    condition (T) holds on every meridian by taking the maximum and the minimum of `H` (Lemma 4(b)), hence the
    proposition holds for j = infinity as well. No resonance condition: the product trick in (M2).
    First version (commit 525f449): bootstrap in powers of xi with Landau-Kolmogorov for `Pe`; needed j finite.
    The first idea of all (limit system as in X155 §3) only works off resonance.
* **j = infinity.** [infinite.md](infinite.md).
  * Isodynamic shells are `lambda(psi) B_1` (scaling symmetry, exact); local shells exist by
    Cauchy-Kovalevskaya from one closed meridian (CLAIM); a rotational side isodynamic to all orders at T_0 with
    varying strength inside exists (CLAIM / heuristic); `defect.py` exact identities.
  * (R): fixed modes done (Proposition B). High modes open. Proposition C (conditional on (N6)):
    `sup |K-R| <= C_N (sup |H|)^N`. Lemma 5 (proved): a good point for the second factor on every meridian.
    Heuristic reduction: (N6) + regular profile (RS) should give K = R; the open band is
    `n_0 <= |n| <= h^(-sigma)`.
  * (L): open, no method.

## Exact computations

* `poly_jets.py`: X155's `D(n)` in rational arithmetic on series along a meridian. Solov'ev: degree 21,
  `D(0) = D(i) = 0`, rank 6 at n = 1 (Killing), 8 otherwise. Test reference of order j: `a_21 ~ xi^(2j)` for
  j = 1, 2 (ratios -> 4, 16). Isodynamic field: `D = 0` identically (three points), rank 6, `w`, `r` columns
  zero; six-variable `D6` has degree 16, top coefficient nonzero.
  Pitfall met: my first test reference changed `A^2` without `G^2`, which made the order 1 for both j (ratios
  -> 4 twice). The strength is `(G^2 + A^2)/rho^2`; both must move together.
* `wr_columns.py`: `w`, `r` enter the constraint rows only through `(C_i)_w = (T + p_u)^i H`,
  `(C_{i+1})_r = T (C_i)_r + D I' (C_i)_w`. So `D(n)` is bilinear in the tangential jets of `H`.
* `d6_general.py`: `D6` has degree 16 also on Solov'ev (with `D6(0) = D6(i) = 0`) and on the test reference;
  with a flux factor `lambda(psi)`, `lambda' != 0`, `D = 0` again and `D6` is unchanged.
  Note: the test reference J is not an integrable frame, so `D6(i) != 0` there is expected.

## Dead ends

* Degenerate-weight Carleman (X162's suggested test): not pursued once Lemma 1 showed that the weight's
  transversality is the same function `F_*` that the mode method handles at any finite order. With a singular
  weight `s^-beta` the elliptic gain is `sqrt((beta+1)/s)` against a transport gain `s^j`; absorption in S6 is
  by `sqrt(b)` only, so there is no room for `j >= 1` without new structure.
* `a_20` at j = infinity: the real and imaginary parts of `D(in)` are separate polynomials, so a non-flat `a_20`
  would have controlled the high modes. Refuted: all coefficients vanish on isodynamic jets (exact).
* Summing Proposition B over n: the Gronwall factor is `exp(C n^a xi)`. Polynomial losses in n are affordable
  (modes `|n| > F^(-sigma)` are negligible by smoothness), exponential ones are not. The growth is real: on the
  fast variables `X ~ (c/beta) P^2`, and `P^2 = +- r^2 n` on the two pairs of fast exponents.
* Circular attempts at j = infinity, recorded so they are not repeated: (i) six-variable slaving gives
  `Y <~ h |(w,r)|`, the two-point use of the row `H X(h + A s) + ...` gives `h |(w,r)| <~ n^b Y`; the sizes
  are consistent and nothing follows without the exact coefficients. (ii) `|Z6| <= h |X Z6|` alone allows
  `exp(int d xi / h)`; with the interpolation bound on `X Z6` it gives exactly Proposition C and no more.

## Next steps

* Referee for proof.md §4 (new, second version) and §3.
* (N6): prove `deg D6 <= 16` by the weight argument of X155 determinant §2 restricted to six columns, and
  `a16 != 0` on the join by a leading-symbol computation (the fast block is invertible; the slow pair (s, h)
  is observed through `J s`).
* j = infinity, high modes: write steps 1-3 of infinite.md §4 with estimates for `|n| >= h^(-sigma)`; then the
  band `n_0 <= |n| <= h^(-sigma)`. There the question is a linear one on the join alone: for which n does the
  exact relation of step 3 (a linear differential operator in `H` of order at most 7, coefficients from the
  join) have a real periodic solution of zero mean. A weak form (integrate the relations against test
  functions along the meridian) removes the derivative loss and turns (RS) into such a spectral condition.
* Write the Nirenberg-Nishida scale and the Duhamel remainder for infinite.md §3.
* Interval-arithmetic proof of the sign change of the closing integral (infinite.md §1).
