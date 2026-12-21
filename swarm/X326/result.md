# X326 · One join library

No GAP, no remaining lemma and no proposed frozen change. The proof revisions are
`8c7dc33` and `9c70790` on top of `17997bb`. All Lean changes are under
`lean-pressure/QS/Proofs`. The diff retires 15 modules and adds
`JoinInterpolation` (2,288 insertions, 7,482 deletions over 116 files).

## What is shared

The census correctly identified duplication. The later proofs also contained useful
generalizations. I retained the `ZeroJoin*` file names for the common layers to avoid a mass
rename. Start at `ZeroJoinEstimates` for the map of the library.

- `JoinSetting` requires nonzero speed at an arbitrary pairing. Its `meridian_inputs`
  constructs the common reference, estimates and slabs. M316's extra nonzero-speed
  argument is needed for isodynamic inputs. Both isodynamic branches use it.
  `JoinSetting.local_rotation` sums the same mean, fixed and high bounds in all three
  proofs. Only the four tests and the fixed-mode estimate vary.
- The physical slabs of 34 and the coordinate strips of B4.5 both have an inward cone.
  `JoinInterpolation.jets` treats an arbitrary family of signals with uniform bounds.
  The single-function specializations take a constant family. Flat-frontier mean estimates
  now use the same orbit lemmas.
- `Meridian.High.Join A₀` records the pairing on the central leaf. Magnetic paths retain the
  toroidal term. If smooth functions agree on the leaf, differentiation along both a
  magnetic path and a rotation orbit cancels that term in `Join.eq_tangent`.
  This gives one tangential jet argument, even without invariance of the functions.
  The first two pivots use the common factorization of J and the vanishing of γ = A H c,
  from A = 0 or H = 0. Both slow arguments use the Wronskian and affine lemmas of
  `Point.View.Clock`, for dot and its rescaling by b². The final slow tests still need
  different hypotheses.
- `Meridian.Fixed.Family` is indexed by the pairing branch. This keeps the two genuine
  lists of six fields and the extra pressure-increment data in the nonzero case.
  Normalization uses the lower bound F^(3/2 − loss). The zero-pairing proof takes
  loss = 1/2 and allows an arbitrary positive prefactor. The limits, maximum principle,
  shrinking and extremum selection are shared. A marker can track one complex value or a
  triple. Each branch retains its own commutations and final vanishing argument.

I removed the unmentioned helpers in the assigned families, including the unused integral
lemma in `IsodynamicJoinShearTransfer`. I left four standalone modules outside the census's
top closure alone. `ZeroJoinCurve`, `ZeroJoinReturn`, `ZeroJoinDifference` and
`ZeroJoinInterpolate` have no other Lean importers in this checkout, apart from the last
importing the preceding one. They contain separate general results from early attempts.

## Resources

I used the X326 worktree, cores 0–1, the 4 GB lane allocation, one Lake thread and
the local Mathlib cache. These are measurements of the affected proofs only. On
the original sources (`17997bb`) and on the final sources (`9c70790`), I ran
`bash swarm/X326/measure.sh` from the repository root. This warms the targets,
moves aside only the relevant proof traces and repeats the cached build with
`/usr/bin/time -v`. The two target lists are identical. Every changed proof module
is present in the corresponding list of rebuilt modules.

| Metric | [Before](before.txt) | [After](after.txt) |
| --- | ---: | ---: |
| Proof modules rebuilt | 155 | 141 |
| User CPU, seconds | 557.63 | 410.76 |
| System CPU, seconds | 74.45 | 65.54 |
| Elapsed including admission, seconds | 464.17 | 353.30 |
| First to last trace completion, seconds | 450 | 347 |
| Maximum process RSS, KiB | 1,552,956 | 1,989,652 |

Total CPU fell from 632.08 s to 476.30 s in these runs. Workstation load varied.
The first-to-last trace interval omits the initial module as well as startup and
the admission queue. Individual Lake times are rounded and can overlap.

The higher process peak in the aggregate run prompted a [targeted scan](peak-scan.txt).
`IsodynamicJoinShearTransfer` was the largest process. Its only source change is
deletion of `integral_deriv_periodic`. I compared it together with its three touched
geometry dependencies in three successive pairs, each time restoring the original
four sources and then the refactor. The command at each revision was

```sh
bash swarm/X326/profile.sh QS.Proofs.IsodynamicJoin{GeometryLeaf,GeometryLocal,Geometry,ShearTransfer}
```

| Peak process RSS, KiB | Original | Refactor |
| --- | ---: | ---: |
| Pair 1 | [1,991,492](before-peak.txt) | [1,992,348](after-peak.txt) |
| Pair 2 | [1,994,200](before-peak2.txt) | [1,986,236](after-peak2.txt) |
| Pair 3 | [1,989,352](before-peak3.txt) | [1,986,488](after-peak3.txt) |
| Median | 1,991,492 | 1,986,488 |

The peak was the shear transfer in every pair. The ranges overlap and the median
difference is 0.25%. I see no reproducible increase. Each profile includes sampled
Linux process high-water marks and separate maxima of anonymous and file-backed RSS.
Those maxima can occur at different times. The table uses GNU time's maximum
process RSS. The original source itself reached about 1.99 million KiB every time
in these comparisons, so the first aggregate run understated its usual peak here.

## Proof checks on 9c70790

| Frozen statement | Result |
| --- | --- |
| `ZeroPairingJoin` | Proved through the common local rotation argument |
| `IsodynamicZeroPairingJoin` | Proved with 34's fixed modes and the constant-strength slow test |
| `IsodynamicNonzeroPairingJoin` | Proved using the common estimate and the nonzero branch of the fixed modes |
| `IsodynamicJoinInputs` | Proved from the shared meridian estimates |
| `IsodynamicJoinTests` | Proved on the common tangential jet domain |
| `IsodynamicJoinFixedModes` | Proved with the common normalization and extremum selection |
| `IsodynamicJoinGeometry` | Proved with the shared local geometry |
| `IsodynamicJoinShear` | Proved, checked as a downstream client |
| `FlatFrontierEstimates` | Proved, checked as a downstream client |

The [cached client build](clients.txt) included the seven targets and the three
additional clients `IsodynamicJoinShear`, `FlatFrontierEstimates` and
`FlatFrontierCollar`. Its peak of 2,509,284 KiB covers additional, unchanged modules.
The [15 axiom checks](axioms.txt) include the nine roots above, the transfer formula,
two mean lemmas, two strip bounds and `JoinInterpolation.jets`. All 15 list exactly
`propext`, `Classical.choice` and `Quot.sound`. No new or inherited `sorryAx`.

```sh
export SW_MEM_GB=4 LEAN_NUM_THREADS=1 SW_TIMEOUT=2400
swarm/sw lean-pressure X326 lake build QS.Proofs.{ZeroPairingJoin,IsodynamicZeroPairingJoin,IsodynamicNonzeroPairingJoin,FlatFrontierMean,FlatFrontierEstimatesInterpolate,IsodynamicJoinGeometry,IsodynamicJoinShearTransfer,IsodynamicJoinShear,FlatFrontierEstimates,FlatFrontierCollar}
cp swarm/X326/axioms.lean lean-pressure/scratch/X326axioms.lean
swarm/sw lean-pressure X326 lake lean scratch/X326axioms.lean
```

These are internal targeted checks. The integrated cluster `check.sh` remains with
the orchestrator as specified by the brief. I ran `swarm/sw sync X326` after committing
with Git. In this sandbox its own Git staging step reports a read-only index, so I
verified the commits and worktree separately.
