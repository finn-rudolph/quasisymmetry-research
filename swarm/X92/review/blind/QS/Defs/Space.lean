module

public import Mathlib.Analysis.InnerProductSpace.PiL2
public import Mathlib.Analysis.Calculus.VectorField
public import Mathlib.LinearAlgebra.CrossProduct

@[expose] public section

namespace QS

abbrev E3 := EuclideanSpace ℝ (Fin 3)

namespace E3

def cross (v w : E3) : E3 :=
  WithLp.toLp 2 (crossProduct (WithLp.ofLp v) (WithLp.ofLp w))

noncomputable def partialCoord (F : E3 → E3) (p : E3) (component direction : Fin 3) : ℝ :=
  (fderiv ℝ F p (EuclideanSpace.single direction 1)) component

noncomputable def div (F : E3 → E3) (p : E3) : ℝ :=
  ∑ i, partialCoord F p i i

noncomputable def curl (F : E3 → E3) (p : E3) : E3 :=
  let d := partialCoord F p
  WithLp.toLp 2 ![d 2 1 - d 1 2, d 0 2 - d 2 0, d 1 0 - d 0 1]

end E3
end QS
