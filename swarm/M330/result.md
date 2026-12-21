# M330 result, session 2: the review's simplifications (REVIEW_1.md items 2, 4, 5, 6)

**No GAP.** I applied items 2, 4, 5 and 6 of [REVIEW_1.md](REVIEW_1.md), plus the `CALCULATIONS.md` note, as
directed. Items 1 and 3 are left for later. All harvested theorems are still proved: no `sorry`, standard axioms
only. Nothing frozen changed.

Every public interface that lanes X328, X329 and X330 use is kept.
- The names and statements of the chain theorems.
- The names, scales and literal lines of the `raw*` lists that X328's `gen/conic_pivots.py` reads.
- `pt1`, and `QS.Products.mono_eq_prod_lt`.

The renamed or removed declarations are internal to the conversions, and no lane uses them (checked by `git grep` on
the three branches). They are listed under Interfaces with their replacements. Session 1's result is
[result_1.md](result_1.md).

**What it saved**, in CPU seconds of `lake lean`, mean of two passes, with peak memory (details under Measurements):

| module | integer literals | CPU s | peak MB |
|---|---|---|---|
| `HalfSpeedTestConvert` (23H) | 2,081 → 713 | 5.4 → 2.5 | 1,532 → 1,297 |
| `ThirdSpeedExclusionConvert` (26C) | 996 → 396 | 2.75 → 1.75 | 1,335 → 1,258 |
| `FullSpeedTestConvert` (23F) | 2,740 → 2,647, 16 → 13 steps | 5.3 → 4.3 | 1,362, unchanged |
| `FullSpeedTestChain` | — | 6.55 → 5.1 | 1,294 → 1,278 |
| `HalfSpeedTestChain` | — | 4.1 → 2.95 | 1,268 → 1,258 |
| `ThirdSpeedExclusionChain` | — | 3.6 → 2.95 | 1,267 → 1,253 |
| `CertStep` + new `CertLayout` | — | 1.35 → 1.0 + 1.1 | 1,242 → 1,213 (`CertLayout`: 992) |

- The data files shrink: 23H's conversion from 116,800 to 38,871 bytes, 26C's from 60,471 to 23,821.
- 23H's arithmetic chain (conversion and proof) now costs 5.5 s instead of 9.5 s, and 26C's 4.7 s instead of 6.35 s.
- The rows for the data files compare old and new under the same imports and load (interleaved).
- The rows for the chains are less exact. The old chains cannot be built against the new data, so their "before" is
  the committed tree at 07:23 (load ≈ 6), and their "after" is at 07:49 (load ≈ 3.5).
- The 19π evaluators are unchanged: 24.4 s and 48.6 s of CPU after their rebuild on the new imports.

## Statements

No frozen statement is proved or changed here. These theorems are all **proved**, with no `sorry` and no named lemma,
and their statements are unchanged:
- `QS.FullSpeed.regular_tests_excluded`, `regular_L_excluded`, `H_rel`, `L_rel`, `no_zero0`, `no_zero1`, `rawF_I0`;
- `QS.HalfSpeed.half_B_excluded`, `no_zeroH`;
- `QS.ThirdSpeed.third_excluded`, `no_zeroT`;
- `QS.ConicFifthSlots.Full.Lreg_eq_contraction`, `Half.Breg_eq_contraction`.

New public lemmas, also proved:
- in [`QS/Lib/CertLayout.lean`](../../lean-pressure/QS/Lib/CertLayout.lean): `QS.Products.unitPoint`,
  `unitPoint_agree` and `unitPoint_units`;
- moved there from `CertStep`: `liftP`, `below`, `eval_liftP`, `eval_below`, `mono_split`, `mono_eq_prod8` and
  `mono_lt_256`.

`#print axioms` ([M330Axioms.lean](M330Axioms.lean)): `propext, Classical.choice, Quot.sound` on 24 theorems, and
`propext` alone on the two slot checks: 26 names in all ([axioms.txt](axioms.txt)).

## What changed

**Item 2: the 23H and 26C conversions multiply the raw input by one monomial.**
- [`gen/projected_bivar.py`](../../lean-pressure/gen/projected_bivar.py) is now the one elimination loop for both
  families, with relr = e(I − v) and relB = d(ω²S − λ).
- Write raw = h·(I − v) + raw(v) and M·raw(v) = Σ c_i ω^{2i}, where M = A^{−a}ω^{−b} is the unit shift.
- The multiplier is the monomial N = M·(λω⁻²)^m, with q_r = −N·h/e and
  q_B = (1/(dω²)) Σ_{i<m} c_i λ^i Σ_k S^{m−i−1−k}(λω⁻²)^k. Then N·raw + q_r·relr + q_B·relB = Σ c_i λ^i S^{m−i}.
