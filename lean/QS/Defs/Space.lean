module

public import Mathlib.Analysis.Calculus.FDeriv.Basic
public import Mathlib.Analysis.InnerProductSpace.PiL2
public import Mathlib.LinearAlgebra.CrossProduct

/-! Euclidean three-space and the vector calculus of (N): the cross product, the partial derivatives of a vector
field, its curl and its divergence. Source: `lean/statements/N.md`, Definitions; `lean/README.md`, Conventions.
The Lie bracket of vector fields is Mathlib's `VectorField.lieBracket`. -/

@[expose] public section

namespace QS

/-- Euclidean three-space `ℝ³`: the triples `x = (x 0, x 1, x 2)` of real numbers with the Euclidean norm and
inner product. -/
abbrev E3 : Type := EuclideanSpace ℝ (Fin 3)

noncomputable section

/-- The cross product `v × w = (v₁w₂ - v₂w₁, v₂w₀ - v₀w₂, v₀w₁ - v₁w₀)` on `E3` (indices 0, 1, 2): Mathlib's
`crossProduct` on `Fin 3 → ℝ`. -/
def cross (v w : E3) : E3 := WithLp.toLp 2 (crossProduct (WithLp.ofLp v) (WithLp.ofLp w))

/-- The partial derivative `∂ⱼFᵢ(x)` of a vector field `F`: the `i`-th component of the derivative of `F` at `x`
in the direction of the `j`-th standard basis vector. -/
def partialDeriv (F : E3 → E3) (x : E3) (j i : Fin 3) : ℝ := fderiv ℝ F x (EuclideanSpace.single j 1) i

/-- The curl `(∂₁F₂ - ∂₂F₁, ∂₂F₀ - ∂₀F₂, ∂₀F₁ - ∂₁F₀)` of a vector field `F` at `x`. -/
def curl (F : E3 → E3) (x : E3) : E3 :=
  !₂[partialDeriv F x 1 2 - partialDeriv F x 2 1,
    partialDeriv F x 2 0 - partialDeriv F x 0 2,
    partialDeriv F x 0 1 - partialDeriv F x 1 0]

/-- The divergence `∂₀F₀ + ∂₁F₁ + ∂₂F₂` of a vector field `F` at `x`. -/
def divergence (F : E3 → E3) (x : E3) : ℝ := ∑ i : Fin 3, partialDeriv F x i i

end

end QS
