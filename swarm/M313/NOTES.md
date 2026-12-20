STATUS 14:25 | now: proving strength_deriv_join, then exists_collar | since last: merged origin/swarm (X320); exists_circularVacuumSolution PROVED from QS.CauchyKovalevskaya (potential route, no normalCoordinates); collar assembled (5821047): equilibrium, label, charts, QS, translation, unit strength proved | next: the two named lemmas in QS/Proofs/CircularVacuumJoin.lean; X318 circularVacuum

# M313 notes (`circularVacuumCollar`, whole proof)

## Since 13:58 (new plan, X320 merged)

- `QS.exists_circularVacuumSolution` (QS/Proofs/CircularVacuumExistence.lean) is PROVED from
  `QS.CauchyKovalevskaya` alone: potential `u` with `ρ²/2 = 9/4 + uₛ`, `z = uₜ`, equation
  `uₜₜ = -uₛₛ/(2(9/4+uₛ))`, data `g = 2 sin θ + sin 2θ / 8`, `h = sin θ`. No flux-coordinate
  recovery from ψ is needed, and `QS.CK.normalCoordinates` is not used.
- Modules: CircularVacuumMap (G, dG, dual covectors H, E, A), CircularVacuumField (collar,
  preimage, label, field, IFT local inverse, curl/div, IsEquilibrium, IsRegularLabel),
  CircularVacuumJoin (join facts, the two open lemmas), CircularVacuumCollar (assembly).
- Open (named, `sorry`): `exists_collar` (thin collar: |∂θY|>0 and injectivity mod 2π for small
  |t|, compactness) and `strength_deriv_join` (d|B|² = -2/ρ d lab on t = 0).

## Internal interface

- Definition: `QS.IsCircularVacuumSolution δ Y` in `lean-pressure/QS/Defs/CircularVacuum.lean`
  (register row `draft M313`). `Y : ℝ × ℝ → ℝ × ℝ`, `(t, θ) ↦ (ρ, z)`, on the strip `|t| < δ`:
  smooth (`ContDiffOn ℝ ∞`), `2π`-periodic in `θ`, `ρ > 0`, `Y (0, θ) = (2 + cos θ, sin θ)`,
  and `∂ₜY = ρ⁻¹ (∂_θ z, -∂_θ ρ)` (written with `fderiv ℝ Y (t, θ) (1,0)` and `(0,1)`).
- `QS.exists_circularVacuumSolution` in `QS/Proofs/CircularVacuumExistence.lean` (now `sorry`).
  Since the INBOX of 13:30, M313 proves it by applying M312's general Cauchy–Kovalevskaya theorem
  (first-order analytic system, periodic tangential variable) to `F(ρ, z, ρ', z') = (z'/ρ, -ρ'/ρ)`.
- `QS.circularVacuumCollar_of_solution` in `QS/Proofs/CircularVacuumCollar.lean`; the private
  `circularVacuumCollar` is the composition of the two.

Why this form: it is the vacuum GS Cauchy problem (ψ_ρρ − ψ_ρ/ρ + ψ_zz = 0, ψ = 0, ∂ₙψ = ρ on the
circle) written in flux coordinates (the inverse map), a first-order analytic system in
Cauchy–Kovalevskaya normal form. It gives the geometric part Boozer angles directly: θ with
`B = ∇θ` (circulation 2π), so no ODE flow or period function is needed.

## Construction

- `G (t, θ, φ) = (ρ cos φ, ρ sin φ, z)` with `(ρ, z) = Y (t, θ)`; `X t (θ, φ) = G (t, θ, φ)`;
  `Z = cross north`, `Φ = rotatePoint 0 north`, `o = 0`, `e = north`, `(M, N) = (1, 0)`
  (so `k = (N, M) = (0, 1)`, the azimuth).
- Columns: `c_t = frame φ ρ_t 0 z_t`, `c_θ = frame φ ρ_θ 0 z_θ`, `c_φ = frame φ 0 ρ 0`, pairwise
  orthogonal; `|c_θ| = ρ |c_t|`.
- Field `B ∘ G = H := c_θ / |c_θ|²`; label `s ∘ G = t`, both via a global choice of preimage, smooth
  by the local inverse (IFT).
- curl B = 0 from `⟪H w, DG w b⟫ = b.θ` (a constant 1-form) and symmetry of D²G.
- div B = 0 from `⟪H, DG b × DG c⟫ = ω(b, c)` constant (the flux 2-form) and symmetry of D²G.
- Quasisymmetry on each leaf with (M, N) = (1, 0): `|B| = 1/|∂_θY|` depends on θ only.
- `|B| = 1` at t = 0; `r = ∂ₜ(|B|²∘G)` at t = 0 is `2/ρ`, nonconstant.
- Thin collar injectivity of G (mod periods) for small |t|: compactness argument.
