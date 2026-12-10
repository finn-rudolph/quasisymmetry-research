# X99 review: statement referee, light tier

Referee: Claude (Opus), 9 Dec. Worktree `~/Code/mhd_wt/X99`, branch X99, head fe10b9a. Rules:
`rules/lean/STATEMENT_REFEREE_LIGHT.md`. Read beside the sources: S5's inventory (kinds 10, 11, Requirements), M152's
`lemma.md` (Lemma C1, clauses S, C, R), M152/1 `FORMAT.md` (Charts, Steps, Negative controls), M155's clause T, the
frozen K2 statements (`PlaceCurve`, `PlaceStatic`, `PlaceRegular`, `PlaceTwisted`, `Places.lean`), `TStarGradings`,
M169's and X93's checker statements, and the English text `lean/statements/CertPlaceSound.md`.

## Verdicts

| Statement | Verdict |
|---|---|
| `QS.CertCurveCoeffSound` (Statement 1) | FAITHFUL |
| `QS.CertRegularCoeffSound` (Statement 2) | FAITHFUL |
| `QS.CertTwistClearSound` (Statement 3) | FAITHFUL |
| `QS.CertWeightedSound` (Statement 4) | FAITHFUL |
| `QS.CertWeightedBlocksSound` (Statement 5) | FAITHFUL |
| `QS.CertPlace_witness_static` | FAITHFUL AFTER EDITS (E1, in the English text; E2 optional) |
| `QS.CertPlace_witness_regular` | FAITHFUL |
| `QS.CertPlace_witness_curve` | FAITHFUL |
| `QS.CertPlace_witness_clearing` | FAITHFUL |
| Definitions (`CertPlacePoly`, `CertSeries`, `CertWeighted`, `CertTwisted`, `CertPlaceMeaning`) and data (4 files) | FAITHFUL; the data regenerate byte for byte |

The decisions already taken hold in the Lean: no frozen file is touched (the lane's diff adds rows to
`STATEMENTS.md` and new files only; hashes pass); the five soundness proofs are `:= sorry` and nothing in
`lean/scratch/X99*.lean` proves them; the witnesses use `decide +kernel` only; every row says light; kind 12 is absent;
the generator only parses M152/M155 files and does not run their checkers.

## Is each soundness statement plausibly true?

Yes, all five. I checked each against the checker's code, case by case; I found no counterexample, and the probes
below confirm the guards that the arguments rest on.

- **Statement 1.** An invariant holds for every computed window: terms sorted strictly by order, all below the cut, and
  the true series agrees with the listed coefficients below the cut. `read`, `single`, `add` (truncates), `dp`
  (shifts orders and cut by one), `truncate` and `mul` (filters at `min(P_a+v_b, P_b+v_a)`, with `v` = min(head, cut)
  a valid lower bound because every coefficient below the cut is listed) keep it. The reciprocal is sound because
  the head term lies below the cut and is a nonzero rational constant, so `ν(a) = v` exactly, and `ν(ab_poly - 1) ≥
  Q + v` gives `ν(1/a - b_poly) ≥ Q`. If `b` is exact, the product must be exactly 1. `checkSeries` demands
  `first < cut` (the first expected order is checked below the cut) and no listed term below `first`, so the
  coefficients below `first` are known zeros. `checkField` with `P ≤ bound` gives zeros below `P`, and with `none`
  the exact empty window gives `f = 0`.
- **Statement 2.** All windows are exact, so the residual is literally `Σ T^i P_i(x)` with normalized `P_i`; the
  derivative rule is the chain rule for a derivation on a field (`δ(T^i) = i T^{i-1} δT` for `i ∈ ℤ`, `T ≠ 0`; `δ`
  kills ℚ), with the declared images as hypotheses. The final check makes every `P_i` free of the second letters,
  so `ν(P_i(x)) ≥ 0` (here `IsPlace.trivial_on_const` is needed: it gives `ν(den) = 0`), and with no term below `m`
  the congruence follows. `IsDRegular` and `ν(δT) ≥ ν(T)` are unused, which does no harm.
