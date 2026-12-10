module

public import QS.Defs.IsGerm

@[expose] public section

namespace QS

open TStar

/-- `swarm/M174/REVIEW.md` §3 and `swarm/M176/REVIEW.md` §7 item 1.
At zero constants there is a complex germ with V = 1 meeting all the type-(ii)
first-coefficient hypotheses. The scaling orbit in `lean/statements/PlaceLeaf.md` realizes it. -/
def IsGerm_witness : Prop :=
  let k : Constants ℂ := ⟨0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0⟩
  ∃ ψ : ChartRing →ₐ[ℂ] LaurentSeries ℂ, IsGerm k ψ 1 ∧
    let ord : ChartRing → WithTop ℤ := fun f => (ψ f).orderTop
    0 ≤ ord (xMean k) ∧ 0 ≤ ord (coord .c - coord .d) ∧ ord (ell k) < 0 ∧
    2 • ord (ell k) + ord (coord .t) = 0 ∧ 0 < ord (coord .t * ell k ^ 2 + 1)

end QS
