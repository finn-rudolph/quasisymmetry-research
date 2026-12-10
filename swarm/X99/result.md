# X99 · Checkers for series at a place and weighted leading forms (kinds 10 and 11)

Five soundness statements (light, unproved, `:= sorry`) and four witness statements (proved by the kernel) for
Boolean checkers of kinds 10 and 11, in M169's polynomial format. The English text, written first for both kinds, is
[CertPlaceSound.md](../../lean/statements/CertPlaceSound.md). `lean/check.sh` passes ([transcript](check.txt)).
The lane's first run (Codex, stopped at 19:35) left the design uncommitted and uncompiled; this run (Opus) kept it,
fixed it, trimmed it, and wrote the generator's controls, the witnesses, the English text and this file.

## Statements

| Lean statement | Source | What it says |
|---|---|---|
| [QS.CertCurveCoeffSound](../../lean/QS/Statements/CertCurveCoeffSound.lean) | M152 Lemma C1, clause C; M152/1 Laurent charts; M155 clause T (twisted derivatives as expressions) | a passing series certificate in a curve chart gives, for every complex value of its letters and every Laurent series realizing its input windows (with `D = V d/dp`, `V` the value of its expression for `Dp`), zero coefficients below the first order and the expected ones from there; a passing field check gives zeros below its precision |
| [QS.CertRegularCoeffSound](../../lean/QS/Statements/CertRegularCoeffSound.lean) | M152 clause R (iii); M152/1 congruence charts | at a `D`-regular place, for `T ≠ 0` of positive valuation and letters in the valuation ring (inverse letters excepted) with the declared derivatives: `T^(-m) f ≡ E(x)` modulo `T·O`, so `E(x)` has positive valuation if the residual `f` vanishes; a field check gives `f = 0` |
| [QS.CertTwistClearSound](../../lean/QS/Statements/CertTwistClearSound.lean) | M155 clause T (ii), (iii); M155/1 §2 | in the chart ring at all complex constants, the cleared result at the twisted jets is `λ c^m d^n t^g` times the source at the true jets |
| [QS.CertWeightedSound](../../lean/QS/Statements/CertWeightedSound.lean) | M152 clause S; M152/1 static charts, `expect` | the normalized source has weighted degree exactly `N` with component the stored form; at a place, `z^N P(y)` is integral and congruent to the form at the leading coefficients; in X91's 24 letters the form is `TStarGradings`' weighted leading form |
| [QS.CertWeightedBlocksSound](../../lean/QS/Statements/CertWeightedBlocksSound.lean) | kind 11; inventory Requirements 7 (chunking) | the same degree and component for a source given in blocks |

Definitions (new files): [CertPlacePoly](../../lean/QS/Defs/CertPlacePoly.lean) (polynomials over a positive
denominator, inverse pairs, Laurent normalization), [CertSeries](../../lean/QS/Defs/CertSeries.lean) (windows,
expressions, the series checker `checkSeries`, `checkField`), [CertWeighted](../../lean/QS/Defs/CertWeighted.lean)
(`checkWeighted`, `chartWeights`, `checkBlocks`), [CertTwisted](../../lean/QS/Defs/CertTwisted.lean)
(`checkClearing`), [CertPlaceMeaning](../../lean/QS/Defs/CertPlaceMeaning.lean) (the meaning: windows as Laurent
series and field values, polynomials over ℚ, `normalForm`). They import the frozen M169 and X93 files unchanged.

## Readings and decisions (those that change what a theorem says are marked ◆)

- ◆ **Curve statement in `ℂ((p))`, not at a place.** Statement 1 quantifies over Laurent series realizing the windows.
  This is what `PlaceCurve` delivers (an embedding of `F'` into `ℂ((p))` with `D = Dp·d/dp`); that the chart's
  functions map to the chart's expressions is the leaf's hand step (normal form, ramification), as in M152/1.
- ◆ **Regular statement as a congruence.** Clause R (iii) concludes only for `f = 0`; Statement 2 gives the
  congruence `T^(-m) f ≡ E(x)` for every `f` and derives R (iii). It keeps the setting of R (`D`-regular, `ν(DT) ≥
  ν(T)`) although the conclusion does not use those two hypotheses.
