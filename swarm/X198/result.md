# X198 · PressureRows

**19 is proved.** [PressureRows.proof](../../lean-pressure/QS/Proofs/PressureRows.lean) proves both clauses of the [frozen statement](../../lean-pressure/QS/Statements/PressureRows.lean). No open lemmas, mathematical GAPs or proposed changes. The only companion proof invoked directly is `RadialTransport.proof` (18), for the force and the split with the same pairs. All Lean changes are under `lean-pressure/QS/Proofs/`. The last proof commit is `0e6df6e`.

## Physical disk

* [DiskRowsJets](../../lean-pressure/QS/Proofs/DiskRowsJets.lean) uses the general `RankDisk` jet rules on the original Cartesian slices. The profile jets are right jets with \(q=2\psi\). Cancellation of \(q\) in the angular factor is coefficientwise.
* [DiskRowsMean](../../lean-pressure/QS/Proofs/DiskRowsMean.lean) combines the force and particular-solution equations **before** taking jets. The unknown circle mean cancels. The degree zero, two and four mean operators annihilate rotation, so the combined profile is forced through degree six, including the speed derivative term. This avoids differentiating a circle average.
* [DiskRowsParticular](../../lean-pressure/QS/Proofs/DiskRowsParticular.lean) uses a weighted rotation integral to put a centered smooth function in the image of \(R\). The inverse formula is verified on that image through degree four. [DiskRowsTransport](../../lean-pressure/QS/Proofs/DiskRowsTransport.lean) uses the chain rule and Euler's homogeneous identity on signed diameters to recover the binary jet of the homogeneous solution of 18. It keeps both phases.
* [DiskRowsFrame](../../lean-pressure/QS/Proofs/DiskRowsFrame.lean) commutes the axial derivative through the jet by mixed partial symmetry. [DiskRowsPhysical](../../lean-pressure/QS/Proofs/DiskRowsPhysical.lean) applies the metric and signed determinant formulas to the **sixth** jet of actual displacement. [DiskRowsLinear](../../lean-pressure/QS/Proofs/DiskRowsLinear.lean) forces the linear part from the equations, centering and the definition of tilt. The constant curl gives Riccati and then the shifted rates.
* [DiskRowsStep](../../lean-pressure/QS/Proofs/DiskRowsStep.lean) proves stability of each tested column under changes in higher shape degrees. The next tangent differential cancels in the curl. [DiskRowsInduction](../../lean-pressure/QS/Proofs/DiskRowsInduction.lean) identifies each cumulative shape through degree five, including its free binormal coefficient. The same argument gives every tested column zero and hence all ten rows.

## Independent algebra

[DiskRowsIncrements](../../lean-pressure/QS/Proofs/DiskRowsIncrements.lean) takes only `RegularOn J`. Removing the newest pairs preserves every earlier solve and the current displacement before the last pivot. The direct curl change follows by degree. For the returned rows, differentiate the change of the solved coefficient on the open set and substitute the oscillator equations. No physical compatibility, pressure sign, return condition or Riccati assumption enters this clause.

Some intermediate facts hold more generally. `DiskRows.var_pivot` characterizes a trial function pointwise for every \(m\ge2\) with positive local curvature and nonzero \(n\). `DiskRows.direct_terminal` and `DiskRows.deltaC_eq` require no regularity. `DiskRows.ev_part` works at every degree. The reusable polynomial interface `DiskRows.Equations` separates the physical Taylor calculation from reconstruction.

## Verification

`swarm/sw lean-pressure X198 check.sh` passed on `7192d5c` with the proof tree of `0e6df6e`. The frozen hashes passed, the forbidden-construct scan had zero hits, and all 9,130 build jobs completed. The project audit marked `QS.PressureRows.proof` frozen and proved, with exactly `propext`, `Classical.choice` and `Quot.sound`. In particular it has no dependency on the unfinished rank-one velocity lemma. The 47 declarations using `sorry` elsewhere include the separate witness, which was outside this lane. These checks are internal.

Automatic approval rejected running sync outside the sandbox and a request to cancel the audit lock wait, each with “approval request failed”. Named Git commits and a clean copy of the index allowed sync inside the sandbox. The queued audit ran to completion in about four minutes after obtaining the lock. I had set its timeout to 4,800 seconds in error. It finished within the one-hour limit.
