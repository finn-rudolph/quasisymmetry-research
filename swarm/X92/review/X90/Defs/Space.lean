module

public import Mathlib.Analysis.Calculus.FDeriv.Basic
public import Mathlib.Analysis.InnerProductSpace.PiL2
public import Mathlib.LinearAlgebra.CrossProduct

@[expose] public section

namespace QS.X90

/-- Real Euclidean three-space with its usual inner product. -/
abbrev E3 := EuclideanSpace ℝ (Fin 3)

/-- The cross product in the standard positively oriented orthonormal basis of `E3`. -/
def cross (v w : E3) : E3 :=
  WithLp.toLp 2 (crossProduct (WithLp.ofLp v) (WithLp.ofLp w))

/-- Curl of a field in the standard Cartesian coordinates, evaluated at `p`. -/
noncomputable def curl (V : E3 → E3) (p : E3) : E3 :=
  let d := fun i : Fin 3 => fderiv ℝ V p (EuclideanSpace.single i 1)
  !₂[d 1 2 - d 2 1, d 2 0 - d 0 2, d 0 1 - d 1 0]

/-- Divergence is the trace of the derivative in the standard Cartesian coordinates. -/
noncomputable def div (V : E3 → E3) (p : E3) : ℝ :=
  ∑ i, fderiv ℝ V p (EuclideanSpace.single i 1) i

end QS.X90