- The generator asserts that identity, that no factor A, A ± 1 or S strips off, and that the result is proportional to
  X313's input and to the certificate input. Then come the A-copy, the clearing of denominators and the division by
  the integer content.
- The literal counts are exactly the review's trial: 2,081 → 713 and 996 → 396 ([step_terms.py](step_terms.py)).
- The `raw*`, `Breg`, `rawQ2` and `rel*` definitions and the `raw*_below` theorems are byte-identical (diffed). The
  chain proofs did not change for this item.

**Item 4: F is converted once, before the split on V.**
- One step `cF` (raw := `rawF`, with `rawF_below`), applied with `Step.sound_below` in the new private `convF`.
- The cert generator writes `def in1F : CPoly := in0F`, because full-1's F is full-0's. Conversions of later inputs
  refer to `liftP 5 in0F`.
- D, J and `Lreg` are affine in V, so their V quotients agree across the branches, as the review found. They are
  written once, as `hVD`, `hVJ`, `hVL`. This gives 13 steps instead of 16, and 16 instead of 32 integer terms of `hV`.
- The generated comment now reads `s·raw - raw{X}{b}V + hV{X}·relV{b} = 0`, which matches the stored sign.
- The `rawF_I0` docstring now says that `rawF`, six times the r₃ residue, equals 3 + 2(A − A⁻¹)ω² at I = 0.
- `regular_L_excluded` and `regular_tests_excluded` share the new private `I_ne_zero`.

**Item 5: reuse the polynomial lemmas, and put the layout lemmas where they belong.**
- The duplicate proofs of `mono_eq_prod_lt` (in `CertStep`) and `eval_const` (in `FullSpeedTestChain`) are gone. The
  chains call `QS.RowLift.eval_const`.
- `QS.Products.mono_eq_prod_lt` still resolves, as `export QS.RowLift (mono_eq_prod_lt)`, because X329 and X330's
  `Lib/ConicFifth` use it under `open QS.Products`.
- The layout lemmas are in the new `QS/Lib/CertLayout.lean`, which imports only `RowLiftSound` (no `Step`, no
  `CertProducts`, no pressure reduction).
- `CertStep` keeps `Step`, `Step.sound` and `Step.sound_below`, and imports `CertLayout` publicly. Modules that import
  `CertStep` see the same names.

**Item 6: one source for the coordinates and for the generator helpers.**
- `unitPoint A ω I y` puts A, A⁻¹, ω, ω⁻¹, I at x 0, …, x 4, then the entries of y, and zero beyond.
- All six `pt1`/`pt2` are now one-line definitions through it:
  - `pt1 A ω I V := unitPoint A ω I [V]` (23F, 23H) and `unitPoint A ω I []` (26C, i.e. V = 0);
  - the conversion points `[A², ω/(AI), AI²]` and `[A, I/ω − A]` or `[A, I/ω − A/3]`.
- The `agree` and unit facts are `unitPoint_agree` and `unitPoint_units`. The 23H/26C `eA` stays local, because
  `relA` is generated in each family's namespace.
- `unitPoint` is a `simp` lemma, because X329's `Proofs/FullSpeedTest.lean` evaluates `simp [relV1, …, pt1] at hv`.
  The chains themselves now use plain `simp [pt1]` and `simp [pt2]`, which tests that pattern.
