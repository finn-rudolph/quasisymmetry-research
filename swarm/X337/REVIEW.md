# X337 proof review

**ACCEPTED at `6854c789aff2b277acb2f17b387d54baf3b8b83a`.** The previous
`sorry` in 29′ is closed. The switch in 30 preserves the hypotheses and
conclusion. None of the eight checked roots has a new or inherited proof
obligation. I found no mathematical GAP, frozen change or new certificate method.

## Proofs

I compared the [29′ application](../../lean-pressure/QS/Proofs/PressureP5Rigidity.lean#L18)
with the [assembly signature](../../lean-pressure/QS/Proofs/PressureP5Assembly.lean#L96),
the companion statements and their proof declarations. Each argument is
`QS.<name>.proof`, in exactly this order.

| Position | Companion | Name |
|---:|---|---|
| 1 | 19π | `ConicFifthSlots` |
| 2 | 22 | `ParticularConics` |
| 3 | 23F | `FullSpeedTest` |
| 4 | 23H | `HalfSpeedTest` |
| 5 | 24 | `ActiveClockField` |
| 6 | 25E | `EarlyPairConic` |
| 7 | 25F | `ConicCubicFrequency` |
| 8 | 26′ | `CubicFirstConic` |
| 9 | 28 | `IndependentClockExclusion` |

The early-pair argument uses 24, 28, 25E and 25F before the full-speed
test. [26′](../../lean-pressure/QS/Proofs/CubicFirstConic.lean#L77) already
incorporates 25C and 26C. On its type 2 subarc, regularity, compatibility
and P5 restrict to the same data. The [half-speed](../../lean-pressure/QS/Proofs/PressureP5Assembly.lean#L25)
and [full-speed](../../lean-pressure/QS/Proofs/PressureP5Early.lean#L139)
arguments each obtain a representation from 19π and use that very representation
for Π and the exclusion. This also covers both zero-wave alternatives of 22
on the original interval. Fixed curvature uses 23K through `FixedK.rigidity`.

[30](../../lean-pressure/QS/Proofs/DefiniteCircle.lean#L13) keeps 08, 17, 18
and 19 in place. In [normalizedData](../../lean-pressure/QS/Proofs/DefiniteCircleAssembly.lean#L21),
19 supplies one family `pairs` on the gauged disk `f`. Regularity, compatibility
and P6 all concern `f.rowData pairs` on `Set.univ`. The [new application](../../lean-pressure/QS/Proofs/DefiniteCircleAssembly.lean#L89)
uses the same nonempty, preconnected real line and supplies `⟨h6.1, h6.pi⟩`.
The first projection is P5 by definition. For every eligible subarc and
every representation, [P6.pi](../../lean-pressure/QS/Proofs/PressureP6Pi.lean#L26)
restricts the zero rows Q₅, C₅₂ and C₅₃. Conic independence on the infinite
curvature-squared image forces their expansion polynomials to vanish, hence
H, L and B vanish. No C₅₄ equation or fresh choice of pairs is needed here.
29′ returns the same `ConstantOn` for all three functions on the whole line.
The axis identification, scaling, tangent and closed-circle argument are unchanged.

## Integrated evidence

Only the two proof wrappers differ in `lean-pressure/` from `87849a7`.
The reviewed revision and the cluster input `713cbdfaf6242eceb662106d947e594ced81fa9b`
have identical pressure tree `b3b0bf4fa6b70e7e09697d2fe2be233f566be7a7`.
I reproduced the archive and [driver](cluster/top.sh) SHA-256 prefixes
`26972255` and `9cfb602b` in the submission record. I also matched the
register hashes for 22 relevant statements and five files of pressure definitions.

I checked `rounds/R25/cluster_out/X337_top/` on `swarm` at `7d25dda`.
Job 33964664 timed out. The cached retry in `top_33974470.txt` completed
with exit 0. Lines 13–19 show the six guide targets, both changed modules
rebuilt and Lake success. Lines 13915–13924 give exactly `propext`,
`Classical.choice`, `Quot.sound` and the driver's pass marker for this revision.
I checked all eight `QS.<name>.proof` reports, including the two explicit
intermediate imports.

- `PressureP5Rigidity`, `DefiniteCircle`, `PressureRigidity`, `Rigidity`
- `Rigidity_witness`, `AngularRigidity_witness_resonant`,
  `AngularRigidity_witness_varying`, `ForceFreeProfile_witness`

The matching build and axiom evidence resolved the Lean checks. I did not
repeat the build locally or run a package audit or comparator.

## Independent import check

I traversed the project import headers from Git archives, counting each
root and following private imports too. I applied the actual [static.py](../../rounds/R25/X313_ending/static.py)
`skip` predicate to the historical tree at `934f03f` and to `87849a7`.
In both cases the 11 edges isolate exactly the 101 names in [price.txt](../X313/price.txt).
I then compared the actual closures at `87849a7` and `713cbdf` without
cutting edges. Both sets of changed names match [imports.txt](imports.txt).

| Proof roots | Before | Reviewed | Removed | Added | Historical 101 remaining |
|---|---:|---:|---:|---:|---:|
| 30 | 2,779 | 2,756 | 112 | 89 | 0 |
| 44 | 4,004 | 3,981 | 112 | 89 | 0 |
| 45 | 4,366 | 4,343 | 112 | 89 | 0 |
| 44 and 45 | 4,369 | 4,346 | 112 | 89 | 0 |
| Six guide targets | 4,395 | 4,372 | 112 | 89 | 0 |

Every row loses and gains the same modules. The additional 11 removals are
the proof and statement modules for 23, 25, 26 and 29 plus
`QS.Lib.ClockEndBalanceBounded`, `QS.Proofs.ClockCurveExclusionFilters`
and `QS.Proofs.ClockCurveExclusionLocalSix`. Shared helpers such as
`QuarticRigidityConstant` and `CubicFirstExclusionTaylor` remain in use.

## Simplifications and remaining work

- Neither assembly contains a dead branch for 29. `DefiniteCircle.of_physical_rows`
  still carries the geometry. Its only caller is now `of_companions`.
  The generic P6 premise could be removed by passing `PressureP5Rigidity`
  to `normalizedData`, doing the conversion there and making the geometry
  proof the body of `of_companions`. No modules would disappear.
- `PressureP5Rigidity.of_particularThroughTwo` is used by `of_companions`
  and could be private. Its split separates the early pairs from the cubic
  and fixed-curvature steps. All four cases feeding the speed tests are live.
- [rowsAt](../../lean-pressure/QS/Proofs/PressureP5Early.lean#L30) duplicates
  [P5.taylorRowsThrough](../../lean-pressure/QS/Proofs/CubicFirstExclusionTaylor.lean#L22).
  Share the P5 lemma in a light common module if consolidating these files.
  Importing the whole Taylor module into `PressureP5Early` would add 97
  project modules to that helper's closure, though none to the top closures.
- The separate 29′ witness belongs to X336. If retiring 29, update the
  [interface example](../../lean-pressure/QS/Tests/DefiniteCircleInterfaces.lean#L39)
  and [account of 30](../../lean-pressure/statements/DefiniteCircle.md), which
  still cite it. The guide counts and dependency diagram also predate the switch.
  ORCH retains the combined pre-merge check. No X337 proof work remains open.

Graph evidence for the targeted cached check

`Lean: QS.PressureP5Rigidity.proof, commit 713cbdfaf6242eceb662106d947e594ced81fa9b, check passed`

`Lean: QS.DefiniteCircle.proof, commit 713cbdfaf6242eceb662106d947e594ced81fa9b, check passed`
