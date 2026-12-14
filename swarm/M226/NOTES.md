STATUS 13:25 | now: DONE, result.md written | since last: check.sh PASS at 85aa33b; 16 proved except for open 12-15 (implication sorry-free) | next: none

# M226 notes

Target: `QS.RankOneCircle.proof` in `lean-pressure/QS/Proofs/RankOneCircle.lean`. Done modulo the open
frozen antecedents 12–15 (their `.proof` are `sorry` in other lanes). 08 is proved. See `result.md`.

Modules (all `lean-pressure/QS/Proofs/`)
- `OneCircleSimilar`: Frenet data of `η l = λ⁻¹ • σ • γ(λ l)`, σ = ±1, λ > 0: curvature `λk`, normal `σN`,
  binormal unchanged, torsion `σλτ`; closed curves, constant Frenet data and ranges transfer.
- `OneCircleAxis`: disk axis derivative `d.Xl (l,0)`, field on axis `B(γ l) = q(0) • γ' l`, units
  `original ∘ spatial = id`, `B (S⁻¹ y) = (ε b₀) • B_new y`.
- `OneCircleAssembly`: `physical_circle`: Covers + sign + constant normalized (κ₀, τ₀) → τ₀ = 0 and the full
  conclusion of 16 with κ = c.d κ₀, η = c.d⁻¹ • ε • γ(c.d ·), P = 2πg / c.d (08 part 1 applied to η).
- `OneCircleBranch`: rows → `ConstantOn univ` by 13 (V), 14 (L, e ≠ 0), 15.2 (L, e = 0).
- `OneCircleMain`: `circle_of_cover` (explicit), `rankOneCircle_of (12) (13) (14) (15) : RankOneCircle`.
- Test `QS/Tests/OneCircleWitness.lean`: unit controls (no antecedent: unit circle, radius 1), doubled
  controls (sign −1, F₀ = A₀ = 4) through `rankOneCircle_of` and through `RankOneCircle.proof`.

Axioms: `rankOneCircle_of`, `circle_of_cover`, `physical_circle`: propext, Classical.choice, Quot.sound only.

Check: the full `check.sh` needs `SW_TIMEOUT=3600` in a fresh worktree, and under the 4 GB cap
`QS.Lib.PressureQuarticStagePuL` was OOM-killed when built in parallel; building it alone first works.
