STATUS 19:57 | now: frenet_moment proved from two named lemmas energy_const, moment_const (S6 700–705) | since last: endgame, orbit, zero integral proved (axiom-clean) | next: split the two constants into jet identities + periodicity, [T,V]=0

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
- `ResonantBandMoment.frenet_moment`: from the above + `energy_const`, `moment_const` (open, in
  `ResonantBandConstants`).
