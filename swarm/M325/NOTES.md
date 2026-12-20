STATUS 16:16 | now: end checks and result.md | since last: Boozer charts and reparametrization lemma proved (commits 59146b7, 3bf8512), origin/swarm merged (f0ed024); circularVacuum_one rests only on the inherited QS.CK.quasilinearLocal (M324) | next: result.md, commit, sync

# M325 notes (`IsoJoin.circularVacuum_one`, pairing one)

## Plan (decided 15:20)

- Meridian circle `(3 + cos σ, sin σ)` (centre 3, radius 1, so ρ ∈ [2, 4], ρ > 1), parametrized
  by its own angle σ, *not* by the poloidal potential. The hodograph equation then carries an
  explicit coefficient: `∂ₜY = a(σ) ρ⁻¹ (∂_σz, -∂_σρ)` with `a = ρ₀/√(ρ₀² - 1)`, `ρ₀ = 3 + cos σ`.
  The poloidal field is `B_pol = -a(σ)⁻¹ ∂_σY/|∂_σY|²` (gradient of the potential `f(σ)` with
  `f' = 1/a`), the toroidal part `e_φ/ρ`, the label `s = t`. On the circle `|∂_σY| = 1`, so
  `|B|² = 1/a² + 1/ρ² = 1`. No ODE for the curve parametrization is needed.
- Cauchy data via the potential `p`: `ρ = exp(-pₜ)`, `z = a pₛ + sin σ`. Then the hodograph
  system is `pₜₛ = pₛₜ` and `pₜₜ = -exp(2pₜ) a (a' pₛ + a pₛₛ + cos σ)`, with data `p(0,·) = 0`,
  `pₜ(0,·) = -log(3 + cos σ)`. Analytic and periodic: `QS.CauchyKovalevskaya` applies as is.
- Geometric part: the chart `G(t, σ, φ)` is NOT a joint chart for m = 1 (the c-form coefficient
  `|∂_σY|²/(f'ρ²)` varies on each leaf). The Boozer chart needs the leafwise reparametrization
  `ϑ ∝ ∫ (f' + |∂_σY|²/(f'ρ²)) dσ` (normalize b − c, as in statements/IsodynamicZeroPairingJoin.md)
  and the twist `ζ = φ - (f(σ) - c ϑ)`, smooth in t. This is the main formalization cost.

## State at 15:47

- `QS.exists_pairingOneSolution` (QS/Proofs/CircularVacuumOneExistence.lean): proved from
  `QS.CauchyKovalevskaya` (inherited sorry `QS.CK.quasilinearLocal` only).
- QS/Proofs/CircularVacuumOne{Coef,Map,Field,Join,IsoJoin}.lean: adapted from M313's files. Field
  `H1 = -H + A`, label, equilibrium, regular label, collar, unit strength on the join, `rJ`,
  `rJ 0 ≠ rJ π`, rotation action, assembly. All proved.
- `QS.IsoJoin.circularVacuum_one` now lives in QS/Proofs/CircularVacuumOneIsoJoin.lean, proved
  from `QS.CircularVacuumOne.exists_boozerFamily` (named sorry, the Boozer charts).

## State at 16:16

- `QS/Proofs/CircularVacuumOneBoozer.lean`: forms `b = -a⁻¹ dθ + dφ`, `c = κ dθ + dφ` in the
  flux chart (`boozer_b`, `boozer_c`), the Boozer chart `chartB` of a leaf (joint chart,
  rotation orbit), and `exists_boozerFamily`, from `exists_reparam`.
- `QS/Proofs/CircularVacuumOneReparam.lean` (`Reparam.exists_inverse`): parametric primitive
  `θ ∫₀¹ w(t, θ s) ds` (`ContDiffOn.parametric_intervalIntegral`), normalized, leafwise inverse
  by `Function.invFun`, smoothness by the inverse function theorem for `(t, θ) ↦ (t, nprim)`,
  derivative by `HasDerivAt.of_local_left_inverse`. No sorry.
- `#print axioms QS.IsoJoin.circularVacuum_one`: propext, sorryAx, Classical.choice, Quot.sound;
  the only `sorry` in the import closure is `QS.CK.quasilinearLocal` (M324's statement), by the
  build log of all five Isodynamic*_witness modules after merging origin/swarm.
- No analytic-ODE lemma was written (M327's request): the route uses `QS.CauchyKovalevskaya`
  directly and needs no ODE.

