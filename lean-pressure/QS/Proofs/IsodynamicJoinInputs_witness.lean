module

public import QS.Statements.IsodynamicJoinInputs_witness

namespace QS

/-- Open geometric input for the witnesses only. See the analytic Cauchy
construction in statements/IsodynamicZeroPairingJoin.md. The final scalar
r is the normal derivative divided by the normal speed of the label. -/
public theorem IsoJoin.circularVacuum (m : ℝ) (hm : m = 0 ∨ m = 1) :
    ∃ (d : IsoJoin) (X : ℝ → ℝ × ℝ → E3),
      d.Vacuum m ∧ IsFamilyTranslation d.V d.B d.s d.I X 1 0 d.Φ d.K ∧
      ∃ r : E3 → ℝ, (∀ x ∈ d.S, fderiv ℝ (strengthSq d.B) x = r x • fderiv ℝ d.s x) ∧
        ∃ x ∈ d.S, ∃ y ∈ d.S, r x ≠ r y := sorry

public theorem IsoJoin.Vacuum.center {d : IsoJoin} {m : ℝ} (h : d.Vacuum m) : d.Center 0 := by
  intro x hx
  rw [h.primitive, hx.2, h.label]

public theorem IsoJoin.Vacuum.interval {d : IsoJoin} {m : ℝ} (h : d.Vacuum m) :
    IsBandInterval d.I d.I :=
  let lab := h.valid.band.label
  ⟨Set.Subset.rfl, lab.interval_open, lab.interval_connected, lab.interval_nonempty⟩

public theorem IsodynamicJoinInputs_witness.proof : IsodynamicJoinInputs_witness := by
  intro m hm
  obtain ⟨d, _, h, _⟩ := IsoJoin.circularVacuum m hm
  exact ⟨d, h, h.center⟩

end QS
