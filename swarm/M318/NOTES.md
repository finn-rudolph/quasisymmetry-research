STATUS 14:26 | now: choosing between zero_tests (needs 34's Join without leaves) and Prop B core | since last: B4.4b assembled, central orbit proved, Prop B reduced to A4's reference, origin/swarm (A4 proved) merged | next: zero_tests feasibility, then Prop B core decomposition

# M318 notes

## State (all builds from cache, `swarm/sw lean-pressure M318 lake build QS.Proofs.IsodynamicZeroPairingJoin QS.Proofs.IsodynamicJoinFixedModes`)

* `QS.IsodynamicZeroPairingJoin.proof` (B4.4b): proved except `QS.IsoZeroJoin.zero_tests`
  (`QS/Proofs/IsodynamicZeroJoinTests.lean`). A4 is proved (M316, merged at c0576e8).
* `QS.IsodynamicJoinFixedModes.proof` (Prop B): proved except `QS.IsoFixedModes.core`
  (`QS/Proofs/IsodynamicFixedModesCore.lean`), which is M181 §4 for A4's reference.
* Sorry-free helpers: `IsoZeroJoin.mean_mode`, `fixed_mode`, `high_modes`, `collar_of_open`,
  `central_orbit`, `eventually_subset`, `mem_of_level`, `inputs`, `uniform`, `tests_iff`;
  `IsoFixedModes.profile_eq_near`, `collar_profile`, `modeSize_eq`.

## Files

* `QS/Proofs/IsodynamicZeroJoinModes.lean`: A4 inputs -> 34's `Meridian.Inputs`; slab shrinking
  from `reach`; fixed modes (34's `Family`) and high modes (34's `Uniform`) at zero pairing.
* `QS/Proofs/IsodynamicZeroJoinMean.lean`: zero mode (copy of 34's orbit comparison on `Core`).
* `QS/Proofs/IsodynamicCentralOrbit.lean`: central orbit from the joint chart, any pairing.
* `QS/Proofs/IsodynamicZeroJoinTests.lean`: named open `zero_tests`.
* `QS/Proofs/IsodynamicZeroPairingJoin.lean`: assembly (copy of 34's `collar_of_open`).
* `QS/Proofs/IsodynamicFixedModesCore.lean`: named open `core`.
* `QS/Proofs/IsodynamicJoinFixedModes.lean`: profile independence + assembly.

## Decisions

* 34's files are not edited (M316/M317 work near them). `ZeroJoinSetting` is avoided by using
  the generic `Family`/`Uniform`/`Inputs` and copying the two short setting-bound proofs.
* `zero_tests` needs 34's `Meridian.High.Join` without `setting.leaves` (M287 §1.2 `Join₀`),
  which M317 is expected to introduce; then M287 §5 Z1-Z6 (200-300 lines).
