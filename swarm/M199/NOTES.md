STATUS 05:33 | now: done, QS.ForceFreeProfile_witness proved, check PASS at 2adc567 | since last: all six ForceFreeExample modules and the proof | next: none

# M199 notes

Target `QS.ForceFreeProfile_witness`: **proved**, no `sorry`, axioms `propext, Classical.choice, Quot.sound`.
See [result.md](result.md) for the realization, the route and the files; [check.txt](check.txt) for the check.

## Realization (the English one, scaled by 1/4)

- `q = x0² + x1²`, `s = (q-1)² + 4(2-q) z²`, `U = {q < 2, s < 1/4}`, `Γ = FillingExample.Γ` (unit circle),
  `I = FillingExample.I = (0, 1/4)`, `p = 0`.
- `F = √(1 - 2s)`, `B = (1/4)∇s × ∇φ + F ∇φ`:
  `B = (-2(2-q) z x0/q - F x1/q, -2(2-q) z x1/q + F x0/q, q - 1 - 2z²)`; `B = e_φ` on Γ.
- `μ = -4/F`; `curl B = μ B` on U.
- Meridian of `s = r²`: `ρ = √(1 + r cos α)` (M192's `rho`), `σ = √(1 - r cos α)`, `ζ = -r sin α/(2σ)`.
- Meridian identity: `s_R ζ' - s_z ρ' = -D/(8ρσ)`, `D = |∇s|²`.
- Rows: `b_α = -D/(32ρ²σ)`, `c_α = -F/(8ρ²σ)`; `(φ)` row `(F, -1/4)`.
- Weight `w = (D + 16F²)/(ρ²σ)`, `A = reparam w`, `g = (βθ - ∫₀^{Aθ} b_α)/F`.
- Solid chart `(a, ξ, η) ↦ frame a √(1+ξ/2) 0 (η/(4√(1-ξ/2)))`, `s ∘ F = (ξ²+η²)/4`.
