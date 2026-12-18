# X293 · Large tilt in 20 and 13

The shared exclusion and both conditional applications are proved in Lean
at `cbf4ace`. Both requested statements still depend on named lemmas
assigned to other lanes. No mathematical GAP found. No frozen changes
or proposed changes. The checks here are internal.

| Companion | Statement and status |
|---|---|
| 20 | [LargeTilt.exclude](../../lean-pressure/QS/Proofs/AlgFastBranchPoleTests.lean) proved except for the three common inputs below and the 20 chart. [LargeTilt.conditional](../../lean-pressure/QS/Proofs/AlgLargeTiltParticular.lean) proves the application with all four hypotheses explicit. |
| 13 | [Path.pure_x](../../lean-pressure/QS/Proofs/TransverseLargeTiltEnd.lean) proved except for the same three inputs and the 13 chart. [PureX.conditional](../../lean-pressure/QS/Proofs/TransverseLargeTilt.lean) proves the application with all four hypotheses explicit. |

For 13, after opening the third case of `Fast.Chart.exceptional`, apply
`h.pure_x hj q hw nw pole hu ht ha hb hs`. The hypotheses follow directly
from `Other`. In the three other choices of W a small coordinate would
equal W/W. Thus W=X. No boundedness, surface dimension bound,
algebraicity of the orbit, `hg` or use of `Path.no_other` is needed.

## Integration

Five new named placeholders isolate these external dependencies in the
two unconditional statements. Replace each whole proof with the term in
the table once the producer is available, adding its import there.
The [three common inputs](../../lean-pressure/QS/Proofs/AlgLargeTiltInputs.lean)
have namespace `QS.LargeTilt.Inputs`. The two chart inputs unfold the
corresponding `raw` definitions.

| Named lemma | Why open and intended proof |
|---|---|
| `Inputs.signed` | Inherited X292 rigidity calculation at the signed fixed point, pending the separate kernel check. Use `QS.Isotropic.Check.rigid QS.Isotropic.Check.direct`. |
| `Inputs.origin` | X305 must classify ordinary Euler series at the origin over any extension of ℂ. Use `QS.LargeTilt.classification`. |
| `Inputs.endpoint` | X306 must prove the angular series classification at dy=−12. Use `QS.LargeTilt.edgeClassification`. |
| [QS.ParticularAlg.Fast.Branch.LargeTilt.prepared](../../lean-pressure/QS/Proofs/AlgLargeTiltTest.lean) | X304 must derive the chart equations and correction support for 20. Use `QS.ParticularAlg.Fast.Branch.largeTiltReady h hx`. |
| [QS.RankTransverse.V.PureX.prepared](../../lean-pressure/QS/Proofs/TransverseLargeTiltEnd.lean) | X304 supplies the parallel calculation for 13. Use `h.largeTiltReady hx`. |

Keep the X292 files provided by ORCH at `827043f` once. The shared
interfaces [Frame](../../lean-pressure/QS/Lib/AlgLargeTiltFrame.lean),
[Chart](../../lean-pressure/QS/Lib/AlgLargeTiltChart.lean),
[Edge](../../lean-pressure/QS/Lib/AlgLargeTiltEdge.lean) and
[Zero](../../lean-pressure/QS/Lib/AlgLargeTiltZero.lean) are unchanged
since `9c7b21c`. X304 corrected my preliminary value for g in 13 to zero
because Jet.Q lacks the K X term. All three correction constants are
arbitrary in the proof. [The handoff](interfaces.md) includes the correction
and the [finite endpoint pilot](edge_guards.py) for X306. The pilot checks
both exceptional values Y=16,−3/2, removes h by a linear combination and
checks the remaining guards. It is separate from Lean's proof obligations.

## Route and departures from X153 H and L

Start at [QS.LargeTilt.exclude](../../lean-pressure/QS/Proofs/AlgLargeTiltExclusion.lean).
The generic place gives the ℓ-axis and its origin in the eight-generator
X chart. The proof works in arbitrary dimension.

