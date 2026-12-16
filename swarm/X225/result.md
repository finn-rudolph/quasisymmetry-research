# X225 · Statement 23 · All three half-speed checks passed

**Job 33144386 verifies the final X225 pressure sources.** Lean built `QS.Proofs.QuarticRigidity` and reported the following axiom sets for the three assigned declarations in `QS.Quartic.Ellipse.Half`. The [verification record](verification.txt) includes the cluster output and the separate checks of inherited inputs. This supersedes the [workstation report](result_1.md).

| Original Boolean equation | Result | Axioms |
| --- | --- | --- |
| [pu23_check](../../lean-pressure/QS/Proofs/QuarticRigidityHalfPU23.lean#L5752) | Proved | `propext`, `Classical.choice`, `Quot.sound` |
| [pv32_check](../../lean-pressure/QS/Proofs/QuarticRigidityHalfPV32.lean#L5684) | Proved | `propext`, `Classical.choice`, `Quot.sound` |
| [transferRemainder](../../lean-pressure/QS/Proofs/QuarticRigidityHalfBasisC52.lean#L17) | Proved | `propext` |

These internally checked kernel results close all three X225 obligations. I found no mathematical GAP and propose no change to a frozen statement. The [handoff for X254](NOTES.md#handoff-for-x254) records the hazards of regenerating the old files. Direct replacement and relocation remain with X254.

## Scope of the result

[QuarticRigidity.proof](../../lean-pressure/QS/Proofs/QuarticRigidity.lean#L36) applies `QuarticRigidity_of` to `ParticularConics.proof` (22) and `PressureRows.proof.2` (19). **The parent still has inherited obligations at this pin.** A cached check of those inputs found only the standard axioms for 19. [Statement 22](../../lean-pressure/QS/Proofs/ParticularConics.lean) uses 19, 20 and 21. Its proof and the proofs of `ParticularAlgebraicity` (20) and `ParticularPlaces` (21) each report `sorryAx`. The [17 imported admission warnings](verification.txt#L51) agree between the cluster and the local run. They identify the outstanding source lemmas in those imports. The job printed axioms for the three assigned roots only. A complete reachable list for the parent belongs to the combined revision.

The frozen statement and witness hashes match the register. The witness proof has its own pre-existing admission outside this assignment. No frozen file, witness, prior generator, test or vacuum source changed. No test module imports the changed proofs. Per the targeted workflow in `904e7e4:lean-pressure/README.md`, ORCH owns the combined package check and the release comparator is deferred.

## Why the successful build applies

1. The supplied stripped log matches `372bf0c:rounds/R24/cluster_out/ORCH_targetsX225/targetsX225_33144386.txt` byte for byte. Lines 10–20 and 10977–10981 identify the successful attempt, inputs, builds, axioms and exit status. The job used driver checkout `6c34fa986` and **source commit `54830432b243ebbfb0060cfe10508890216a7c57`**.
2. At that driver revision, `swarm/ORCH/cluster/pressure_merged.sh` checks the archive commit ID before extraction, compares the toolchain, Lake configuration, manifest and key inputs with the cache, then makes a private build copy. The X225 case of `pressure_targets.sh` sets one Lean thread, checks all 69 file hashes, builds the two targets below and runs `lake lean` with the three explicit `#print axioms` commands. It requires each root to appear and rejects `sorryAx` in the printed axiom output.
3. The final X225 checkout has the same `lean-pressure` Git tree, `7fa1198328959cf5f6132f0733c4bd7f9a6dbb59`, as the source commit. The manifest also matches. I checked the working files and all 69 hashes. Against the starting revision `1ace35f`, the three edited files differ only by a private import and the replacement of the corresponding proof. The other changes under `lean-pressure` are the new generator and 74 new HalfSplit modules.

## Cost and resources

The earlier job 33138882 stopped when the file quota prevented writing an olean. The successful attempt `run-33144386-2` used that job's cached dependencies. Slurm reports two restarts, two allocated CPUs, 32 GiB requested, elapsed 4 h 03 min 44 s for the last attempt and batch MaxRSS 21,725,644 K. Lean 4.36.0 ran with one thread in the X225 target case. The timing lines include dependency work and Lake cache validation.

| Cached Lake target under QS.Proofs | Wall seconds | User seconds | System seconds | Largest process RSS in KiB |
| --- | ---: | ---: | ---: | ---: |
| `QuarticRigidityHalfSplitOUTULData0` | 3,644.90 | 3,266.88 | 148.85 | 7,069,136 |
| `QuarticRigidity` | 10,861.95 | 7,518.43 | 553.67 | 7,615,352 |

The [5 GiB workstation run](timings.txt) stopped in OUTULData0. The cluster finished that module and all remaining targets on unchanged Lean sources. No X225 calculation awaits a larger machine. These measurements do not establish a minimum allocation or the cost of a direct replacement.

## Proof route and normalization

The two pressure targets compare entries of the original symbolic [rawBf5](../../lean-pressure/QS/Proofs/QuarticRigidityHalfDirect.lean) using `fifth 2` and the original tables at scale 2,764,800. The approach follows M220's splitting by key. [Test and patch](../../lean-pressure/QS/Proofs/QuarticRigidityHalfSplit.lean) prove ordered list equality at a present key and preserve all other rows. The [suffix lemma](../../lean-pressure/QS/Proofs/QuarticRigidityHalfSplitFold.lean) composes consecutive ranges in the original right fold. [Guard lemmas](../../lean-pressure/QS/Proofs/QuarticRigidityHalfSplitGuards.lean) preserve the support checks, including on discarded rows.

The raw pressure denominator contains a factor of 2⁸⁸. To avoid low-bit collisions, [HalfSplitScale](../../lean-pressure/QS/Proofs/QuarticRigidityHalfSplitScale.lean) permits division of the scale and coefficients of the binormal shape and two wind components by 2³² after checking divisibility. The final products recover the exact original tables by a factor of 2⁵⁴. [outU_compare](../../lean-pressure/QS/Proofs/QuarticRigidityHalfSplitOUTU.lean#L1575) and [outV_compare](../../lean-pressure/QS/Proofs/QuarticRigidityHalfSplitOUTV.lean#L1580) therefore preserve the original comparison against any target. The last steps use `decide +kernel`.

The transfer uses the original ordered merge of 12,618 terms. Recoding changes the order, so the 9,144 terms of the sparse arithmetic replay give a different list. [empty_split](../../lean-pressure/QS/Proofs/QuarticRigidityHalfSplit.lean) composes consecutive blocks whose reductions are empty, without a sorting assumption. [residue_check](../../lean-pressure/QS/Proofs/QuarticRigidityHalfSplitTransfer.lean#L43) uses five groups of lengths 1,533, 1,885, 2,318, 4,338 and 2,544. The separate [transferGuard](../../lean-pressure/QS/Proofs/QuarticRigidityHalfQuotC52.lean#L3394) checks the recoding and both carries.

For the forced datum let $d'=d.\mathrm{without}\ 4$. As clarified in `61b343a:swarm/X250/REVIEW.md` §5, the normalization is

$$
3((P_v)_{32}-(P_u)_{23})=6C_{52}(d')=24b_{44}(d).
$$

The factor four in [Forcing.c52](../../lean-pressure/QS/Proofs/QuarticRigidityTransport.lean#L43) applies to $C_{52}(d')$. The jet scale is 17,280 and $17{,}280\cdot6=48\cdot2{,}160$. [Half.last](../../lean-pressure/QS/Proofs/QuarticRigidityHalfLast.lean#L19) applies [c5](../../lean-pressure/QS/Proofs/QuarticRigidityLast.lean#L35) with $i=j=2,L=8$ to get the full `RawHalf.Last` formula used by [exclude_conic](../../lean-pressure/QS/Proofs/QuarticRigidityMoving.lean#L85). The X250 projection suffices for the narrower coefficient exclusion under its reviewed hypotheses. These proofs use the full entries and no projection assumption.
