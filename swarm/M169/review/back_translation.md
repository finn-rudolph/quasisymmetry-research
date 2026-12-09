# M169: blind back-translation of the certificate statements

Written Wed 9 Dec 2026, 12:52 EST (`date`), from the blind packet `swarm/M169/review/blind/` (lane commit ab7a432,
clean tree), before reading BRIEF.md, design.md, CertSound.md or the proofs.

## The definitions, unfolded

**CPoly** (`QS/Defs/CertPoly.lean`). A list of pairs `(c, m)`, `c ∈ ℤ`, `m ∈ ℕ`. The number `m` packs an exponent
vector in base 256: `digit m i = ⌊m / 256^i⌋ mod 256` is the exponent of variable `i`, so every exponent lies in
[0, 255]. For a commutative monoid `A` and `x : ℕ → A`,
`mono x m = ∏_{i < m} x_i^{digit m i}`. The product over `i < m` is all of `∏_i x_i^{digit m i}`, since
`m < 256^m` makes `digit m i = 0` for `i ≥ m` (and `mono x 0 = 1`). For a commutative ring `A`,
`eval x p = Σ_{(c,m) ∈ p} c · mono x m` (`c` through `ℤ → A`). The list need not be sorted or reduced; repeated
`m` add. So a CPoly means the polynomial `Σ c X^m` of `ℤ[X_0, X_1, ...]` with all exponents ≤ 255, evaluated at
`x` in any commutative ring. `dropVar B j` is `B - 256^j` if the `j`-th digit of `B` is ≥ 1 (an exact subtraction:
exponent `j` lowered by one), else `B`.

**The checker** (`QS/Defs/CertCheck.lean`), all Booleans by `List.rec`/`Nat.rec` with the kernel's GMP primitives
(`Nat.beq`, `Nat.blt`, `Nat.div`, `Nat.mod`, `Nat.lor`, `Int.add`, `Int.mul`).
- `addP xs ys`: a merge; whatever the order of the lists, `eval (addP xs ys) = eval xs + eval ys` (each case of
  `addAux` keeps the sum; a pair with equal `m` and coefficient sum 0 is dropped, which keeps the sum).
  `pairUp` adds neighbours, `sumRounds`/`sumAll` add a list of CPolys by rounds of `pairUp`: the sum of the evals.
- `shiftP c m p = [(c·a, m + n) | (a, n) ∈ p]`: this is `c X^m · p` exactly when no digit of `m + n` carries,
  i.e. `digit m i + digit n i ≤ 255` for every `i` and every `n` of `p`; otherwise the packed sum is a different
  monomial (`X_0^250 · X_0^10` packs to `260`, which is `X_0^4 X_1`).
- `mulP q p = Σ_{(c,m) ∈ q} shiftP c m p`: `eval q · eval p` under the same no-carry condition.
- `orAll p = lor` of all exponent codes of `p`. Since 256 is a power of 2, digit `i` of `a lor b` is the bitwise or
  of the digits, hence ≥ both. `noCarry a b` (`noCarryN 256`): walking the digits, true if `a = 0` or `b = 0`, else
  `digit_0 a + digit_0 b < 256` and recursively on `a/256, b/256`; false after 256 digits with both still nonzero.
  So `noCarry (orAll q) (orAll p) = true` implies: for every `m` of `q` and `n` of `p` and every `i`,
  `digit m i + digit n i ≤ 255`, hence `m + n` has digits `digit m i + digit n i`, and
  `mono x (m + n) = mono x m · mono x n`. It only refuses, never assumes.
- `checkSum cs = pairsOk cs && isNil (sumAll [mulP c p | (c, p) ∈ cs])`: every pair passes `noCarry`, and the
  packed sum of products is the empty list.
- `derivP u b sub p` (with `u = 256^j`): for each term `(a, m)` with `e = digit m j`: dropped if `e = b`, else
  `(a · (e − b), m − sub)` (`e − b` in ℤ, `m − sub` in ℕ).
- `derivVar B k j p`: if `digit B j = 0`, `derivP 256^j 0 256^j p` = `∂p/∂X_j` (terms with `e = 0` are dropped, so
  `m − 256^j` never borrows: the subtraction is exact by construction, not by a hypothesis); if `digit B j = b ≥ 1`,
  `derivP 256^j (k·b) 0 p` = `X_j ∂p/∂X_j − k b p` (exponents unchanged; `k·b` may exceed 255, then no term is
  dropped and the coefficient `e − kb` is right).
- `derivD B k comps p = Σ_{(j, C_j) ∈ comps} C_j · derivVar B k j p` (products by `shiftP`, packed).
- `compsOk p comps 0`: the indices `j` of `comps` strictly increase (so no index twice) and
  `noCarry (orAll p) (orAll C_j)` for each `j`. The terms of `derivVar B k j p` have exponents ≤ those of `p`
  digitwise, so the products in `derivD` do not carry.
