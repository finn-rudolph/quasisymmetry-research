module

public import QS.Defs.Places
public import Mathlib.RingTheory.LaurentSeries

@[expose] public section

namespace QS.TStar

/-- M176, `b400eeac_place.md` §4 (the place form of [b400eeac]). A formal germ at t = 0 evaluates the four-row
differential ideal to zero and carries D to the nonzero vector field V d/dτ. -/
def IsGerm {K : Type*} [Field K] [Algebra ℂ K] (k : Constants ℂ)
    (ψ : ChartRing →ₐ[ℂ] LaurentSeries K) (V : LaurentSeries K) : Prop :=
  (∀ f ∈ J k, ψ f = 0) ∧
    (∀ f : ChartRing, ψ (D k f) = V * LaurentSeries.derivative K (ψ f)) ∧
    V ≠ 0 ∧ 0 < (ψ (coord .t)).orderTop

end QS.TStar
