STATUS 05:09 | now: done, result.md written | since last: isVariation_fderiv, flow_box, check.sh PASS (03e543d) | next: none (lane complete)

## State (lane M198)

Target `QS.JointBoozer.flow_smooth` (`lean-pressure/QS/Proofs/JointBoozerFlow.lean`) is proved:
`:= QS.SmoothFlow.flow_smooth hΩ hW hT hγ h0`. `check.sh` passes (commit de7b7c5); the status table
shows `QS.JointBoozerAtlas.proof` and `QS.JointBoozerAtlas_witness.proof` as **proved**.
`#print axioms QS.SmoothFlow.flow_smooth`: propext, Classical.choice, Quot.sound.

Library (`lean-pressure/QS/Lib/`, namespace `QS.SmoothFlow`):
1. `SmoothFlowBasic`: `IsFlow W Ω ψ a b N`; uniqueness `eqOn_Icc_of_ode`, `eqOn_Ioo_of_ode`,
   `IsFlow.eqOn`; local existence with continuity `exists_local_flow` (Picard–Lindelöf through
   Mathlib's `FunSpace`, with the ball bound); time reversal `IsFlow.neg_time`.
2. `SmoothFlowDeriv`: `IsVariation`; `hasFDerivAt_flow_snd` (Grönwall for approximate
   trajectories + uniform Taylor bound); joint derivative `hasFDerivAt_flow`
   (`hasStrictFDerivAt_uncurry_coprod`).
3. `SmoothFlowLocal`: `varField`, `exists_local_flow_contDiff n` (induction on n through the
   variational field on `E × (E →L[ℝ] E)`).
4. `SmoothFlowGlobal`: `step_flow`, `exists_flow_along n` (sup argument), `contDiffOn_of_isFlow n`,
   `flow_smooth`.
5. `SmoothFlowProps`: `contDiffOn_infty_of_isFlow`, `IsFlow.add_time`, `IsFlow.first_integral`.
6. `SmoothFlowVariation`: `isVariation_fderiv` (the derivative of a flow solves the variational eq.).
7. `SmoothFlowBox`: `fderiv_flow_zero`, `flow_box` (orbit-section map, strict derivative at 0).
Report: `swarm/M198/result.md`.
Tests: `QS/Tests/SmoothFlowTests.lean` (exp on ℝ, rotation over [0, 2π], x⁻¹ on (0, ∞)).

Note: the Write tool only works under the session's current directory; keep cwd at the worktree root.