- `checkDeriv B k comps P Q = compsOk P comps 0 && isNil (addP (derivD B k comps P) (negP Q))`.

**The table bridge** (`QS/Defs/CertTable.lean`, with X91's frozen `TStarTerms`).
- X91's `TermTable` = a rational `scale` and chunks of pairs `(a, w)`, `a ∈ ℤ`, `w ∈ ℕ` a word: `factors 0 = []`,
  `factors (n+1) = (n mod 24) :: factors (n / 24)` (bijective base 24), the letters in `Fin 24`.
  `numerator z = Σ_chunks Σ_{(a,w)} a · ∏_{l ∈ factors w} z_l`, `eval z = scale · numerator z`.
- `lookup alph l = alph[l]?`. `letterStep alph l acc`: if `alph[l]? = (j, false)`: `acc + 256^j`, refused if digit
  `j` of `acc` is 255 (no carry); if `(j, true)`: `acc − 256^j`, refused if digit `j` is 0 (no borrow); refused if
  `alph[l]? = none`.
- `decode alph s w`: starting from `acc = s`, applies `letterStep` to the letters of `w` in the order of `factors`
  (`(w−1) mod 24`, then `(w−1)/24`), at most 64 letters (more: refused). So, when it succeeds, `decode alph s w = m`
  with `digit m j = digit s j + #{letters l of w with alph[l] = (j,false)} − #{... (j,true)}` and every
  intermediate digit in [0, 255].
- `chunkTerms`, `tableTerms`: the list of one-term CPolys `[(c·a, decode alph s w)]`, one per pair `(a, w)` of every
  chunk; `none` if any decode fails.
- `checkTable alph s c T P`: `false` if a decode fails, else `isNil (sumAll terms − P)`.
- `x91Alph`: letter `l` ↦ `(l, false)` for `l ≤ 6`; `7, 8, 9 ↦ (0, true), (1, true), (2, true)`; `l ≥ 10 ↦ (l − 3, false)`.

**The chart** (`QS/Defs/CertChart.lean`, with X91's frozen `TStarChart`). `ChartRing = ℂ[t,c,d,a,u,v,η,ξ_0,ξ_1,ξ_2]
/ (tξ_0 − 1, cξ_1 − 1, dξ_2 − 1)` (`position = [t, c, d]`), i.e. `ℂ[t^±, c^±, d^±, a, u, v, η]`.
`chartVal k j`: `j = 0..6 ↦ t, c, d, a, u, v, η`; `j = 7..20 ↦` the constants `dl, hF, hFF, hFFF, hFFFF, omF, omG,
lFF, lFG, lGG, mFFF, mFFG, mFGG, mGGG` of `k` (through `algebraMap ℂ`); `j ≥ 21 ↦ 0`.
`chartSymbols k = symbols ...` = X91's 24 letters: `t, c, d, a, u, v, η, ξ_0, ξ_1, ξ_2`, then the same 14 constants
in the same order. Letter by letter against `x91Alph`: letters 0-6 go to variables 0-6 with `z_l = chartVal k l`
(same coordinate); letters 7-9 to variables 0-2 inverted, and `t ξ_0 = c ξ_1 = d ξ_2 = 1` in ChartRing; letter
`l ≥ 10` (constant number `l − 10`) to variable `l − 3`, and `chartVal k (l − 3)` is constant number
`l − 3 − 7 = l − 10`. So `(x91Alph, chartVal k, chartSymbols k)` meets both hypotheses of `CertTableSound` for every
`k` (my check by hand; no Lean lemma in the packet says it).

## The statements in plain mathematics

**CertSumSound.** For every list of pairs `(C_i, P_i)` of CPolys accepted by `checkSum`: in every commutative ring
`A` (in `Type`), at every `x : ℕ → A`, `Σ_i C_i(x) P_i(x) = 0`. Equivalently `Σ C_i P_i = 0` in `ℤ[X_0, X_1, ...]`.
This is the full identity, not a weaker one. No range condition is assumed: the only hypothesis is the Boolean.

**CertDerivSound.** For all `B, k ∈ ℕ`, components `(j, C_j)`, and CPolys `P, Q` accepted by `checkDeriv`: in every
commutative ring `A`, for every `x` and every ℤ-derivation `δ` of `A` with
(i) `C_j(x) = x^{B'_j} δ(x_j)` for each component, `B'_j = B` lowered by one in `X_j` if `X_j` divides `X^B`, and
(ii) `δ(x_j) = 0` for every `j` not among the components,
`Q(x) = x^B δ(P(x)) − k P(x) δ(x^B)`.
When `x^B` is a unit this is `Q = x^{(k+1)B} δ(P / x^{kB})`. Check of the identity:
`x^B δP − k P δ(x^B) = Σ_j δ(x_j) (x^B ∂_jP − k b_j x^{B−e_j} P)`; for `b_j = 0` the bracket times `δ x_j` is
`C_j ∂_jP`; for `b_j ≥ 1` it is `x^{B−e_j} δx_j (x_j ∂_jP − k b_j P) = C_j · derivVar`. So the statement is true
exactly because the checker forbids repeated indices (else a component would count twice) and carries. Its
conclusion is the identity in `A`, not weaker. `k` is a natural number: only nonnegative powers `x^{−kB}`.

**CertTableSound.** For all `alph, s, c, T, P` accepted by `checkTable`: in every commutative ring `A`, for every
`x : ℕ → A` and `z : Fin 24 → A` with (i) `z_l = x_j` whenever `alph[l] = (j, false)` and (ii) `x_j z_l = 1`
whenever `alph[l] = (j, true)`: `P(x) = c · x^s · numerator_T(z)`. Note: `numerator`, not `T.eval`; the rational
`scale` of `T` is left to the user. Since decode succeeded, each word's product `∏ z_l = x^{m − s}` read through
(i), (ii), i.e. `x^s ∏ z_l = x^m`; true.

**The witnesses** (all closed Booleans, `decide +kernel`):
- `CertSum_witness_accept`: `checkSum a1l2 = true` (four pairs, `q_0 = X^B` with `B = t^16 c^16 d^16`, i.e. digits
  (16, 16, 16) on variables 0, 1, 2).
- `CertSum_witness_control`: `a1l2` with one coefficient of `X_0` changed by 1 (−7 → −6): `false`.
- `CertSum_witness_carry`: `[(X^250, X^10), (−1, X^260)]` (packed: `X_0^250 · X_0^10` against `X_0^4 X_1`): the
  packed sum is 0, so only the no-carry test can reject it: `false`.
- `CertDeriv_witness_accept`: `checkDeriv d30_B 1 d30_comps d30_P d30_Q = true`, `d30_B = t^16c^16d^16`, `k = 1`,
  components on variables 0-6 (the seven coordinates).
- `CertDeriv_witness_control`: `d30_Q` with one coefficient changed by 1: `false`.
- `CertTable_witness_accept`: `checkTable x91Alph d30_B 1 R0_Xi r0 = true` (X91's frozen row `R0_Xi`).
- `CertTable_witness_control`: `r0` with one coefficient changed by 1: `false`.

## Junk values

- `ℕ` subtraction: `dropVar` (digit ≥ 1 checked), `derivP` (`sub ≠ 0` only on terms with digit ≥ 1), `letterStep`
  (digit 0 refused), `decodeN` (`w − 1` only for `w ≠ 0`): all exact. `ℕ` division and mod: exact digit
  extraction. `Int.subNatNat`: exact. No junk enters.
- Packed exponents: carries are refused by `noCarry` (sum, derivative) and by `letterStep` (255 refused);
  an exponent above 255 cannot be written at all. The statements assume no range condition.
- `mono` over `range m`: complete, as above. `alph[l]?`: `none` makes the check fail on that letter, and a letter
  not used leaves `z_l` free, harmlessly.
- `A : Type` (universe 0): ChartRing is in `Type`; enough.

## Can the hypotheses be met; trivially true or false?

- The Boolean hypotheses are met by real data (the accept witnesses), and the checker is not constant (the
  controls). A checker that accepted everything would make the statements false; one that refused everything,
  vacuous. Neither.
- The ring hypotheses: for `CertTableSound` they hold at `(x91Alph, chartVal k, chartSymbols k)` (above). For
  `CertDerivSound` at `A = ChartRing`, `x = chartVal k`, `δ` = X91's `chartDerivation F` seen as a ℤ-derivation:
  (ii) holds when the components cover 0-6 (constants and `0` are killed by a ℂ-derivation); (i) is an identity
  the user must prove for each component (a table identity). Both satisfiable.
- None of the three is trivially true: each fails for a checker without its range test (the carry witness shows
  the sum's case; a derivative checker without the index-order test would double-count; a table checker without
  the borrow test would accept `X_1 · t^{−1} = X_0^{255}`).

## Points for step 2

1. No witness tests the derivative's own refusals (`compsOk`: carry, repeated index) or the table's borrow/255
   refusal. Not needed for soundness (proved), but the carry witness exists only for the sum.
2. No statement says that `(x91Alph, chartVal k, chartSymbols k)` meets `CertTableSound`'s hypotheses; I checked it
   by hand. A witness or a lemma would pin the 24 letters.
3. `CertTableSound` concludes with `numerator`, not `T.eval`: the user multiplies by `scale` (rational) outside.
4. The use in ChartRing divides by `x^B` at the end: valid only for `B` supported on variables 0-2 (t, c, d are units);
   `a, u, v, η` and the constants (possibly 0) are not units. To check in the design's template.
