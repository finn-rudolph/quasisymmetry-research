# M332 result · cleanup of 26C, 23F, 23H and 19π

No GAP. No frozen statement or frozen file changed. No new `sorry`, open lemma or trust mechanism.
All four proofs keep their statements and end in the same arithmetic chains (M330) as at int-end.

**Revisions.** Base 4f6e39f (its `lean-pressure` tree is int-end's fb9f5b2). Commits: add8982 (items
1–4), 1a2dc51 (item 5), 2a759f0 and 75aeabe (docstrings, generator naming; no data change),
2f21949 (the cluster times in CALCULATIONS.md), d6ff0a5 (item 6, the Jacobian cutoff, the last `lean-pressure` commit; not built here). Later commits touch only `swarm/M332/`.

**Checks.**
- Cluster M332/build, job 33952899 at 4d6f6cc (its Lean sources are those of 75aeabe through 2f21949;
  d6ff0a5 is the only later change): both Lake stages built on a private copy of int-end's cache. **The four roots
  (`ThirdSpeedExclusion.proof`, `FullSpeedTest.proof`, `HalfSpeedTest.proof`,
  `ConicFifthSlots.proof`) and both `_of` implications use only `propext`, `Classical.choice`,
  `Quot.sound`.** The driver's axiom file then stopped on 12 auxiliary names (`p5Rows`,
  `eval_unitPoint`, the new pivot checks, `HalfSpeed.checks2`–`4`) because it imported only the
  four proof modules, which import their data privately; the roots' lists already cover them, since
  `#print axioms` follows every constant a proof uses. The driver now imports those modules
  and has an `--axioms` mode; **M332/axioms, job 33966991 at 37eaa6b (the same `lean-pressure`
  sources as 4d6f6cc, only CALCULATIONS.md differs), passed in 157 s with 0 modules rebuilt: all 18
  names use only `propext`, `Classical.choice`, `Quot.sound`, and the ten kernel checks
  (`ThirdSpeed.checks4`, `rawR_check`, `rawS_check`, `HalfSpeed.checks2`–`4`, `rawQ_check`,
  `rawM_check`, `rawP_check`, `Breg_check`) use `propext` alone.** (Its first submission, 33961583,
  timed out on node1330 before Lake printed anything; ORCH put it down to a file-system hang.)
  M332/build's first submission (job 33950535 at 1a2dc51) stopped in the driver: it tested for a trace of
  the retired evaluators, which int-end never built (fixed in 4d6f6cc).
- Locally (cores 8–9, 4 GB): Lake build of the 27 affected 19π modules that avoid the shapes and
  jets (676 s, peak 3.5 GB); 26C, 23H and 23F as single scratch modules with every pivot and input
  check, `checks2` and the proof, with exactly `checks3`, `checks4` (and at half speed a stand-in
  `HalfShape.check` of the same type) open (`swarm/M332/tools/preflight.py`): every new
  `_check` uses only `propext`, the roots `propext, Classical.choice, Quot.sound` besides that
  `sorryAx`.
- Every generator of 19π, 23F, 23H and 26C, and M330's arithmetic generators, replay byte for byte
  (`swarm/M332/replay.sh --m330`). Register: 450 rows, 205 frozen, 0 failures
  (`swarm/M332/tools/register_check.py`, steps 1–2 of `lean/check.py`).
- The import closure of every changed module avoids the 101 modules of X313's cut
  (`swarm/M332/tools/cut.py imports`).

## Per statement

| Statement | State | Change |
|---|---|---|
| 26C `ThirdSpeedExclusion` | proved (standard axioms, cluster) | shared `p5Rows … (four_ok h) …`; seven pivots and two slot combinations in one lemma `inputs` (150 → 93 lines; pivot data 99 → 57 KB, 15 → 11 checks, 1,164 → 651 literal pairs) |
| 23H `HalfSpeedTest` | proved (standard axioms, cluster) | seven solves and four combinations in one lemma `inputs` (154 → 120 lines; 144 → 79 KB, 16 → 11 checks, 1,928 → 946 pairs); degree-four rows from `HalfShape.displacement` via `repT_eqv (env h).guards (four_ok h) HalfShape.check` |
| 23F `FullSpeedTest` | proved (standard axioms, cluster) | `p5Rows … (four_ok h) …`, `eval_unitPoint` for `rawF`; explicit solves kept |
| 19π `ConicFifthSlots` | proved (standard axioms, cluster) | regular evaluators retired; shared numerators (FifthInputs 2.44/3.55 → 1.71/2.46 MB); `Recode.Chart.pos`, `Affine.Tag.A` dropped; `FifthArithmetic` imports `CertLayout` and `CertProducts` instead of `CertStep` |

