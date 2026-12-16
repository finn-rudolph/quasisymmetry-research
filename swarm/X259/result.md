# X259 · Principal faces and the moving conic in companion 20

Both assigned theorems are proved at `d89aebe520e73ccfe8cfc46282c4a33f0fb38774` in
[AlgFastBranchPoleTests](../../lean-pressure/QS/Proofs/AlgFastBranchPoleTests.lean).
No new open lemmas, mathematical gaps or proposed frozen changes. No
other test, statement, witness, shared library or generator changed.

* `principal_faces` follows from `QS.Conic20.faces` for the supplied
  place, including the case of a residue field larger than ℂ.
* `Angle.moving` follows from the stronger `QS.Conic20.finite_choice`.
  On every finite face, either $1+v^2$ or $B$ has positive order
  (allowing zero). The conic hypothesis is redundant here.

## Proof route

1. [Rows](../../lean-pressure/QS/Proofs/AlgFastConicRows.lean) and
   [Chart](../../lean-pressure/QS/Proofs/AlgFastConicChart.lean) put the
   actual Laurent germs of 20 in polar coordinates. The pilot orbit
   from 27 would require different pressure rows. The short direct
   checks in [Scale](../../lean-pressure/QS/Proofs/AlgFastConicScale.lean)
   verify the corrected angular pivot, the same principal quartic and
   the same top two layers for the angular normal calculation. The
   weight-two cover in [Cover](../../lean-pressure/QS/Proofs/AlgFastConicCover.lean)
   is needed only for a polynomial contradiction. With all linear
   coordinates zero, the quartic becomes $8s^2$.
2. [Patch](../../lean-pressure/QS/Proofs/AlgFastConicPatch.lean) slows
   the derivative by the reciprocal pivot and adjoins bounded coordinates.
   [Prime](../../lean-pressure/QS/Proofs/AlgFastConicPrime.lean) uses
   `ConicEnd.project` and passes to a fraction field. Both the reciprocal
   pivot and the inverse norm vanish at this differential prime inside
   the original centre. This avoids differentiating in the original
   valuation ring. [System](../../lean-pressure/QS/Proofs/AlgFastConicSystem.lean)
   gives the principal flow with its Euler multiplier.
3. [Patch.resolve](../../lean-pressure/QS/Proofs/AlgFastConicResolve.lean)
   applies `IndependentClock.Shell.ten_jets` to the quartic and nine Lie
   derivatives. This reuses the X250 weight-15 cut in place of X153's
   degree-16 calculation. Algebraic coordinates are stationary since
   the constants contain ℂ. Specialize the stationary equations and the
   vertical or isotropic alternatives to the given residue via
   [Image](../../lean-pressure/QS/Proofs/AlgFastConicImage.lean).
   [Fixed.classify](../../lean-pressure/QS/Proofs/AlgFastConicFixed.lean)
   uses elementary factorizations. When both $b$ and $u$ are nonzero,
   the planar equations force isotropy. At $x=-m$ the radial equation
   gives $(4a-m)(u-a)=0$, leaving only small quartic evaluations.
4. X223's overlap at $u=p/ρ=0$ is handled before specializing.
   [exclude_cone](../../lean-pressure/QS/Proofs/AlgFastConicAngular.lean)
   uses `Shell.Free.angular` at the differential prime, where the p
   chart is valid and $b$ is transcendental. Centre a valuation there.
   Divide the five small normal functions by one of largest size,
   using [Layers](../../lean-pressure/QS/Proofs/AlgFastConicLayers.lean)
   and [Frame](../../lean-pressure/QS/Proofs/AlgFastConicFrame.lean)
   for the first-order system. A second differential prime kills the
   common scale. `Direction.Normal.angular_rank` forces all five ratios
   to vanish, contradicting the pivot. This excludes the entire moving
   angular case even when its specialization leaves the p chart.
   [Finish](../../lean-pressure/QS/Proofs/AlgFastConicFinish.lean) reads
   off the faces and the finite dichotomy.

## Targeted checks

With `SW_MEM_GB=5 LEAN_NUM_THREADS=1` on this worktree, the cached
checks for `d89aebe520e73ccfe8cfc46282c4a33f0fb38774` were

```sh
swarm/sw lean-pressure X259 lake build QS.Proofs.AlgFastBranchPoleTests QS.Proofs.AlgFastBranchPrincipal QS.Tests.ParticularInterfaces
swarm/sw lean-pressure X259 lake lean scratch/conic_axioms.lean
```

Both commands passed. The scratch module was

```lean
module
import QS.Proofs.AlgFastBranchPoleTests
#print axioms QS.ParticularAlg.Fast.Branch.principal_faces
#print axioms QS.ParticularAlg.Fast.Branch.Angle.moving
#print axioms QS.Conic20.finite_choice
```

All three reported only `[propext, Classical.choice, Quot.sound]`.

The unassigned existing obligations in the shared file remain
`Angle.axis`, `Isotropic.tilt`, `Isolated.exclude`, `LargeTilt.exclude`,
`Vertical.line`, `Vertical.axis`, `Vertical.beta`, `Station.first` and
`Station.second`. The two assigned proofs do not depend on them.

I applied the 14:00 and 14:03 inbox guidance. This required no bulky
generated checks, size-based splits, memory engineering or cluster requests.
Git metadata is read-only to the sandboxed sync wrapper. The elevated
sync request failed approval. I committed
the named files with the allowed Git commands and ran `swarm/sw sync X259`
to refresh the lane timestamp.