- Generators: [`gen/projected_common.py`](../../lean-pressure/gen/projected_common.py) holds the Laurent algebra,
  the codes, the Lean literals, their parsing, and X313's `lower(a)` and `project(p)`. The full, half, 4/3, pole,
  evaluator and cert generators use it.
  - Gone: the copies of `lower` (four, counting the pole's erasure), `regular_B`'s projection, `top`, the literal
    formatter (two) and the target parser.
  - `projected_eval.py` selects L or B inside `main`.

**CALCULATIONS.md** (the note near line 404): the four statement names are frozen. The entry now also describes the
13 full-speed steps, the shared elimination, the two shared generator modules and `replay.sh`, and gives the new
costs.

## Interfaces

Kept, and checked against the lanes' own uses:
- **Chain theorems:** names and statements unchanged (`#check` in [LaneUses.lean](LaneUses.lean), a copy of the file run as
  `lake lean scratch/LaneUses.lean` in `lean-pressure/`).
- **`raw*` lists** for X328's `gen/conic_pivots.py`: `rawQ2`, `rawQ`, `rawR`, `rawS` keep their names, scales and
  literal lines byte for byte. So do 23F's `rawF`, `rawD`, `rawJ`, `Lreg`, `relV1` and the pole's `Hreg`, `L83` for
  X329, and `rawQ`, `rawM`, `rawP`, `Breg` for X330.
- **`pt1`** keeps its names, arguments and values. Only its definition changed, to go through `unitPoint`. Two lane
  patterns still compile, replayed in [LaneUses.lean](LaneUses.lean):
  - the `rfl` comparison with another point, `eval_below _ _ _ _ hb (by intro i hi; interval_cases i <;> rfl)`;
  - X329's `simp […, pt1]`.
- **`QS.Products.mono_eq_prod_lt`** is now the alias of `QS.RowLift.mono_eq_prod_lt`, with the same statement. Its
  implicit bound is named `n` instead of `N`, but the lanes pass it positionally. X330's actual `Lib/ConicFifth.lean`
  built against the new tree, with its `Lib` and `Defs` files copied in and removed afterwards.

Changed internals and their replacements (no lane uses any of them):

| removed | replacement |
|---|---|
| `QS.FullSpeed.vF0`, `vF1`, `cF0`, `cF1` and their `_check`, `_below`; `rawF0V`, `rawF1V` (= `rawF`); `hVF0`, `hVF1` (empty); `qF0_j`, `qF1_j` | `cF`, `cF_check`, `qF_j`, `rawF_below` |
| `hVD0`, `hVD1`, `hVJ0`, `hVJ1`, `hVL0`, `hVL1` | `hVD`, `hVJ`, `hVL` (equal across branches) |
| the literal of `in1F` | `def in1F : CPoly := in0F` (same value) |
| the layout lemmas in `CertStep` | the same names in `CertLayout`, publicly imported by `CertStep` |
| the `N`, `q*_j` of the 23H/26C steps (expanded S^m) | the same names, with a monomial `N` |

## Measurements

Full output: [build_times.txt](build_times.txt), from 07:23 to 07:50.
- Method: `lake lean FILE` sampled by [peak.sh](peak.sh), on cores 10–11 with cached imports. The CPU time is user
  plus system of the lean processes, a lower bound within 0.1 s.
- The committed versions of `CertStep` and the four changed data files ran as copies in `lean-pressure/scratch/head/`,
  against the new imports and interleaved with the new versions.
- `FullSpeedTestCert` is unchanged: 3.35 → 3.6 s, within noise. Writing `in1F` as `in0F` removes 12 terms only.
- The 23F conversion's gain (5.3 → 4.3 s) is within the spread of single runs (4.0–5.8 s). Expect a small saving, as
  the review did.
- The chains' gain partly reflects the lower load at 07:49. Their simp work is the same, apart from `unitPoint` and the
  three fewer steps of 23F.

## Proof checks

- **Builds.** Each changed module built with Lake from cache, then the four proof roots together with `CertLayout`:
  "Build completed successfully (5713 jobs)", no warnings. `lake lean` also ran each changed file, with no warnings.
  No clean build, as directed.
- **Axioms.** Standard, as listed above.
- **Register and forbidden constructs.** Steps 1–2 of `check.py` pass ([static_check.py](static_check.py)): 416 rows,
  all sha256 match, 0 forbidden hits. The register rows of the four changed data files now name the new generator
  imports. As in session 1, I did not run the full `check.sh` (its step 3 is the orchestrator's whole-package build).
- **Replay.** [replay.sh](replay.sh) at 72af271 regenerates all nine data files from X312 and X313. They match the
  register and the committed files, and the script exits 0.
  - Four files changed: the 23F certificate (`in1F`) and the three conversions.
  - Byte-identical: the pole, both 19π evaluators, and the 23H and 26C certificates.

## Proposed changes to frozen statements

None.

## Observations

1. **`unitPoint` has to be a `simp` lemma** as long as lanes unfold `pt1` by `simp [pt1]`. A plain definition would
   have broken X329's `FullSpeedTest` silently, on its next build.
2. **X328's 26C proof could not be built here.** The lane's own data `QS.Data.ThirdSpeedLowerJets` exceeds 4 GB in a
   local Lake build (exit 137, after `ConicSlots` and the other new Lib modules built). That module does not involve
   this lane's files. Its uses of this harvest (`pt1`, `raw*_below`, `third_excluded`) are replayed in
   [LaneUses.lean](LaneUses.lean).
3. **Two parts of the review's item 5 were not in scope and are not done.** One is the `List.length`/singleton `prodO`
   trials in `CertProducts`. The other is deduplicating the other families' copies of `within`, `short` and
   `mono_small`, which the review advises against for families about to retire.
4. **Item 6 also suggests comparing `pt1` with `FifthValues.point` via `eval_below`.** That is the lanes'
   step, and `unitPoint_agree` is the form to use for it.
5. **`projected_bivar.step` has no fallback for a strip factor.** If a later family needs one, the assertion fails,
   and the strip loop would have to come back.

## Open, and for the next lanes

- Items 1 (one 19π contraction proof, shared checker) and 3 (shared integer factors of the slot tables) are left, as
  directed. Both depend on how 19π is proved (X324's NL1b).
- T1–T3, as in [result_1.md](result_1.md): connect 19's rows to `eval (pt1 …) raw*`, then apply the chain theorems.