## What was done, item by item

1. **One row interface.** 26C uses `P5Rows` and `p5Rows` of `QS.Lib.ConicSlots`; X328's private
   `Rows`, `rows`, `Lower` and the handoff to `upper` are gone.
2. **Shorter eliminations.** 26C: the seven P4 pivots B₁₁ … B₃₀ (not B₂₁), then
   rawR = 7873200 (Q₄[−1] − 4AωC₂ − 2ωr − (4/3)ωC₁) and
   rawS = 492075 (Q₄[0] + (20A² + 16/3)ωC₂ + 18Aωr − 4ωC₀ + 4AωC₁), with Cᵢ = C₄₂[i],
   r = C₄₃[0,1]. 23H: the seven solves B₁₁ … B₃₀ (not I₄), then rawQ = Q₃[0] − 4ωC₃₂[0],
   rawM = 10(3ωc − 2Aq) − 30Aωr + 40Aωs − 5u, rawP = 5j₂(q − 6ωr − 4ωs) + 8ω(j₂V),
   Breg = 24N + 480ω(t + 3ωr + 2ωs). **Checked independently of the reviews:** `Pivots.finish`
   (generalized to a weighted sum of slots) and `Pivots.combine` reduce each combination exactly
   over ℚ modulo the pivots and fail closed; the integer scales came out as the X328 review's
   table (243, 3,645, 7,873,200, 492,075); the Lean kernel checks every identity (`propext` only).
   23F's explicit solves are unchanged (its pivot file replays byte for byte).
3. **One fourth shape.** `p5Rows` takes `{Y : TTab} (hY : RepT (vars d A w U V) J B
   (Pressure.shape d 4) Y)` before `hc4` and uses `hY.mono` in the fourth `rep_terminal`. 26C and
   23F pass `four_ok h`, 23H the half shape. `conic_lower.write_jets` takes an optional checked
   table (`fourth=`); `half_speed_test.py` passes `('HalfShape.displacement', 'Data.FifthShapeHalf')`.
   The regenerated jets differ from int-end's only in that import and the three degree-four
   columns (the rows and quotients are byte-identical).
