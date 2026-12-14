STATUS 14:05 | now: done, result.md written | since last: bracket_second_order proved (no sorry), check.sh PASS at 54708e3 | next: none
# M229 notes

Assignment: `QS.ZeroMoment.bracket_second_order` (09, `ZeroMomentPhysics`). **Proved**, axioms
`propext, Classical.choice, Quot.sound` only. `check.sh` PASS (exit 0) at 54708e3 in the 4 GB
scope, cores 4-7.

Route: M216's identity `[T,V] = T×∇ξ + ξ T×g + T×(Dρ·T) − DT(T×ρ)` (f = log|B|, g = ∇f,
ξ = Tf, ρ = D_T T − g = ∇p/|B|² − ξT), proved pointwise on U; ξ, ρ cubic by 06's estimates,
so every term is flat to second order on Γ.

Modules (all new, prefix `ZeroMomentBracket`; only `ZeroMomentPhysics` otherwise touched):
- `ZeroMomentBracketCross`: `crossBilin`, Leibniz rule `hasFDerivAt_cross`/`fderiv_cross_apply`,
  `inner_cross_cycle`, trace identity `inner_cross_trace`, `trace_eq_divergence`.
- `ZeroMomentBracketCubic`: `FlatTwo` (value and first derivative vanish) with sum, congr,
  bilinear, `•`, `×`, operator application and gradient rules; `cubic_scalar`, `cubic_vec`.
- `ZeroMomentBracketIdentity`: `logStrength`, `tangentLog` (ξ), `curvatureDefect` (ρ);
  `bracket_algebra`, `bracket_eq`, `divergence_fieldTangent`, `tangentLog_eq`,
  `curvatureDefect_eq`, `norm_curvatureDefect_le` (no Γ).
- `ZeroMomentBracketFlat`: `Setting.exists_cubic_bounds`, `tangentLog_flat`,
  `curvatureDefect_flat`, `bracket_flat`.

Pitfalls met: two heavy unrelated modules (`PressureQuarticStagePvL/PuL`) OOM'd when the first
check compiled them side by side in 4 GB; building them one at a time first fixes it. A name
clash (`differentiableAt_of_contDiffOn'` in `ZeroMomentJetTransport`) only shows in the axiom
step of the check, not in `lake build`.