- **The checker is stricter than clause S.** S allows any `N` at least the top weight; the checker, like M152's (which
  compares the computed top weight with `top_weight`), demands a nonzero stored form and the exact top weight. The
  zero polynomial gets no form.
- **Weights of a pair need not be opposite.** Statement 4 (b) holds anyway: it uses the hypotheses `ν(y_i) ≥ -w_i` on
  both letters and the weights of the normalized monomials, which the checker bounds.
- **Statement 4 (b) holds at a place of any field over ℂ** (no `D`-stable prime needed), like `PlaceStatic`
  without its function-field setting; coefficients are rational, constants are letters of weight 0.
- **Clearing as a chart-ring identity at every constant.** At a place it follows by `IsInduced` (`δ ∘ toExt = toExt ∘
  D`), and the twisted jets there are the values of `.twist` expressions in Statement 1. It holds where `c` or `d`
  vanishes at the place: the check is polynomial.
- **Not part of these checkers** (M152/1 header rules, M155/1 §1): genericity (Jacobian), coverage of field
  components, aliases, and M155's precision cut as a rule. The cut is a `cut` the certificate writes (the curve
  witness cuts `t` at `p^10` as M155's second pass does); whether a chart is exact is the user's hypothesis to prove.
- **Codex's twisted chart builder** (`TwistChart`, `checkTwisted`), which had no statement and no witness, was
  removed; twisted jets enter Statement 1 as `.twist` expressions, and Statement 3 covers the clearing.

**Junk values.** Every polynomial entering a check is validated (positive denominator, strictly increasing codes
below `256^n`, nonzero coefficients), so `Poly.value` never divides by 0. `Expr.value` uses the field inverse; the
checker accepts a reciprocal only if the argument's first coefficient is a nonzero number (curve) or the product with
the proposed inverse is exactly 1 (congruence), so the argument is nonzero. `T ^ (-m)` is a `zpow` with `T ≠ 0`.
`normalForm` subtracts exponents in ℕ: truncation keeps the positive part on each side of a pair, as intended. Letters
of index at least `n` are sent to 0 by `Poly.ordinary`; validity excludes them. The characteristic is 0 in every
statement (fields over ℂ, `ℂ((p))`, ℚ).

## Why I expect each to be true, and the delicate step

- **Statement 1.** Invariant: every window's orders increase strictly and lie below its precision, and the true series
  agrees with it below the precision. Sums, `d/dp`, cuts and twists keep it trivially. *Delicate:* products (a
  coefficient below `min(P_a + v_b, P_b + v_a)` receives only pairs of known coefficients, since an unknown one at
  `i ≥ P_a` pairs with `j < v_b`, where `b` is known to vanish) and reciprocals (with `ab - 1` of valuation at least
  `Q + v` and `ν(a) = v` exactly, `b - 1/a = (ab - 1)/a` has valuation at least `Q`; for an exact answer, `ab = 1`).
- **Statement 2.** All windows are exact, so the computed window *is* the residual as a Laurent polynomial in `T`
  with polynomial coefficients at `x`. *Delicate:* the derivative, `D(Σ T^i P_i(x)) = Σ (i T^(i-1) DT P_i(x) + T^i
  Σ_j ∂_j P_i(x) D x_j)`, needs every letter's derivative (the checker fails on a missing one, over all `n` letters)
  and the normalization by pairs inside every product. Then every coefficient is free of inverse letters, so of
  nonnegative valuation, and `ν(T) > 0` gives the congruence.
- **Statement 3.** It is `QS.PlaceTwisted` (frozen, unproved: `c r_k = c_[k]`, `d s_k = d_[k]`, `2η = r_2 - s_2`) plus
  `c c⁻¹ = 1` in the chart ring and `r_1 = u` (`D 1 = 0`). *Delicate:* the evaluation of `Poly.substitute` (term
  images summed in a balanced sum, each product normalized) against `Cert.eval`.
- **Statements 4 and 5.** *Delicate:* that the list-level `reducePairs` computes `normalForm` (both are the same
  linear map on monomials) and that the filtered list evaluates to `weightedHomogeneousComponent`; then a nonzero
  component at `N` and no term above `N` give `weightedTotalDegree' = N`. Part (b) is clause S's one-line proof on the
  normalized monomials; part (c) is (a) with `laurentNormal = normalForm` for X91's pairs.

