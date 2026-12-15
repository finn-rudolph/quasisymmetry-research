STATUS 19:16 | now: proving jet_comp (jets of f∘H, the analytic input of both source links) | since last: check.sh PASS on a8d265e; jet calculus, shear, potential; jet_normalized and jet_force proved from jet_comp | next: jet_comp, then final check.sh and result.md

# M253 notes

Target: `QS.RankDisk.reconstructed` in `lean-pressure/QS/Lib/RankDiskPhysical.lean`.

## Plan (route)

Split into
1. pure polynomial algebra (no analysis): one degree of the recurrence, compared with any polynomial
   triple `Û` that agrees with the current shape below degree `m` (tangent, normal, binormal pivots,
   and the curl column for the V selection);
2. the induction over `m = 2, 3, 4` (and over the source degrees for `q`, `Λ`), using
3. physical links: the jets of the actual functions satisfy the pivots (named open lemmas, exact
   statements), proved as far as time allows.

## State (18:55)

- `QS/Lib/RankDiskReconstructStep.lean`: four pivots of one degree (tangent_step, norm_step,
  area_step, curl_step), generic, no smoothness (D compared coefficientwise).
- `QS/Lib/RankDiskReconstructInduction.lean`: `shape_close` (shape m ≡ W through degree m for any W
  with `ShapePivots`), `longitudinal_close` (sources ≡ Q, Λ for any with `SourcePivots`); the V
  selection via curl column 1 on the trial shape (`selectFree_eq_of_curl`).
- `QS/Lib/RankDiskReconstructJet.lean`: `jetPoly`, `cf_jetPoly`, `matches_of_highOrder`.
- `QS/Lib/RankDiskReconstructLinks.lean`: actual jets, six open links (`jet_normalized`, `jet_force`,
  `jet_tangent`, `jet_norm`, `jet_area`, `jet_curl`), proved base data, `reconstructed_of_links`,
  `rows_of_links`.
- `RankDiskPhysical.reconstructed := reconstructed_of_links hd hdiag` (branch hypothesis unused).

## State (19:16)

- `RankDiskReconstructCalculus`: Leibniz (`jet_mul`), `jet_du`, `jet_dv`, `jetPoly_mul`.
- `RankDiskReconstructShear`: `jet_shear` (jets of `G(x, z - s x)` = substituted Taylor polynomial).
- `RankDiskReconstructPotential`: `jet_potential` (jets of `H ∘ unshear` through 5 = potential; uses
  `hdiag`, `H_zero`, `critical`).
- `RankDiskReconstructSource`: jets of constants/coordinates/sums/Euler field; `jet_normalized` from
  `jet_comp` (open: jets of `f ∘ H` for `f` smooth on `[0, δ)`).
- `RankDiskReconstructForce`: `jet_force` from `jet_comp` (slopes `p'`, `a'`) and the jets of
  `1/(1+x)²` (= `invF`).
- Open now: `jet_comp`, `jet_tangent`, `jet_norm`, `jet_area`, `jet_curl` (plus the unchanged
  `exists_gauged_disk`, `rows`).
