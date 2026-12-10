module

public import QS.Defs.IsGerm

@[expose] public section

namespace QS

open TStar

def IsGerm_witness : Prop :=
  let k : Constants ℂ := ⟨0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0⟩
  ∃ ψ : ChartRing →ₐ[ℂ] LaurentSeries ℂ, IsGerm k ψ 1 ∧
    let ord : ChartRing → WithTop ℤ := fun f => (ψ f).orderTop
    0 ≤ ord (xMean k) ∧ 0 ≤ ord (coord .c - coord .d) ∧ ord (ell k) < 0 ∧
    2 • ord (ell k) + ord (coord .t) = 0 ∧ 0 < ord (coord .t * ell k ^ 2 + 1)

end QS
