module

public import Mathlib.Analysis.Calculus.FDeriv.Basic
public import Mathlib.Analysis.InnerProductSpace.PiL2
public import Mathlib.LinearAlgebra.CrossProduct

@[expose] public section

namespace QS

abbrev E3 : Type := EuclideanSpace ℝ (Fin 3)

noncomputable section

def cross (v w : E3) : E3 := WithLp.toLp 2 (crossProduct (WithLp.ofLp v) (WithLp.ofLp w))

def partialDeriv (F : E3 → E3) (x : E3) (j i : Fin 3) : ℝ := fderiv ℝ F x (EuclideanSpace.single j 1) i

def curl (F : E3 → E3) (x : E3) : E3 :=
  !₂[partialDeriv F x 1 2 - partialDeriv F x 2 1,
    partialDeriv F x 2 0 - partialDeriv F x 0 2,
    partialDeriv F x 0 1 - partialDeriv F x 1 0]

def divergence (F : E3 → E3) (x : E3) : ℝ := ∑ i : Fin 3, partialDeriv F x i i

end

end QS
