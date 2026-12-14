STATUS 04:58 | now: designing QS/Lib/SmoothFlow* library | since last: read brief, plan, M196 report | next: skeleton with named lemmas, then fill

## Plan (lane M198)

Target: `QS.JointBoozer.flow_smooth` (`lean-pressure/QS/Proofs/JointBoozerFlow.lean`).

Route (all in `lean-pressure/QS/Lib/SmoothFlow*.lean`, namespace `QS.SmoothFlow`):
1. `IsFlow W Ω ψ a b N`: ψ(0,x)=x, ψ(τ,x) ∈ Ω, ∂τ ψ = W ∘ ψ for τ ∈ (a,b), x ∈ N.
2. Uniqueness on intervals for C¹ fields (compact images, Lipschitz on compact).
3. Local existence with continuity (Picard–Lindelöf via Mathlib's FunSpace, with the ball bound).
4. Variational equation: the x-derivative of a continuous flow is the solution M of
   M' = DW(ψ)M, M(0)=1 (Gronwall for approximate trajectories); joint C¹ by
   `hasStrictFDerivAt_uncurry_coprod`.
5. Local C^n for all n by induction, via the flow of (y, M) ↦ (W y, DW(y) ∘ M).
6. Stepping along a compact trajectory by real induction (sup argument): C^n flow on
   (-δ, T+δ) × N for each n; then the C^0 flow is C^n everywhere by uniqueness (time reversal for
   negative times), hence C^∞.

Note: the Write tool only works under the session's current directory; keep cwd at the worktree root.
