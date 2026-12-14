STATUS 20:32 | now: frenet_moment reduced to two pointwise jet identities jet_energy (Vλ = 4E'), jet_moment (VE = S' where E' ≡ 0) | since last: constants proved from them via [T,V]=0 + periodicity | next: symbolic check of the two jet identities, then check.sh

# M252 notes

## Plan (route)

`frenet_moment` (32's only open lemma) splits into
1. orbit data: the closed unit-speed field line `γ(u) = Φ(μu)x₀` (as in M240's `closure_of_moment`), and the
   scalars `w = k²`, `x`, `y = τ - λ/2` along it; `w' = 2wx`.
2. zero integral `∫₀^P y/w = 0` (S6 692–698): variational equation of `Φ`, `α = ⟨Z, κ⟩` constant,
   `ζ = ⟨Z, T × κ⟩` with `(ζ/w)' = -2αy/w`, return derivative identity.
3. two constants `E' = 0`, `S' = 0` along every orbit (S6 700–705): jet identities `Vλ = 4E'`, `VE = S'`
   (where `E' = 0`), `[T,V] = 0`, constancy along closed orbits and periodicity.
4. endgame on the circle (S6 706–712): `PeriodicMoment.stationary_S_moving` (axiom-clean, companion 10's
   module) + integrate `x'` over a period.

Module plan: move `frenet_moment` out of `ResonantBandFrenet` into a new `ResonantBandMoment` after
`ResonantBandClosure` (current identities); move `frenet_scalars_eq_zero`, `frameHyp_band` after it.

## Done (axiom-clean: propext, Classical.choice, Quot.sound)

- `ResonantBandEndgame.endgame_of_moments`: scalar endgame via `PeriodicMoment.stationary_S_moving`.
- `ResonantBandScalars`: fields `curvSq`, `driftY`, `energyF`, `momentF`; smoothness; `FrenetHyp.orbit_rigid`.
- `ResonantBandOrbit`: closed field line `γ(u) = Φ(μu)x₀`.
- `ResonantBandRates`: pointwise `α' = 0`, `ζ' = (λ-2τ)α + 2xζ`.
- `ResonantBandReturn.zero_integral`: `∫₀^P y/k² = 0`.
- `ResonantBandCommute`: `[T,V] = 0` (`fderiv_V_T`), `T(Vg) = 0` when `Tg ≡ 0` (`along_V_along`),
  `orbit_eq_zero` (periodicity).
- `ResonantBandConstants.energy_const`, `moment_const`: proved from the two jet identities.
- `ResonantBandMoment.frenet_moment`: proved except for `jet_energy`, `jet_moment`
  (`ResonantBandJets`, open, pure local calculus).
