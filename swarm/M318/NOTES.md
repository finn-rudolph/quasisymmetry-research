STATUS 16:37 | now: done, result.md written | since last: B4.4b PROVED (standard axioms); origin/swarm merged (79f74c7); small proof QS.FiniteOrderFrontier.proof assembled from B4.4a/b/c (96e71ca; sorryAx inherited via B4.4c only); Prop B open only in IsoFixedModes.core | next: none (lane ends)

# M318 notes

## State (all builds from cache, `swarm/sw lean-pressure M318 lake build QS.Proofs.IsodynamicZeroPairingJoin QS.Proofs.IsodynamicJoinFixedModes`)

* `QS.IsodynamicZeroPairingJoin.proof` (B4.4b): **proved**, standard axioms (commit 9004fec). The slow
  test is `QS.Meridian.High.Join.obs_visible_iso` (`IsodynamicZeroJoinSlow.lean`). A4 is proved (M316,
  merged at c0576e8).
* `QS.IsodynamicJoinFixedModes.proof` (Prop B): proved except `QS.IsoFixedModes.core`
  (`QS/Proofs/IsodynamicFixedModesCore.lean`), which is M181 §4 for A4's reference.
* Sorry-free helpers: `IsoZeroJoin.mean_mode`, `fixed_mode`, `high_modes`, `collar_of_open`,
  `central_orbit`, `eventually_subset`, `mem_of_level`, `inputs`, `uniform`, `tests_iff`,
  `isoJoin`; `IsoFixedModes.profile_eq_near`, `collar_profile`, `modeSize_eq`.
* 34 intact after the re-base: `QS.ZeroPairingJoin.proof`, `QS.zeroJoin_high_modes`,
  `Join.J_visible`, `Join.quad_visible`, `lines_return_of_orbit` on the standard axioms.

## Files

* `QS/Proofs/IsodynamicZeroJoinModes.lean`: A4 inputs -> 34's `Meridian.Inputs`; slab shrinking
  from `reach`; fixed modes (34's `Family`) and high modes (34's `Uniform`) at zero pairing.
* `QS/Proofs/IsodynamicZeroJoinMean.lean`: zero mode (copy of 34's orbit comparison on `Core`).
* `QS/Proofs/IsodynamicCentralOrbit.lean`: central orbit from the joint chart, any pairing.
* `QS/Proofs/IsodynamicZeroJoinTests.lean`: `isoJoin` (34's Join for the isodynamic data at
  zero pairing) and `zero_tests`.
* `QS/Proofs/IsodynamicZeroJoinSlow.lean`: Z1–Z6 in 34's tangential field.
* `QS/Proofs/IsodynamicZeroPairingJoin.lean`: assembly (copy of 34's `collar_of_open`).
* `QS/Proofs/IsodynamicFixedModesCore.lean`: named open `core`.
* `QS/Proofs/IsodynamicJoinFixedModes.lean`: profile independence + assembly.
* `QS/Proofs/FiniteOrderFrontier.lean`: B4.4 = `FiniteOrderFrontier_of` applied to B4.4a/b/c (inbox 15:20).
* 34 re-base (commit a426269): `ZeroJoinHighJoin` (setting := JoinSetting, new field `orbit`),
  `ZeroJoinHighPath` (`lines_return_of_orbit`), `ZeroJoinHighCurve/Max/Second/Geometry`
  (`varying`, `varies`, `Inflection.impossible`, `View.exclude`, `Point.second`,
  `Join.obs_visible`, `Join.tests` take `hl : HasAngularLeaves …`), `ZeroJoinHigh` (passes
  `h.leaves`).

## Decisions

* 34's `Meridian.High.Join` re-based minimally (M280 §5): the leaves hypothesis is needed only
  by 34's slow test; everything else needs the central orbit, now a field.
* Z1–Z5 done in 34's tangential field rather than with M287's `XΛ` and pressure constants:
  `g = 0` gives `T k - t k = d b k` from `F₁ 0 = d`; max/min of `k/ρ` give `d = 0`; `num_of_T`
  gives `k = c₀ ρ`. Z6 as M287 (monotone `w = Tρ + c₀ρ̄ζ`), ending with `Trace.propagate`.
* The first downstream build (all roots, 2 threads) stopped at its 3500 s limit: two uncached Data
  modules (`QS.Data.TransverseInvDegreeFour`, `TransverseInvMid`) were killed for memory (137) in the
  4 GB share; no Lean error. Unbuilt since the re-base: AngularRigidity, ForceFreeProfile,
  PressureRigidity, PropagateRotation, Tests.PropagateInterfaces. None of them (nor any module outside
  ZeroJoinHigh* and mine) mentions the changed `Meridian.High.Join` API.
* 16:28: the second root build (1 thread) stalled at the 4 GB cap on `QS.Data.TransverseInvMid`
  (uncached, unrelated); it could not be stopped from the sandbox, so the requested FiniteOrderFrontier
  build was started beside it and displaced it (OOM kill of TransverseInvMid). See result.md, Checks.
