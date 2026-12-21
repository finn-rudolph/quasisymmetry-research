# Lean proof lane M331 · 26C, the 4/3 conic (T1 of X313's ending)

**Rules:** `rules/lean/PROOF_LANE.md`, with the paths of `lean-pressure/README.md`: write in `lean-pressure/` and
`swarm/M331/`.

**Statement:** prove `QS.ThirdSpeedExclusion` (26C) in `QS/Proofs/ThirdSpeedExclusion.lean`. It is frozen, with its
definitions D1 and D2 (`QS.PressureData.HasConicTypeOn`, `HasLowerWaveOn` in `QS/Defs/PressureConic.lean`); English
in [statements/ThirdSpeedExclusion.md](../../lean-pressure/statements/ThirdSpeedExclusion.md). The link lemma
`QS.PressureData.hasConicOn_iff` (`QS/Lib/ConicType.lean`) is proved.

**Natural-language proof and sources:**
- X313's 26C ([statement](../X313/statements/ClockAndCubicP5.md), [certificates](../X313/certificates.md) and
  `certificates.py`, function `third()`), X158 C ([conics](../X158/conics.md) and its
  [review](../X158/REVIEW.md)).
- The [plan](../../rounds/R25/X313_ending/plan.md): row T1 of §3, §§4–5 and measurement M1 of §6. This lane is the
  pilot for lower jets on a conic with a wave. It builds the framework that the proofs of 23F and 23H will reuse, so
  keep it general in the type and the wave, and describe its interface in `result.md`.
- **B₀₃ is free in 26C** (X158's reading, and the frozen statement). X313's certificate for this case takes B₀₃ = 0.
  The careful review ([REVIEW](../X325/review_batch1/REVIEW.md), Important 1, and `referee/conic_p5_relations.txt`
  beside it) found at sample points that B₀₃ enters only the pivots. The P4 rows give B₂₁ = B₀₃, and the P5 rows give
  B₂₁ = 2B₃₁ and B₁₃ = B₃₁. The final elimination does not contain B₀₃. Confirm this before reusing the
  certificate.
- **M279's 26C chain** comes from lane M330, which is bringing M279's route-independent arithmetic into `swarm`:
  `Data.ThirdSpeedExclusionCert`, `Data.ThirdSpeedExclusionConvert` and `Proofs.ThirdSpeedExclusionChain`. Until it
  is merged, work on the lower jets and their pivots. When you need the chain, write `WAIT M330` in your status line.
  The orchestrator then merges `swarm` into your branch.

**Frozen statements you may use:** every row of the [register](../../lean-pressure/STATEMENTS.md).

**Decisions already taken** (the user, 21 Dec):
- X313's shorter ending is formalized. 23, 25, 26 and 29 will be retired, and the 101 modules of
  `rounds/R25/X313_ending/static.txt` §1 deleted. Do not import those modules. Their generators may serve as a
  start.
- `CompatibleOn` (b₀₃ = 0) holds in 23F, 23H and 19π, but not in 26C.
- Calculations go in `QS/Data/`, each with a generator in `gen/`, a replay command, hashes and its `CALCULATIONS.md`
  entry; no `native_decide`. Applications go in `QS/Proofs/`.
- Measure every generated table and heavy module (wall, peak). Checks above about 3 GB go to the cluster: add a REQ
  row to `rounds/R25/JOBS.md`. No local clean build.
- Readability counts as a goal in its own right: name the steps, and don't duplicate what QS/Lib or M330's harvest
  provides.

**Small proofs:** as the proof needs.

**Setup:** cores 12-13, memory 4 GB, worktree `~/Code/mhd_wt/M331`, time limit 6 h from the start in
`rounds/R25/LANES.md`.
