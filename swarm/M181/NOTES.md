STATUS 11:50 | now: evaluating X155's polynomial D(n) on exact jets (Solov'ev control, then isodynamic field: is a_20 nonzero at j=infinity?) | since last: proof.md (Theorems 1, 2: rotation continues at finite order, both pairings), infinite.md, result.md, checks slope.py and defect.py pass | next: second pass over proof.md §4; final result.md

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

## Next steps

* (running, 11:50) Evaluate X155's `D(n)` on exact jets: Solov'ev (control: degree 21, Killing factors) and the
  isodynamic field of infinite.md §1 (is `a_20` nonzero there?). Script `poly_jets.py`.
* Referee for proof.md §4 (new) and §3.
* Write the Nirenberg-Nishida scale and the Duhamel remainder for infinite.md §3.