1. [Fixed.euler_arc](../../lean-pressure/QS/Lib/AlgLargeTiltEuler.lean)
   gives a nonconstant Euler arc even when positive tangent eigenvectors
   are invisible to the multiplicative coordinates. On the positive
   spectral quotient take the greatest ratio of log degree to weight,
   initially on a finite range containing the positive tangent weights
   and a surviving coefficient. A first violation beyond that range gives
   a higher tangent eigenvector. The leading log coefficients on the
   resulting slope multiply and satisfy the ordinary Euler law.
   [Site.arc](../../lean-pressure/QS/Proofs/AlgLargeTiltTangent.lean)
   bounds those tangent weights by seven at both equilibria.
   The ℓ rate and the norm give ℓ=c=0. This supplies X305's input directly.
2. On H1, [Change.reject](../../lean-pressure/QS/Proofs/AlgLargeTiltOverlap.lean)
   clears powers of u and carries the prime to X281's signed frame for
   either sign. X292's `tilted_prime` forces x=0 there, contrary to ux=1.
   This uses the shared signed laws. X281's moving projection at x=1
   is unnecessary because X292 works directly at x=−2.
3. On H2, [Second.specialize](../../lean-pressure/QS/Proofs/AlgLargeTiltBoundary.lean)
   uses transcendence of the moving y to reach any chosen point.
   For d≠0 choose dy=−12 and use the same Euler argument again. X306
   leaves the angular arc with parameter t and w=−32t².
   In its first normal neighbourhood the norm and pole laws remove c,ℓ.
   [LinearEdge.vanish](../../lean-pressure/QS/Proofs/AlgLargeTiltRank.lean)
   applies E+6, E, E−3, E−1 for E=2δ to the linearized pressure equation.
   Four slots disappear. The two remaining polynomials have opposite
   leading coefficients at degree seven and equal nonzero leading
   coefficients after one further E at degree eight. The determinant
   is nonzero for every profile. Vanishing of all normal directions
   [contradicts Nakayama](../../lean-pressure/QS/Proofs/AlgLargeTiltEndpoint.lean).
4. For d=0 choose y=1. The [Rees algebra](../../lean-pressure/QS/Lib/AlgLargeTiltInitial.lean)
   gives a nontrivial normal direction. Project with E=−2δ using
   [Observe](../../lean-pressure/QS/Lib/AlgLargeTiltObserve.lean) and
   [Waves](../../lean-pressure/QS/Lib/AlgLargeTiltWaves.lean).
   [Weights 14,12,8](../../lean-pressure/QS/Proofs/AlgLargeTiltQuadratic.lean)
   kill the weight-seven mode and give
   220h(u²+v²)=129u² and 35J²+47u²+20v²=0, where J is the weight-four
   angular amplitude. The norm is nonzero in this direction, so the pole
   law forces w=0 identically. Only then use weight 10 to obtain Jv=0
   and u≠0. At [weight 18](../../lean-pressure/QS/Proofs/AlgLargeTiltCubic.lean)
   the corrections involving c or ℓy disappear. This gives
   18700h(u²+v²)=4407u²+9735v², impossible in either case.

The pressure row is regrouped and differentiated directly in Lean.
No new generated data, determinant table or long list of Lie derivatives
is needed. The spectral and Rees arguments may be useful for other
exclusions before a surface bound is available.

## Verification

Cached targeted build and [eight axiom checks](axioms.txt) passed at
`cbf4ace`. The Euler theorem, both H2 exclusions, the common theorem and
both conditional applications have only `propext`, `Classical.choice`
and `Quot.sound`. The last two roots also show `sorryAx` through the
inputs above. No full audit or comparator was run in this lane.
The third command reproduces the separate endpoint pilot added with this report.

```bash
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock \
  swarm/sw lean-pressure X293 lake build QS.Proofs.AlgFastBranchPoleTests QS.Proofs.TransverseLargeTiltEnd
bash swarm/X293/audit.sh
swarm/sw run X293 swarm/X293/edge_guards.py
```

The initial cluster check compiled Frame and Chart and returned seven
errors in Log. These were corrected before the successful local builds.
The sandbox makes the git index read-only inside `swarm/sw sync`.
I committed explicit paths with git before syncing and checked the worktree.
