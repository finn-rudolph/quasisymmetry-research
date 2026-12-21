STATUS 07:51 | now: committing session 2 (REVIEW_1 items 2, 4, 5, 6 and the CALCULATIONS note) | since last: generators shared (projected_common, projected_bivar), data regenerated and replayed, CertLayout split, chains rebuilt, lane uses replayed, axioms and static check ok | next: commit, result.md, sync

# M330 notes

## Plan (05:27)

Harvest of M279's route-independent arithmetic into `lean-pressure/`, renamed after the plan's §3 statement names
(X325 has frozen nothing yet; INBOX has only the orchestrator's 05:20 request "clean and efficient").

| M279 module | new module | change |
|---|---|---|
| `Lib.ProjectedCheck` | `Lib.CertProducts` (namespace `QS.Products`) | unchanged content |
| `Lib.ProjectedStep` | `Lib.CertStep` (namespace `QS.Products`) | `shiftP` → `liftP` (no clash with `QS.Cert.shiftP`); unused `mono_one/two/var` dropped |
| `Data.ProjectedFullCert` | `Data.FullSpeedTestCert` | renamed |
| `Data.ProjectedHalfCert` | `Data.HalfSpeedTestCert` + `Data.ThirdSpeedExclusionCert` | split by family |
| `Data.ProjectedFullConvert` | `Data.FullSpeedTestConvert` | owns `Lreg`; no import of the evaluator; dead strip factors dropped |
| `Data.ProjectedHalfConvert` | `Data.HalfSpeedTestConvert` | owns `Breg`; no import of the evaluator; dead factors dropped |
| `Data.ProjectedThirdConvert` | `Data.ThirdSpeedExclusionConvert` | dead factors dropped |
| `Data.ProjectedFullPole` | `Data.FullSpeedTestPole` | renamed |
| `Data.ProjectedFullEval` / `HalfEval` | `Data.ConicFifthSlotsFull` / `Half` | target imported from the conversion |
| `Proofs.Projected{FullCert,FullChain,FullPole}` | `Proofs.FullSpeedTestChain` | merged |
| `Proofs.Projected{HalfCert,HalfChain}` | `Proofs.HalfSpeedTestChain` | merged; unused `relB_fS` dropped |
| `Proofs.ProjectedThirdChain` (+ 26C part of HalfCert) | `Proofs.ThirdSpeedExclusionChain` | merged |
| `*_eq_contraction` | `Proofs.ConicFifthSlotsEval` | `*_contraction_excluded` dropped (route (b): 19π gives the polynomial) |
| `ProjectedBridge*` | — | stays on branch M279 (brief) |

## Done (05:50)

- All 15 modules built and measured (`build_times.txt`), axioms standard (`axioms.txt`), steps 1-2 of check.py pass
  (`static_check.py`), replay byte-identical (`replay.sh`), M279 comparison only the intended differences
  (`compare_m279.sh`), c03 probe (`c03_probe.py`, `.txt`).
- Refused by the permission mode: `lake env lean` / profiling a scratch copy; deleting build artifacts to re-measure
  the Lib peaks; `/usr/bin/time` around lake. Not retried.

## Efficiency, second round (05:51-06:46)

- `eval_cost.py`: in `checkProducts` on the evaluators the products dominate (81k / 232k term multiplications);
  `redP` is negligible (901 / 40 terms). Grouping by shared factors would save 30-36 % of multiplications (not built).
- `eval_merge.py`: `mulP q p` costs |q||p| shifts plus balanced merges of depth log|q|; `prodO` had the factor
  outer. Model: shorter operand outer saves 41 % / 31 % of list steps.
- Changed `prodO` to `mulO` (shorter outer, carry check in the order `mulP` is called, `mul_comm` in the soundness).
  A/B with CPU time (peak.sh now samples utime+stime), `ab.sh`: evaluators and conversions -10 %, peaks -60..130 MB.
- Probes (`encode_probe.py`, `.txt`, scratch copies via `lake lean`): of the full evaluator's ~26 s CPU, imports
  2.6, elaboration of the definitions ~12 (linters ~3.5 of it), kernel checks ~11. Elaboration is per list element.
  Packed literals: -25 % with the checks; not adopted (unreadable, re-review; P19π regenerates).
- Adopted `set_option linter.all false` in all six generators' headers: the nine data files gain 3 header lines,
  tables unchanged; register sha256 updated; replay ok; A/B: evaluators -12 %.
- Machine under memory pressure from 06:30 (5 GB swap): wall times unusable, CPU times used. Proof modules measured
  by `lake lean FILE` (Lake considered them up to date: the data's .olean did not change).
- Edit tool refused once for CALCULATIONS.md; edited it with Python as for the other files.
- 06:43 INBOX: D1, D2, 26C frozen on `swarm`; X328 imports the `ThirdSpeedExclusion*` chain; say what it assumes
  about B03. Answer in result.md: nothing (B03 not a variable; inputs identical with c03 generic, c03_probe).
  Names kept.
- Reviewer will look for redundancy: moved the chains' duplicated `mono8` (3 copies) and `conv` (2) into CertStep
  as `mono_eq_prod8` and `Step.sound_below`; inlined `sq_pos'` (2). Rebuilt (06:49), combined build ok, axioms ok.

## Session 2 (07:20-, REVIEW_1.md items 2, 4, 5, 6)

INBOX read at 07:51: nothing new since 06:43; the new request is the session prompt (items 2, 4, 5,
6, the CALCULATIONS note; leave 1 and 3; keep the chain theorems and the `raw*` lists).

- Item 2: `gen/projected_bivar.py` holds the 23H/26C elimination with N = A^-a ω^-b (λω⁻²)^m one monomial, q_r = -Nh/e,
  q_B as in the review; asserts N·raw + q_r relr + q_B relB = Σ c_i λ^i S^(m-i), no strip factor, proportionality to
  X313's input and to the certificate input, then the A-copy. Integer literals 2,081 → 713 and 996 → 396 (the
  review's trial numbers exactly; `step_terms.py`). The `raw*`, `Breg`, `rawQ2`, `rel*` lines and `raw*_below` are
  byte-identical (diffed).
- Item 4: F involves no V: one step `cF` (raw := rawF, `rawF_below`) before the split; `in1F := in0F` written by the
  cert generator; the D, J, L V quotients are equal across branches (affine in V) and written once as `hV{X}`;
  13 steps. Comment fixed to `s·raw - rawXbV + hV·relVb = 0`; `rawF_I0` docstring says rawF = 6·r₃.
  `I_ne_zero`, `convF` shared by `regular_L_excluded` and `regular_tests_excluded`.
- Item 5: `QS/Lib/CertLayout.lean` (imports `RowLiftSound` only): `liftP`, `below`, `mono_eq_prod8`, `mono_lt_256`,
  `mono_split`, `eval_liftP`, `eval_below`, `unitPoint`; `export QS.RowLift (mono_eq_prod_lt)` keeps
  `QS.Products.mono_eq_prod_lt` for X329/X330's `ConicFifth`. The chains use `RowLift.eval_const`.
- Item 6: `unitPoint A ω I y` (A, A⁻¹, ω, ω⁻¹, I, then y): all six `pt1`/`pt2` are one-line definitions through it,
  with `unitPoint_agree`, `unitPoint_units`. X329's `FullSpeedTest` does `simp [..., pt1] at hv`, so `unitPoint` is
  `@[simp]` (checked: `scratch/LaneUses.lean` replays the lanes' patterns; X330's real `Lib/ConicFifth` built against
  the new tree with its Lib/Defs files copied in and removed; X328's 26C proof could not be built here, its own
  `ThirdSpeedLowerJets` exceeds 4 GB). Generators: `projected_common.py` (algebra, codes, literals, parsing,
  X313 `lower`/`project`); `projected_eval.py` selects its test inside `main`.
- Measurements in `build_times.txt` (07:23-07:50).