- **Statement 3.** With `c·ci = 1` (and the same for `d`, `t`) in `ChartRing` and `D 1 = 0`, the image of every
  letter at the twisted jets equals the letter at the true jets. This is exactly `QS.PlaceTwisted` (`c r_j = c_[j]`,
  `d s_j = d_[j]`, `2η = r_2 - s_2`). Conversely, the clearing `B = u`, `m = 1`, `C = c_[1]` passes the checker, and
  Statement 3 then says `c u = c_[1]`. So Statement 3 is as true as `PlaceTwisted` (frozen, unproved; by induction it
  follows from `D c = c(u + σ)` in the chart). Its proof will depend on `QS.PlaceTwisted.proof`.
- **Statement 4.** `reducePairs` is either the identity (no term has both letters of a pair, so a valid list is
  returned unchanged) or a balanced `sumAll` of single terms; both give a strictly sorted list with nonzero
  coefficients, so its codes are exactly the support of `normalForm` (the same exponent map: `a_i - a_j` in ℕ on each
  side). The nonzero form forces a term of weight `N`; all others have weight at most `N`; hence (a). For (b), each
  normalized monomial of weight `≤ N` gives `z^{N-|a|}∏(z^{w_i}y_i)^{a_i}` in the valuation ring, congruent to
  `∏b_i^{a_i}` when `|a| = N`; `P(y) = P̃(y)` on the pairs. (c) is (a), since `normalForm [(0,7),(1,8),(2,9)] =
  laurentNormal`. Since `form.valid` is checked, an unnormalized form (`t ti a`) is never accepted, which is
  consistent with (a).
- **Statement 5.** `normalForm` is linear (a monomial map extended linearly), so (a) holds for the sum of the blocks.

## Conclusions in the problem's own objects; what a leaf gets

- The checkers occur only as hypotheses `check… = true`. Conclusions are in ℂ((p)) (`HahnSeries.coeff`), in a
  field `F` with `IsPlace` and `IsDRegular` (`Places.lean`), in `ChartRing` with `D k`, `jetR`, `jetS`, `twistC` and
  `twistD` (`Places.lean`), in `MvPolynomial` (`weightedTotalDegree'`, `weightedHomogeneousComponent`) and in
  `TStarGradings`' `Grading.weightedLeadingForm`. Values are `Cert.eval / den`. The meaning functions
  (`HasCoefficients`, `curveValue`, `Window.specialize`, `normalForm`, `Poly.ordinary`) read the certificate's
  data, not the checker's output.
- **Curve leaf.** Statement 1 composes with `PlaceCurve` without a bridge, because the conventions are the same:
  `φ p = HahnSeries.single 1 1`, constants `HahnSeries.C`, and `φ(δ f) = φ(δ p) · LaurentSeries.derivative ℂ (φ f)`
  is `curveValue`'s `D = v d/dp` with `v = φ(δ p)`. The leaf still owes three things: a lemma that `Expr.value`
  commutes with such a `φ` (generic), the realization of the windows (normalizations, ramification, the
  first-exponent zeros, which are kind 12), and that each residual expression is a row. Twisted charts: Statement 3,
  pushed to `F'` by `IsInduced`, then Statement 1 with `.twist` expressions.
- **Surface leaf.** At a `D`-regular place, Statement 2 is clause R (iii). For static charts, Statement 4 (b) is
  clause S at the place (the same shape as `PlaceStatic`), and (c) feeds the K3 statements that use
  `weightedLeadingForm`.

## The two readings marked ◆

Neither weakens what a leaf needs.
- ◆ **Curve statement in ℂ((p)).** It holds for every Laurent series that realizes the windows, so in particular for
  `PlaceCurve`'s images (same conventions, above). Stating it at a place would only add `PlaceCurve` as a hypothesis.
