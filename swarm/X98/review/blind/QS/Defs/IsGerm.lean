module

public import QS.Defs.Places
public import Mathlib.RingTheory.LaurentSeries

@[expose] public section

namespace QS.TStar

def IsGerm {K : Type*} [Field K] [Algebra ℂ K] (k : Constants ℂ)
    (ψ : ChartRing →ₐ[ℂ] LaurentSeries K) (V : LaurentSeries K) : Prop :=
  (∀ f ∈ J k, ψ f = 0) ∧
    (∀ f : ChartRing, ψ (D k f) = V * LaurentSeries.derivative K (ψ f)) ∧
    V ≠ 0 ∧ 0 < (ψ (coord .t)).orderTop

end QS.TStar
