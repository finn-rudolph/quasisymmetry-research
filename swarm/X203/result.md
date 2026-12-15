# X203 · Rank-one strength disk

## Outcome

Proved `QS.RankDisk.exists_gauged_disk` in [RankDiskPhysical](../../lean-pressure/QS/Lib/RankDiskPhysical.lean), with the original hypotheses and conclusion. No open lemmas or mathematical gaps. No changes proposed to frozen statements. The only edits to the old file are the import, documentation for this lemma and the proof. The new supporting modules are `QS.Lib.RankGauge*`. The rows, witnesses, frozen sources and vacuum project are untouched.

## Construction and differences from the source

* `RankGaugeInput` chooses a single section of the supplied action inside the signed-label neighborhood of 06. It keeps 03's potential and 07's bounds for that action. The strength has nonzero differential on the core, and its restriction to the section is a submersion. The rank-one primitive Hessian annihilates the action tangent, so restricting to this section preserves its rank.
* `RankGaugeArea` and `RankGaugePivot` use x = ‖B‖/b₀ − 1 and integrate a signed area density for the other coordinate. Before the change of length the density is εj/(A₀b₀) relative to the section of 06, and the height f is ε(Ψ − Ψ₀)/A₀. This absorbs the sign at the beginning. A final vertical shift and rescaling give H(x,y) = d f(x, y/d² + s(x)). The determinant condition is d² times the pullback density equal to one. Both signs of j and ε work.
* `RankGaugeNormal` treats V by a single implicit graph fᵧ(x,s(x)) = 0, including the preliminary linear diagonalization. Choose d³ = fᵧᵧ(0). All the Hᵢ₁ vanish by restriction to the graph. The null line and the two-sided Taylor argument give the constraints through order five. In L the mixed Hessian entry is already zero. Choose d = 1/fₓₓ(0) and take s linear with slope −fₓₓᵧ/(2fₓᵧᵧ) at zero if the denominator is nonzero, and zero otherwise. `Gauge.quartic` in `RankGaugeParabola` tests the normalized minimum along (−et²/2,t), giving H₀₄ ≥ e²/8.
* `RankGaugeMean` differentiates the pullback of the magnetic covector minus the potential times dΨ along the action. The two derivatives cancel. Integrating this invariant part divided by the pairing on rays supplies the longitude shift. The remaining potential multiplier is εA₀/b₀ times the actual potential. The argument uses X188's inverse and radial division lemmas without any Morse assumption and M246's equilibrium scaling identities with nonzero signed factors.
* `RankGaugeHamilton`, `RankGaugePair` and `RankGaugeForce` prove the velocity, area and covector equations and contract the pullback curl with the magnetic velocity. Transport and Hessian symmetry cancel the extra terms. The force equation extends to the core by continuity of the one-sided profile derivatives. `RankGaugeBounds` and `RankGaugePeriod` bound the inverse chart derivative on a compact period, compare ‖DΨ‖ to |Hₓ| + |Hᵧ| and apply the higher derivative composition bound. Periodicity gives all longitudes.

## Extra conclusion

`QS.RankDisk.Gauge.construct_with_leaves` in [RankGaugeAssembly](../../lean-pressure/QS/Lib/RankGaugeAssembly.lean) yields the same disk together with [FullLeaves](../../lean-pressure/QS/Lib/RankGaugeLeaves.lean). Each sufficiently small original regular leaf, after the signed similarity, equals the image of the entire corresponding H-level in the chart. The new values are positive and strictly increasing in the supplied label. The proof uses openness of the chart image, shrinking around the full axis, and the signed label on that same product. The assigned conclusion follows by projection.

## Verification

* Last Lean commit `7448c35` on the X203 worktree branch. `swarm/sw lean-pressure X203 lake build QS.Proofs.RankOneDisk` succeeded.
* `SW_TIMEOUT=3600 SW_MEM_GB=4 swarm/sw lean-pressure X203 check.sh` passed on those sources. The full build completed with 9,422 jobs. The check found zero forbidden constructs and audited 20,345 declarations. It lists frozen `QS.RankOneDisk.proof` as proved. The axiom records for `QS.RankDisk.exists_gauged_disk` and `QS.RankDisk.Gauge.construct_with_leaves` contain only `propext`, `Classical.choice` and `Quot.sound`.
* The separate `QS.RankOneDisk_witness.proof` is still a named `sorry` in this checkout, outside the assignment. This is an internal Lean check. No comparator or independent review was run by X203.
* The sandbox mounts the worktree index read-only. I committed named files with the approved Git commands before running `swarm/sw sync X203`. Its redundant staging step reports an index-lock error. Git status verifies that the files are committed.