- ◆ **Regular statement as a congruence.** It contains R (iii) verbatim (`f = 0 → 0 < ν(E(x))`) and adds the
  congruence for every `f`, which is true for the same reason. It changes the theorem only by making it stronger,
  and it is the natural intermediate step of the proof.

## Witnesses: do the controls fail for the stated reason?

Yes; checked by the kernel in `review/controls.lean` (all pass, `review/controls.txt`). `review/sanity.lean` shows
that the same kind of check fails on false facts (two errors, `review/sanity.txt`).
- Curve, `t` cut at `p^1`: the computation succeeds (order -1 alone passes), and the residual's precision is exactly
  0, so order 0 fails on precision and not on a failed reciprocal. With the cut at `p^10` order 0 is below the
  precision.
- Curve, wrong sign of the twist: the difference keeps precision ≥ 6 (resp. 5) and has a listed term below it, so
  it is rejected for a nonzero coefficient. The right sign gives an empty window at precision exactly 6 and 5, as
  the English text says.
- Regular, Q read too high: Q's window starts at order 1, and the request from order 2 is rejected even with the true
  order-2 coefficient. `regInverse` passes in the same chart without inverse pairs, so its only defect is `ci0`.
- Static: the controls differ from accepted inputs in one datum each (form +1, one row term of top weight, degree
  ±1, block form). One exception: `t ti - 1` with form `1` at weight 0 would also be rejected by a checker without
  Laurent normalization (here `w_t + w_ti = 0`, so the unnormalized weight-0 part is `t ti - 1 ≠ 1`). Normalization
  is still exercised by the accepted `t ti a + a ↦ 2a`. The discriminating control (form `t ti - 1` itself) is
  rejected (`controls.lean`, last example). See E2.
- Clearing: each control differs from its accepted twin only in the stored result (+1) or in one power (`t`, `c`).

Further probes (`review/probes.lean`, all pass) exercise guards that no witness exercises. The checker accepts
`1/(1 + x0 p + O(p^3)) = 1 - x0 p + O(p^2)` and rejects the same expansion claimed to `p^3`, a wrong first
coefficient, a letter as leading coefficient, and a carry `x0^255 · x0`. It accepts `1/(2 + O(p^3)) = 1/2`. In
`dreg_a5f03b8f_first.json` it refuses `D(c6)`, which has no declared image, and accepts `D(c5) = c6`.

## Exact edits

- **E1 (English text; needed for the static witness).** `lean/statements/CertPlaceSound.md`, Witnesses, first
  bullet: replace `and any form for $tt^{-1}-1$ are rejected.` with
  `and the form $1$ for $tt^{-1}-1$ (zero after normalization) are rejected.`
  The witness tests one form, and its Lean docstring says so correctly ("a form for the zero polynomial"). The same
  overclaim is in `swarm/X99/result.md`, witness table, static row: `any form for \`t ti - 1\`` should read
  `the form 1 for \`t ti - 1\``.
- **E2 (optional, the discriminating control).** In `lean/QS/Statements/CertPlace_witness_static.lean`, replace the
  last line `  chartWeights staticWeights cancelZero 0 cancelOne = false` with the two lines
  `  chartWeights staticWeights cancelZero 0 cancelOne = false ∧` and
  `  chartWeights staticWeights cancelZero 0 cancelZero = false`, and in the docstring replace
  `and a form for the zero polynomial \`t ti - 1\`.` with
  `and the forms \`1\` and \`t ti - 1\` for the zero polynomial \`t ti - 1\` (the second is what a checker without
  Laurent normalization would accept).` The proof (`decide +kernel` of the whole) needs no change. With E2, E1
  reads `and the forms $1$ and $tt^{-1}-1$ for $tt^{-1}-1$ (zero after normalization) are rejected.`

No graph id in the soundness docstrings: the same holds for M169's and X93's checker statements, so it is fine.

## Ambiguities for the user

- ◆ Curve statement: at a place of `F'`, or in ℂ((p)) for every realizing series? Recommend ℂ((p)), as written: it
  composes with `PlaceCurve` unchanged and is more general.