4. **Smaller items.** `ConicFifth` imports `CertLayout` instead of `CertStep`.
   `Conic.eval_unitPoint d A w U V y p (hb : below 5 p)` in `ConicSlots` replaces the three
   `eval_below … interval_cases` blocks (26C, 23H, 23F's `rawF`). The four late slots are one
   list `LATE` in `conic_pivots.py`: 23F solves them, 23H (and 26C for r, u) use them as columns.
5. **19π.** Retired `QS/Data/ConicFifthSlotsFull`, `QS/Data/ConicFifthSlotsHalf`,
   `QS/Proofs/ConicFifthSlotsEval`, `gen/projected_eval.py` and their two register rows (nothing
   imported them). `fifth_projection.py` emits `⟨den, facN.p⟩` for a numerator that recurs with
   another denominator (1,738 → 1,331 and 1,853 → 1,401 literal numerators); only FifthInputs1/2
   change. CALCULATIONS.md: one 19π section, the stale claim removed, 26C and 23H prose rewritten.
6. **The Jacobian cutoff.** X328's `jac.patch`, unchanged, as the last `lean-pressure` commit (d6ff0a5). A
   scratch copy of the patched `PressureInputShape` checks (`rep_bf`, `rep_row` with the standard
   axioms). See below for what it rebuilds.

## Lake's per-module times (cluster, one Lean thread, same node and cache)

Before: int-end's tree with the traces of the affected modules removed; after: M332's tree on the
same cache (M332/build, job 33952899). Totals: before 5,977 Lake jobs, 2,143 s wall, peak 82.2 GB;
after 5,971 jobs, 1,473 s, peak 21.5 GB. Lake's seconds per module:

| Module | before | after |
|---|---:|---:|
| `QS.Data.HalfSpeedLowerJets` | 798 | **246** |
| `QS.Data.ConicFifthSlotsFull` | 27 | retired |
| `QS.Data.ConicFifthSlotsHalf` | 56 | retired |
| `QS.Proofs.ConicFifthSlotsEval` | 5.0 | retired |
| `QS.Data.FifthInputs1` | 42 | 36 |
| `QS.Data.FifthInputs2` | 58 | 46 |
| `QS.Data.FifthSlots1` | 328 | 322 |
| `QS.Data.FifthSlots2` | 248 | 246 |
| `QS.Data.FifthKinematics1` | 76 | 76 |
| `QS.Data.FifthKinematics2` | 89 | 88 |
| `QS.Data.FifthBridgeFull` | 45 | 47 |
| `QS.Data.FifthBridgeHalf` | 78 | 82 |
| `QS.Data.FifthScalarsFull` | 21 | 21 |
| `QS.Data.FifthScalarsHalf` | 21 | 21 |
| `QS.Data.FifthActual` | 7.3 | 7.5 |
| `QS.Data.FifthSumB` | 12 | 13 |
| `QS.Data.FifthSumH` | 11 | 10 |
| `QS.Data.FifthSumL` | 13 | 13 |
| `QS.Data.FullSpeedPivots` | 14 | 13 |
| `QS.Data.HalfSpeedPivots` | 12 | 10 |
| `QS.Data.ThirdSpeedPivots` | 10 | 8.6 |
| `QS.Lib.ConicFifth` | 6.4 | 6.2 |
| `QS.Lib.ConicSlots` | 7.6 | 7.5 |
| `QS.Proofs.ConicFifthSlots` | 6.2 | 6.4 |
| `QS.Proofs.FifthAffine` | 6.9 | 7.2 |
| `QS.Proofs.FifthApply` | 6.8 | 6.6 |
| `QS.Proofs.FifthArithmetic` | 6.4 | 5.9 |
| `QS.Proofs.FifthChart` | 7.4 | 7.1 |
| `QS.Proofs.FifthClockTerms` | 6.0 | 7.3 |
| `QS.Proofs.FifthDisk` | 7.3 | 7.6 |
| `QS.Proofs.FifthFromSparse` | 6.3 | 6.4 |
| `QS.Proofs.FifthOscillators` | 6.8 | 6.5 |
| `QS.Proofs.FifthProducts` | 6.1 | 6.1 |
| `QS.Proofs.FifthRecode` | 7.9 | 7.6 |
| `QS.Proofs.FifthSources` | 7.6 | 7.5 |
| `QS.Proofs.FifthSparse` | 7.5 | 7.5 |
| `QS.Proofs.FifthVelocity` | 6.8 | 7.2 |
| `QS.Proofs.FullSpeedTest` | 7.0 | 6.7 |
| `QS.Proofs.HalfSpeedTest` | 6.2 | 5.9 |
| `QS.Proofs.ThirdSpeedExclusion` | 6.5 | 5.8 |

The gain is the half-speed jets: 552 s and the 82 GB peak (the shape they now share is built for
19π anyway: 707 s, 73 GB in X333/shape), plus 88 s for the retired evaluators and 18 s for the
smaller banks. The pivot modules save 1–2 s each; the proof modules and the 19π chain move by less
than the run-to-run noise (about ±1 s).

## Item 6: what the Jacobian cutoff rebuilds

`QS.Lib.PressureInputShape` and its reverse import closure: **2,162 modules** on this tree
(`swarm/M332/tools/cut.py rebuild QS.Lib.PressureInputShape`, full list of heavy ones in
`swarm/M332/jac_rebuild.txt`). The census (`rounds/R25/lean_redundancy_census/module_costs.txt`)
records 159,625 module-seconds for 2,130 of them. **90 of them are among the 101 modules being
retired**, 58,512 recorded seconds, including the three largest peaks:

| Module | s | GB | in the cut |
|---|---:|---:|---|
| `QS.Proofs.CubicExampleRows` | 29,085 | 47 | |
| `QS.Lib.ClockDiskInputFiveShape` | 21,591 | 364 | yes |
| `QS.Data.ClockHarmonicMatchedLast` | 12,373 | 540 | yes |
| `QS.Proofs.PlaceMixtureJCheck` | 11,146 | 153 | |
| `QS.Proofs.ClockProfileIdentity` | 10,621 | 380 | |
| `QS.Lib.ClockOrdinaryPoleDivergentCheck` | 8,417 | 130 | |
| `QS.Lib.ClockDiskInputFiveCompare` | 7,808 | 673 | yes |
| `QS.Proofs.ClockProfileSteps` | 7,204 | 127 | |
| `QS.Lib.ClockBoundedCheck` | 4,989 | 111 | yes |
| `QS.Data.QuarticRigidityFullFifth` | 2,986 | 237 | yes |
| `QS.Proofs.AlgStarDirect` | 2,927 | 338 | |
| `QS.Lib.ClockZeroPlaceSlowChecks` | 2,920 | – | |
| `QS.Proofs.PlaceSpinLiftDropVerify` | 2,387 | 180 | |
| `QS.Data.ClockSylvesterTests` | 2,162 | 38 | |
| `QS.Lib.ClockDiskInputQ4Compare` | 1,873 | 195 | yes |

Below 1,800 s: 16 more of 600 s or more (6 in the cut). The 32 modules without census costs are the
new conic modules: by int-end and X333 records `ThirdSpeedLowerJets` 810 s (99.8 GB),
`FifthShapeHalf` 707 s (73 GB), `HalfSpeedLowerJets` 246 s (21.5 GB, M332/build), `FifthShapeFull` 176 s (20.5 GB),
`FullSpeedLowerJets` 145–300 s (22.5 GiB), `FifthSlots1`/`2` 359/278 s (3.4 GB).

**Recommendation.** Build the cutoff after the 101 modules are deleted: that saves 58,512 recorded
module-seconds and the 673, 540 and 364 GB peaks. The rest then costs about 101,000 recorded
module-seconds (before the gain from the cutoff itself, 37% wall and 38% peak on X328's six
third-speed columns), with peaks of 380 GB (`ClockProfileIdentity`) and 338 GB (`AlgStarDirect`).
The patch leaves the statement of `rep_bf` and every table entry of degree m − 1 unchanged; only
higher Jacobian degrees, which `hcO (m − 1)` discards, are no longer computed. X328/jac (33935235)
rechecked the third-speed columns with it; the other kernel checks are untested until the rebuild.

## Departures from the reviews, and notes

- 26C's generator still runs X158 C's sixteen pivots first, for the symbolic B₀₃ assertions, then
  only the seven; the Lean data contain only the seven.
- `p5Rows`'s witness comes just before `hc4`, as both reviews proposed.
- Register (STATEMENTS.md): besides the new hashes and `swarm/sw run M332 …` commands of the five
  regenerated data files (ThirdSpeedPivots, HalfSpeedPivots, HalfSpeedLowerJets, FifthInputs1/2),
  the two rows of the retired data files are removed (as item 5 asks), the descriptions of those
  five rows say what the files now contain, and the FullSpeedTestConvert and HalfSpeedTestConvert
  rows no longer say they are read by the retired files. No State column and no frozen row changed.
- `swarm/M330/replay.sh` (another lane's file, not edited) still calls `projected_eval.py` and
  checks the retired data; `swarm/M332/replay.sh` replaces it for these generators.
- The Python mirror of `bfO` (`gen/pressure_input_tables.py`) keeps the full Jacobian; the
  generated data do not depend on the cutoff.
- The repository root's `scratch/` is not git-ignored (`scratch/M330`, `scratch/M332` show as
  untracked).

## Proposed changes to frozen statements

None.
