STATUS 11:00 | now: complete, 16 Dec | since last: all 69 files reproduced in fresh scratch, both exact replays passed, final tree matches 33144386 | next: X254 owns publication, ORCH owns integration

[Final result](result.md) · [Verification record](verification.txt) · [ORCH directions](INBOX.md). No open X225 job or proof obligation. Keep the final attempt cache `ORCH/targetsX225/run-33144386-2` for integration. ORCH removed the older build caches for 33138882 and attempts 0 and 1 of 33144386.

## Handoff for X254

**Use the passing split version at `54830432b243ebbfb0060cfe10508890216a7c57` as the baseline.** The pressure Git tree is `7fa1198328959cf5f6132f0733c4bd7f9a6dbb59`. All later lane commits concern reporting and replay. The three edited files under `lean-pressure/QS/Proofs/` are `QuarticRigidityHalfPU23.lean`, `QuarticRigidityHalfPV32.lean` and `QuarticRigidityHalfBasisC52.lean`. Their current hashes and those of the five handwritten Split files are in [verification.txt](verification.txt#L71).

### What can silently overwrite a proof

- [Last.half_entries](../../lean-pressure/gen/quartic_last.py#L149) in `quartic_last.py 0 --endpoints` writes `:= sorry` into **both** HalfPU23 and HalfPV32. It also removes their private imports of HalfSplitOUTU and HalfSplitOUTV. The historical [322-file manifest](../X209/generated.txt) matches the old endpoints. Exactly 320 of those hashes still apply unchanged. Restoring the two old hashes would lose the proofs.
- `quartic_last.py 2` writes **different check statements** in those same paths, using `bf5`, `bw` and component comparisons. The [58-file candidate manifest](../X209/candidates.txt) includes those replacements and 56 additional modules. [reproduce.sh](reproduce.sh) checks the first manifest before running the second producer in scratch. The resulting scratch directory ends in the candidate state. Never copy it over the live sources. A fresh archive of the passing pin avoids stale files.
- [HalfBasisC52](../../lean-pressure/QS/Proofs/QuarticRigidityHalfBasisC52.lean) is handwritten. [Last.finish](../../lean-pressure/gen/quartic_last.py#L246) emits HalfQuotC52 including `transferGuard` and then makes HalfLast depend on HalfBasisC52. Preserve the validity and both no-carry checks when replacing `transferRemainder`.
- [quartic_half_split.py](../../lean-pressure/gen/quartic_half_split.py) writes only the [69 files](generated.txt), 79,065,340 bytes. It cannot restore the three proof applications or the handwritten HalfSplit, Fold, Guards, Scale and Transfer modules. Its reader expects proof paths, exact Lean declaration names, `nat_lit` syntax and explicit `List.flatten` chunk order. The shared emitters in `quartic_conic.py`, readers in `quartic_verify_half.py` and X209's review replay also depend on the layout. After moving data, verify the paths and the parsed inputs in the replacement producer and tests. Keep the historical manifests pinned.
- Output locations depend on both the working directory and the script location. For instance, `quartic_rigidity.py` uses a relative Proofs directory, whereas `pressure_input_tables.py` locates the package from its own file. Copy scripts as well as changing directory. Keep RowLiftBase, the project Python environment, `swarm/X151/ellipse_direct.py` and its import `swarm/X87/boozer.py` available.

### Comparison boundary

Preserve the exact `eqvO` tests of [HalfDirect](../../lean-pressure/QS/Proofs/QuarticRigidityHalfDirect.lean)'s `rawBf5` and `wP 5 (fifth 2) rawBf5`, scales, guards and the `*_rep` applications. HalfLong5Part0 supplies `long5rOp` to `rawZ5` and `Split.lon_eq`. The table `long5r` and `long5rpart0` have no other half-speed use on this path. Keep the operator if dropping that historical checkpoint. The original curl, jet, transfer and full `RawHalf.Last` are described in [the result](result.md#proof-route-and-normalization).

X240's separate job 33144404 used the same pin. Its direct transfer passed. The direct pressure checks both reached the 1,000 s diagnostic limit, and the split pair passed. See `5c02577:rounds/R24/cluster_out/X240_half/half_33144404.txt`. A time limit leaves the corresponding direct check undecided. Use the longer trials X240/longU (33272142) and X240/longV (33272146) for that decision. X225 has made no replacement or relocation.

## Reproduction

From the repository root, `replay_split.sh` extracts only pinned inputs to a fresh scratch directory. It verifies the emitted manifest as well as all file hashes. Its optional argument is the active lane ID. The other four commands below assume the X225 source layout. The historical X209 run on 15 Dec matched all 322 endpoint and 58 candidate hashes. The 16 Dec scratch replay matched the 69 current hashes, and the arithmetic replays on the final files gave zero residuals.

```bash
bash swarm/X225/replay_split.sh X225
bash swarm/X225/reproduce.sh
swarm/sw run X225 swarm/X209/review/verify_half.py
swarm/sw run X225 lean-pressure/gen/quartic_verify_half.py
swarm/sw run X225 swarm/X225/cuts.py
```

For ORCH the following reproduces the targeted commands in a private cluster checkout at the pin with a matching cache. The actual driver scripts at `6c34fa986` were `swarm/ORCH/cluster/pressure_merged.sh` and `pressure_targets.sh`. Leave the preserved cache unchanged and let Lake validate the copied cache. Integration owns the JOBS register and combined check.

```bash
set -eu
sha256sum --check --quiet swarm/X225/generated.txt
cd lean-pressure
export LEAN_NUM_THREADS=1
lake build QS.Proofs.QuarticRigidityHalfSplitOUTULData0
lake build QS.Proofs.QuarticRigidity
mkdir -p scratch
cat >scratch/TargetAxioms.lean <<'LEAN'
module
import QS.Proofs.QuarticRigidity
import QS.Proofs.QuarticRigidityHalfPU23
import QS.Proofs.QuarticRigidityHalfPV32
import QS.Proofs.QuarticRigidityHalfBasisC52
#print axioms QS.Quartic.Ellipse.Half.pu23_check
#print axioms QS.Quartic.Ellipse.Half.pv32_check
#print axioms QS.Quartic.Ellipse.Half.transferRemainder
LEAN
lake lean scratch/TargetAxioms.lean
```

For the X254 before-and-after check include `#print axioms QS.QuarticRigidity.proof` as well. Job 33144386 built the parent and inspected the three local roots. The [inherited root check](verification.txt#L31) recorded 19 clean and 22 still depending on admissions in 20 and 21 at this revision.
