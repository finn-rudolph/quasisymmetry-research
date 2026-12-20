STATUS 14:52 | now: compiling the isodynamic slow test (M287 §5 Z1–Z6, `Join.obs_visible_iso`, new file IsodynamicZeroJoinSlow.lean) | since last: 34's `Meridian.High.Join` re-based on M316's JoinSetting + orbit field (leaves only for 34's slow test), so J, Δ, quad hold verbatim on the isodynamic join; build of all 43 modules downstream of the re-base running | next: fix Slow until it builds, check axioms, then Prop B `core` or the write-up

# M318 notes

## State (all builds from cache, `swarm/sw lean-pressure M318 lake build QS.Proofs.IsodynamicZeroPairingJoin QS.Proofs.IsodynamicJoinFixedModes`)

* `QS.IsodynamicZeroPairingJoin.proof` (B4.4b): proved except `QS.IsoZeroJoin.obs_visible_iso`
  (34's slow test on a join of constant strength) — being replaced by the proof
  `QS.Meridian.High.Join.obs_visible_iso` in `IsodynamicZeroJoinSlow.lean` (not yet compiled).
  A4 is proved (M316, merged at c0576e8).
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
* The background build of the 43 downstream modules was started before the Slow file existed.
