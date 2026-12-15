# X195 · Velocity jet of the rank-one disk

No GAP. No frozen changes requested or made.

## Result

**Proved** [`QS.RankDisk.jet_velocity`](../../lean-pressure/QS/Lib/RankDiskReconstructVelocity.lean#L62)
at Lean commit `e6f3033febe2690fdf5b5c134b682fbd07fe2435`. On any strength disk with
`BoozerDisk.jet d.H 1 1 = 0`, the jets of all three physical components through degree four
agree with `d.data.velocity (actualShape d)`. This needs no choice of V or L and no free
coefficient or pivot assumption. No named lemma is left open in this assignment.

## Coordinate and frame checks

I followed [X157](../X157/disk.md#L61) and the [M253 review](../M253/REVIEW.md#new-open-lemma).
The original chart uses \((l,x,y)\) and the moving one uses \((l,x,z)\) with \(y=z-s(l)x\).
In both orientations the longitudinal derivative holds \(x,z\) fixed. The two moving
transverse derivatives hold \(l,z\) and \(l,x\) fixed, respectively. Thus
\(\widetilde H_x=H_x-sH_y\) and \(\widetilde H_z=H_y\), with original quantities evaluated
at the unsheared point. For a straight line in the moving chart with velocity
\((q,-\widetilde H_z,\widetilde H_x+qs'x)\), the inverse shear gives
\(\dot y=\widetilde H_x+qs'x-qs'x+s\widetilde H_z=H_x\) at time zero.
This proves the needed chain rule without constructing a flow.

[RankVelocityFrame](../../lean-pressure/QS/Lib/RankVelocityFrame.lean#L131) differentiates
the three scalar projections of the displacement along this line. This replaces the
vector expansion in the review by the product and quotient rules and M244's Frenet formulas.
Writing \(K=k^2\) and \(L_0=k'/k\), the correction to transport is
\(q(-L_0n-K\tau v+Kw,\ L_0v+\tau n/K,\ 1-n)\). The tangent term of \((N/k)'\)
is \(-T\), now corrected in the comment. The frozen formula already had the right factor.
The definitions of `movingField`, `fieldN`, `fieldL`, and `fieldT` moved unchanged into
this publicly imported module.

[RankVelocityJet](../../lean-pressure/QS/Lib/RankVelocityJet.lean#L91) proves
`Longitudinal.hasDerivAt_jet` and `jetPoly_D` for all degrees and any jointly smooth
scalar on an open set containing the line of centers. Each induction step shifts a
coefficient using `jet_du` or `jet_dv` and swaps two constant directions by symmetry of
the second derivative. This works even when the slice domains vary with longitude.

[RankVelocityExpansion](../../lean-pressure/QS/Lib/RankVelocityExpansion.lean#L139) uses
M253's `longitudinal_close` with `normalized_of_pairing`, `jet_pairing` and `force_of_comp`,
and uses `jet_potential`. The source comparisons are upstream of the shape induction.
The mixed quadratic gauge enters through the potential comparison. For the actual shape
and potential, the transverse derivatives use degree five to produce degree four.
The longitude derivative preserves degree. The speed is needed through degree four.

## Verification and scope of statement 12

`swarm/sw lean-pressure X195 check.sh` passed with exit 0 on the clean Lean commit above.
All 136 frozen hashes matched. There were zero forbidden hits, the build including tests
passed and the audit covered 15,364 declarations. All 91 declarations in the four affected
modules are free of `sorryAx`. No comparator was run.

I checked `#print axioms` separately for `jetPoly_D`, `jet_velocity`, `shapePivots_of_links`,
`reconstructed_of_links`, **`reconstructed`**, and `rows_of_links`. Each depends only on
`propext`, `Classical.choice` and `Quot.sound`. The reconstruction is complete in both
orientations. The comments describing open physical links in `RankDiskPhysical` and
`RankDiskReconstructLinks` are now stale. Those files were outside the assignment.

`QS.RankOneDisk.proof` remains open. The audit lists exactly two named dependencies,
both left in [RankDiskPhysical](../../lean-pressure/QS/Lib/RankDiskPhysical.lean) for
their assigned lanes.

- `exists_gauged_disk` must construct a scale and covering strength disk in diagonal
  gauge with the V or L profile from the filling, core and signature. It supplies the
  disk and hypotheses for `hasRows_of_isStrengthDisk`.
- `rows` must give `d.data.row m i l = 0` for every longitude, \(2\le m\le4\) and \(i<m\).
  It supplies the rows and binormal time law in `reconstruction`. The existing
  [`rows_of_links hd hdiag`](../../lean-pressure/QS/Lib/RankDiskReconstructLinks.lean#L187)
  now proves this without the branch argument. The separate placeholder is still present.

The separate witness was left untouched. The vacuum package was not changed.