## Witnesses (all proved, `decide +kernel`, each within the 2 GB share)

Data from [cert_place.py](../../lean/gen/cert_place.py), run as `SW_CORES=4-7 SW_MEM_GB=2 swarm/sw run X99
lean/gen/cert_place.py`; it pins every source file by sha256 (header of each data file) and is deterministic (the
output hashes are in the register rows).

| Witness | Accepts | Rejects | Kernel time |
|---|---|---|---|
| [static](../../lean/QS/Statements/CertPlace_witness_static.lean) | M152 `static_M146_6.4_scaling.json`, L0 = R0_Xi (768 terms) at top weight 3 with the stored form, in X91's alphabet (`chartWeights`) and in 8 blocks; the closing identity; `t ti a + a` with form `2a` | changed form; R0_Xi plus `omF a^3` (M152's `--mutate-row`); weights 2 and 4; blocks with a changed form; form `a` for `t ti a + a`; the forms 1 and `t ti - 1` for `t ti - 1` | 4 s |
| [regular](../../lean/QS/Statements/CertPlace_witness_regular.lean) | M152 `dreg_a5f03b8f_first.json`: Da[0], Dv[0], Q[1], the closing identity, the four field checks (exact zeros) | changed Dv[0]; Q read at order 2; a coefficient containing `ci0` (beside `c0`, accepted) | 4 s |
| [curve](../../lean/QS/Statements/CertPlace_witness_curve.lean) | M152 `curve_ii_full.json`: D(a) - D_a at orders -1 (zero) and 0 (`x0^2 + x1 - hF`), `t` cut at `p^10` | changed coefficient; `t` cut at `p^1` (order 0 beyond precision; order -1 alone still passes, checked in scratch); also: `c_[1]`, `c_[2]` as `.twist` agree with `D`, `σ` written out to `p^6`, `p^5`, and not with the wrong sign | 2 s |
| [clearing](../../lean/QS/Statements/CertPlace_witness_clearing.lean) | M155 `alt1_R2_sqrt_finite_W0p1.json`: R0_Xi (no clearing), R1_W12 (by `t`), C3 = `-cdt (D(u) - D_u)` | changed coefficient; R1_W12 without `t`; C3 without `c` | 37 s (6 separate checks) |

The hash-pitfall lint (`swarm/M173/review/lint64.py`) on the four data files: no coefficient at or above 2^64; the largest
low-64-bit class of codes has 55 codes, in the clearing file, whose results leave the low digits of `u, v, η, ti`
empty ([lint64.txt](lint64.txt)); the timings above show no slowdown. The curve and regular data are the first coefficients of one
residual each, not the whole certificates; the static data is one residual of six (the other five, 0.7 MB each in
Codex's draft, were dropped: they add build time and test nothing new).

## Findings for the proof and certificate lanes

- **Memory of the clearing.** Codex's `Poly.substitute` summed the term images one after another: R1_W12 (840 terms)
  was killed at 2 GB within 13 s. With a balanced sum (`Poly.pairUp`, `Poly.sumRounds`) it checks in 15 s; R0_Xi went
  from 8.5 s to 4 s. The six clearing checks in one `decide` were again killed at 2 GB; one private theorem per check
  fits. The rows R3-R7 in jet form have 2019-2235 terms (R1_W12: 840): they will need chunked sources
  (clearing is linear in the source) and separate checks, or a larger share. (MEMORY note: no check of this lane needed more than 2 GB after these
  two changes.)
- **What the leaf proofs still owe** (as in M152/1): that the chart's expressions are the place's functions (normal
  form, Hensel normalization, ramification), that each residual is a row or field residual of the stratum, and the
  case split. M155's precision cut and genericity rule have no Lean counterpart here.
- Kind 12 (first-exponent charts, the fan) is out of scope (brief).

## Reproduction

```sh
SW_CORES=4-7 SW_MEM_GB=2 swarm/sw run X99 lean/gen/cert_place.py
SW_CORES=4-7 SW_MEM_GB=2 swarm/sw run X99 swarm/M173/review/lint64.py lean/QS/Data/CertPlace*.lean
SW_CORES=4-7 SW_MEM_GB=2 swarm/sw lean X99 lean/check.sh
```

All checks are internal. Nothing remains running.
