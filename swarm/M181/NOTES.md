STATUS 12:12 | now: high modes at j=infinity (meridian transport, good points for the bilinear polynomial) | since last: proof.md §4 rewritten (Gronwall with the X(Pe) row; Proposition B now for every j, also infinite); rows.py item 6, wr_columns.py, d6_general.py (all exact, passed); infinite.md §4 rewritten with Proposition C and the exact gap (RFT) | next: result.md final by 14:30

# M181 notes

Started 11:09. Deadline 15:09.

## Done

* **Finite order, both pairings: rotation continues (CLAIM, internally checked).** [proof.md](proof.md).
  Theorem 1 (A(0)=0: j=1, (L), (R)); Theorem 2 (A(0)!=0, j finite: (L), (R)). Checks: `second_factor.py`,
  `rows.py`, `slope.py` (all exact, all pass).
  * `F_* = H/J` of X155 equals `rho T(calH) / ((1+eta) N(calH))`, `calH = p + F/2` (Lemma 1; exact on Solov'ev).
  * Its leading coefficient `F_j` is never constant on the closed meridian (Lemma 2).
  * Second factor of `a_21` for general A: `3 G'^2 - 2 G G'' - (2 pi' + pi^2) G^2`, `exp(int pi dI) = b^2` on an
    isodynamic join; degenerate only for `G = c/b^2`, excluded by periodicity. First factor: `S^ = -2t(1+eta)`.
  * Fixed modes at A != 0 (Proposition B): inequalities (B1)-(B7) and a bootstrap in powers of xi; no resonance
    condition. The first idea (limit system as in X155 §3) only works off resonance: the limit keeps
    `s_0 = sigma b^2 exp(-in phi)`. The two-point comparison (B5) replaces it.
* **j = infinity.** [infinite.md](infinite.md). Isodynamic shells are `lambda(psi) B_1` (scaling symmetry, exact);
  local shells exist by Cauchy-Kovalevskaya from one closed meridian (CLAIM); a rotational side isodynamic to all
  orders at T_0 with varying strength inside exists (CLAIM / heuristic); `defect.py` exact identities.

## Dead ends

* Degenerate-weight Carleman (X162's suggested test): not pursued once Lemma 1 showed that the weight's
  transversality is the same function `F_*` that the mode method handles at any finite order. With a singular
  weight `s^-beta` the elliptic gain is `sqrt((beta+1)/s)` against a transport gain `s^j`; absorption in S6 is
  by `sqrt(b)` only, so there is no room for `j >= 1` without new structure.

* **Jets (exact), `poly_jets.py`.** X155's `D(n)` evaluated in rational arithmetic on series along a meridian.
  Solov'ev: degree 21, `D(0) = D(i) = 0`, rank 6 at n = 1 (Killing), 8 otherwise. Test reference of order j:
  `a_21 ~ xi^(2j)` for j = 1, 2 (ratios -> 4, 16). Isodynamic field: `D = 0` identically (three points), rank 6,
  `w`, `r` columns zero; six-variable `D6` has degree 16, top coefficient nonzero.
  Pitfall met: my first test reference changed `A^2` without `G^2`, which made the order 1 for both j (ratios
  -> 4 twice). The strength is `(G^2 + A^2)/rho^2`; both must move together.

## Dead ends (continued)

* `a_20` at j = infinity: the real and imaginary parts of `D(in)` are separate polynomials, so a non-flat `a_20`
  would have controlled the high modes. Refuted: all coefficients vanish on isodynamic jets (exact).

## Next steps

* Referee for proof.md §4 (new) and §3.
* j = infinity, common line: prove the dichotomy of infinite.md §4 with `D6` (needs a degree bound on a collar,
  the top coefficient on closed meridians, resonant fixed modes; n = +-1 at integer q is the hard one).
* Write the Nirenberg-Nishida scale and the Duhamel remainder for infinite.md §3.
* Interval-arithmetic proof of the sign change of the closing integral (infinite.md §1).