- ◆ Regular statement: R (iii) only, or the congruence plus R (iii)? Recommend the congruence, as written: it is
  stronger and true for the same reason.
- Top weight: clause S allows any `N ≥` the top weight, but the checker demands `N =` the top weight and a nonzero
  form (as M152's checker does). Recommend keeping the exact form: S with a larger `N` only gives residue 0.
- Scope: at surface places, kind 10 is covered by exact congruence charts only (Statement 2). Truncated series with
  coefficients in a residue field of transcendence degree 1, where `D` also acts on the coefficients, are covered by
  neither statement: Statement 1 has complex letters and `D = V d/dp`. The same goes for clause G (leading forms of the
  derivation), which M152 §8 lists for the surface leaves. Recommend that K4's research lane say whether its leaves
  need either (e.g. 0e11e0c0 (iii)'s "series to degree 12"). If they do, C4 needs a mixed mode: inexact windows
  over a field with a coefficient derivation.

## The check

`SW_CORES=4-7 SW_MEM_GB=3 swarm/sw lean X99 lean/check.sh`: **PASS** (`review/check_referee.txt`). 151 rows, 133
frozen, 0 forbidden hits, build exit 0. Axioms are the standard three, plus `sorryAx` in `QS/Proofs/`. The five X99
soundness statements are `sorry`, the four witnesses are proved. Same result as the lane's `check.txt`.
Re-elaborating the four witness proofs (`review/witness_rebuild.txt`): static 4.8 s, regular 4.9 s, curve 3.1 s,
clearing 32 s. The clearing peaks at 2.56 GB resident, a figure that includes the mapped `.olean` files, and it
also completes under a 2 GB cap. 3 GB was enough for everything in this review. Rerun in a scratch copy of the
tree, `lean/gen/cert_place.py` reproduces all four data files byte for byte, with the hashes in the register
(`review/regen.txt`).

## For other lanes and the graph

- Nothing changes the graph.
- The proof of `CertTwistClearSound` rests on `PlaceTwisted` (frozen, `sorry`). Its proof lane should import
  `QS.PlaceTwisted.proof`, or prove `PlaceTwisted` first. The status table will then show the dependency.
- K4 / C4: the scope point above (surface series with non-constant coefficients; clause G).
- Certificate lanes: the lane's memory finding stands. Clearing R3-R7 in jet form (2019-2235 terms) needs chunked
  sources and one theorem per check. Here R1_W12 (840 terms) peaks at 2.56 GB resident.
- M177 (kinds 7, 8) adds `CertElim`, `CertMinor`, `CertModArith` and no `QS.Cert.Place` names, so there is no clash.
  Merging gives only textual conflicts in `lean/STATEMENTS.md`.

## Files

`review/check_referee.txt` (check.sh), `review/controls.lean` and `.txt` (stated reasons of the controls),
`review/sanity.lean` and `.txt` (false facts fail), `review/probes.lean` and `.txt` (guards of Lemma C1),
`review/witness_rebuild.txt` (times and peaks), `review/regen.txt` (the generator reproduces the data).

## Addendum, 9 Dec: check of the applied edits (commit 47a3f8c)

**FAITHFUL.** Outside `REVIEW.md` and `review/`, commit 47a3f8c changes three files, and nothing else:
- `CertPlace_witness_static.lean` gets E2 exactly: the conjunct `chartWeights staticWeights cancelZero 0 cancelZero
  = false`, and the docstring with its line wrapped before "second", which only changes the layout.
- `CertPlaceSound.md` gets E1 in E2's wording, without the parenthesis "(zero after normalization)". The sentence stays
  accurate, so the parenthesis is optional.
- `result.md` gets the static row "the forms 1 and `t ti - 1` for `t ti - 1`", as proposed.

The witness's proof needs no change. The new conjunct is the last example of `review/controls.lean`, proved by the
kernel.
