STATUS 12:54 | now: done, returning | since last: Proposition B's range in n widened to |n| <= c xi^(-2/3) by weighted norms (weights_check.py, exit 0), Theorem D hypothesis now Rf <= C xi^(-1/3+kappa); corrected the description of Rf (not a frequency), marked the n^(-1/2) scale of the band as heuristic; bilinear_check.py (exact, exit 0) | next: none; open items under Next steps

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
  * (R): fixed modes done (Proposition B). High modes open. Lemma 6 (12:30): `deg D6 <= 16` by weights and
    `a16 = J^2 I' det(fast) K`, `K` = X155's first factor; exact at three points (`n6.py`, ratio 1). So
    Proposition C is unconditional: `sup |K-R| <= C_N (sup |H|)^N`. Lemma 5 (proved): a good point for the
    second factor on every meridian. Theorem D (CLAIM in outline, 12:36): with `Rf(xi) = sum_k sup|T^k H| /
    sup|H|` on the meridian, modes `|n| >= C Rf^2` are killed by one good point of the polynomial (Lemma 8) and
    transport of the scaled pair (w, r) along the meridian (Lemma 7, needs (G): a16 without zero on the join);
    modes `|n| <= c xi^(-2/3)` by Proposition B with polynomial n-dependence. Gronwall factor exp(C n^(3/2) xi)
    with the weighted norm `|y| + |d|/lam + |e|/lam^2 + |Pe|/lam^3`, `lam = sqrt|n|` (12:50; before that
    unweighted, exp(C n^3 xi) and range xi^(-1/3)). `weights_check.py` (exit 0) recomputes the exponents
    from rows.txt: X-rows at most lam^2 on Ytilde and lam on U + h; R/n at most lam; T upsilon lam^2;
    T sigma lam^4 on Ytilde and n on U + h.
    So K = R if `Rf <= C xi^(-1/3+kappa)`. Open band: `c eps^(-2/3) <= |n| <= C Rf(eps)^2`.
    `Rf` is not a frequency: about nu^7 for a profile of one frequency nu. Until 12:51 the text called it
    one and described the band as profiles of tangential scale n^(-1/2); that is only the heuristic sharp
    form. Hand count: `a_(21-q)` contains `T^a H T^b H` only with `(a-1)^+ + b <= 3 + 2q`, which gives the
    threshold `|n| >= C N^6`, `N = max_k (sup|T^k H|/sup|H|)^(1/k)` (not checked).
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
* `bilinear_check.py` (exit 0, under 3 min): reference J with j = 1, xi = 0, 1/20, 1/40, 1/80, 1/160, exact rationals.
  `D(n)` is identically zero at xi = 0; `a_i(1/80)/a_i(1/160)` is in [3.99, 4.16] for all i = 3..21
  (4.02 for i = 21, 4.15 for i = 3) and tends to 4. `a_i/a_21` at xi = 1/160 grows to 1.8e19 at i = 4,
  and `a_19/a_21` is about -1e4, so roots of `D` of modulus about 100 are possible at this reference (roots
  not computed); that would be the size of `C_1` in Lemma 8 there.
* `n6.py`: weights give `deg D6 <= 16`; `a16 = J^2 I' det(M_f) K` exactly at three points (ratio 1).
* `factor_check.py`: `a_21 = det(M_f)^3 K det_slow`, `det_slow = -J^4 I'^6 d`, `d` the closed form of
  `second_factor.py` part B, and (19) of X155 determinant §4: all exact on Solov'ev and on the test reference.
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

* Referee for proof.md §4 (new, second version) and §3, and for Lemma 6 and Proposition C of infinite.md §4.
* j = infinity: write Theorem D of infinite.md §4 line by line (Lemmas 7, 8, the n-dependence of (M1)-(M4));
  remove (G). Then the band `c eps^(-2/3) <= |n| <= C Rf^2`
  (first sharpen both ends: fast block in diagonal form for the lower end, weights of the jets of `H` and a
  scale-aware Lemma 5 for the upper end). There the question is a linear one on the join
  alone: for which n do the two relations that the rows C_6, C_7 impose on the transported pair (w, r) (linear
  differential operators in `H` of order at most 7, coefficients from the join) have a real periodic solution
  of zero mean. A weak form (integrate the relations against test functions along the meridian) removes the
  derivative loss.
* Write the Nirenberg-Nishida scale and the Duhamel remainder for infinite.md §3.
* Interval-arithmetic proof of the sign change of the closing integral (infinite.md §1).
