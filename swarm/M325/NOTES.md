STATUS 15:25 | now: writing the m = 1 Cauchy problem (Defs + CK existence) | since last: read brief, M313 result, IsoJoin defs | next: build existence, then the geometric reduction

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
