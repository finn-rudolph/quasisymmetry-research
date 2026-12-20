module

public import QS.Statements.IsodynamicJoinInputs_witness
import QS.Proofs.CircularVacuumIsoJoin

namespace QS

/-- Open geometric input for the witness with pairing one (M313: open). The vacuum field
has a toroidal part, `B = ∇ψ × ∇φ + ∇φ`, and unit strength on the join asks
`|∇ψ|² = R² - 1` there, so the meridian circle must stay off `R ≤ 1` (M313's zero-pairing
circle `(2 + cos θ, sin θ)` touches `R = 1`) and the Cauchy data change.
See the analytic Cauchy construction in statements/IsodynamicZeroPairingJoin.md. -/
public theorem IsoJoin.circularVacuum_one :
    ∃ (d : IsoJoin) (X : ℝ → ℝ × ℝ → E3),
      d.Vacuum 1 ∧ IsFamilyTranslation d.V d.B d.s d.I X 1 0 d.Φ d.K ∧
      ∃ r : E3 → ℝ, (∀ x ∈ d.S, fderiv ℝ (strengthSq d.B) x = r x • fderiv ℝ d.s x) ∧
        ∃ x ∈ d.S, ∃ y ∈ d.S, r x ≠ r y := sorry

/-- The two circular vacuum witnesses. Zero pairing: M313's collar with the field reversed
(`IsoJoin.circularVacuum_zero`, `QS.Proofs.CircularVacuumIsoJoin`). The final scalar
r is the normal derivative divided by the normal speed of the label. -/
public theorem IsoJoin.circularVacuum (m : ℝ) (hm : m = 0 ∨ m = 1) :
    ∃ (d : IsoJoin) (X : ℝ → ℝ × ℝ → E3),
      d.Vacuum m ∧ IsFamilyTranslation d.V d.B d.s d.I X 1 0 d.Φ d.K ∧
      ∃ r : E3 → ℝ, (∀ x ∈ d.S, fderiv ℝ (strengthSq d.B) x = r x • fderiv ℝ d.s x) ∧
        ∃ x ∈ d.S, ∃ y ∈ d.S, r x ≠ r y := by
  rcases hm with rfl | rfl
  · exact IsoJoin.circularVacuum_zero
  · exact IsoJoin.circularVacuum_one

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
