module

public import QS.Defs.Space
public import Mathlib.Analysis.Calculus.Gradient.Basic

/-! The scalar functions of a vector field `B` on `E3` that the proof of (N) is written in: `F = |B|²`,
`G = B(F)`, `H = B(G)` and `W = det(∇F, ∇G, B)`, where `B(f) = B · ∇f` is the derivative of a function along `B`.
Source: `swarm/M156/composition.tex` §0 (the line after (eq:pair)); `statements/N_proof_nodes.md` §1. -/

@[expose] public section

namespace QS

noncomputable section

/-- The derivative `B(f) = B · ∇f` of a function `f` along the vector field `B`, at the point `x`: the derivative
of `f` at `x` in the direction `B x`. -/
def fieldDeriv (B : E3 → E3) (f : E3 → ℝ) (x : E3) : ℝ := fderiv ℝ f x (B x)

/-- `F = |B|²`, the square of the Euclidean norm of `B`. -/
def fieldF (B : E3 → E3) (x : E3) : ℝ := ‖B x‖ ^ 2

/-- `G = B(F)`, the derivative of `F = |B|²` along `B`. -/
def fieldG (B : E3 → E3) : E3 → ℝ := fieldDeriv B (fieldF B)

/-- `H = B(G)`, the derivative of `G = B(F)` along `B`. -/
def fieldH (B : E3 → E3) : E3 → ℝ := fieldDeriv B (fieldG B)

/-- `W = det(∇F, ∇G, B) = (∇F × ∇G) · B`, the determinant of the matrix with columns `∇F`, `∇G`, `B`. -/
def fieldW (B : E3 → E3) (x : E3) : ℝ :=
  inner ℝ (cross (gradient (fieldF B) x) (gradient (fieldG B) x)) (B x)

end

end QS
