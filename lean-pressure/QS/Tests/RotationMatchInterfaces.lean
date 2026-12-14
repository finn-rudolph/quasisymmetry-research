module

import QS.Statements.ClosedFrenetCircle
import QS.Statements.ResonantAzimuthal
import QS.Statements.ResonantAzimuthal_witness
import QS.Statements.NonzeroPairingJoin
import QS.Statements.NonzeroPairingJoin_witness

/-! Check the rotation conventions and the two directions of continuation.
All paper statements and witnesses are explicit inputs. -/

namespace QS

-- The oriented generator of 08 has the form used on the regular band.
example (close : ClosedFrenetCircle) (Γ : Set E3) (o e : E3) (r c : ℝ)
    (circle : IsAxisCircle Γ o e r) (K : E3 → E3) (η : ℝ → E3)
    (orbit : IsConstantSpeedOrbit Γ K η c) :
    ∃ n : E3, ‖n‖ = 1 ∧ Set.EqOn K (rotationField o n) Γ := by
  obtain ⟨_, n, ⟨sign, eq⟩, _⟩ := close.2 Γ o e r circle K η c orbit
  refine ⟨n, ?_, fun x hx => eq x hx⟩
  rcases sign with rfl | rfl
  · exact circle.1
  · rw [norm_neg, circle.1]

-- A resonant interval in the punctured filling gives a shell. At either
-- endpoint with nonzero pairing, 33 takes the same o and e as 32.
example (res : ResonantAzimuthal) (join : NonzeroPairingJoin)
    (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
    (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ)
    (fill : IsAngularFilling U Γ B p s I)
    (ext : IsExtendedAngularAction U Γ B s I Φ K Ψ A a)
    (H D : Set ℝ) (hH : IsBandInterval I H) (zero : ∀ t ∈ H, a t = 0)
    (hD : IsBandInterval I D) (t₀ : ℝ) (ht : t₀ ∈ D) (hA : A t₀ ≠ 0)
    (side : D ∩ Set.Iio t₀ ⊆ H ∨ D ∩ Set.Ioi t₀ ⊆ H) :
    ∃ o e : E3, ‖e‖ = 1 ∧ MatchesRotationOn (U \ Γ) s H K o e ∧
      ∃ E : Set ℝ, IsBandInterval D E ∧ t₀ ∈ E ∧ MatchesRotationOn (U \ Γ) s E K o e := by
  have h := fill.equilibrium
  have inc : U \ Γ ⊆ U := Set.sdiff_subset
  have band : IsRegularBand (U \ Γ) B p s I :=
    ⟨⟨fill.label.isOpen, h.field_smooth.mono inc, h.pressure_smooth.mono inc,
      fun x hx => h.nonzero x hx.1, fun x hx => h.solenoidal x hx.1,
      fun x hx => h.balance x hx.1⟩, fill.label⟩
  obtain ⟨o, e, _, unit, _, eq, _⟩ :=
    res _ _ _ _ _ band fill.angular Φ K Ψ A a ext.regular H hH zero
  refine ⟨o, e, unit, eq,
    join _ _ _ _ _ band fill.angular Φ K Ψ A a ext.regular o e unit D hD t₀ ht hA ?_⟩
  exact side.imp (fun sub t ht' => eq t (sub ht')) (fun sub t ht' => eq t (sub ht'))

open FillingExample

-- Negative pairing fixes the sign of the constant in the field formula.
example (res : ResonantAzimuthal) (w : ResonantAzimuthal_witness) (p₀ : ℝ) :
    ∃ o e : E3, ‖e‖ = 1 ∧ MatchesRotationOn (U \ Γ) s I (-(cross north)) o e ∧
      ∀ t ∈ I, ∀ x ∈ leaf (U \ Γ) s t,
        let R := rotationField o e x
        R ≠ 0 ∧ resonant x = (-1 / ‖R‖ ^ 2) • R ∧ curl resonant x = 0 := by
  obtain ⟨band, leaves, act, hI⟩ := w p₀
  obtain ⟨o, e, c, unit, _, eq, data⟩ :=
    res _ _ _ _ _ band leaves _ _ _ _ _ act I hI (fun _ _ => rfl)
  refine ⟨o, e, unit, eq, ?_⟩
  intro t ht x hx
  obtain ⟨hc, _, field⟩ := data t ht
  obtain ⟨hne, heq, hj, _⟩ := field x hx
  exact ⟨hne, hc.symm ▸ heq, hj⟩

-- Apply 33 from below at zero speed and from above at nonzero speed.
example (join : NonzeroPairingJoin) (w : NonzeroPairingJoin_witness)
    (p₀ t₀ : ℝ) (ht : t₀ ∈ I) :
    (∃ E : Set ℝ, IsBandInterval I E ∧ t₀ ∈ E ∧
      MatchesRotationOn (U \ Γ) s E (-(cross north)) 0 (-north)) ∧
    (∃ E : Set ℝ, IsBandInterval I E ∧ t₀ ∈ E ∧
      MatchesRotationOn (U \ Γ) s E (cross north) 0 north) := by
  obtain ⟨hI, b₁, l₁, a₁, n₁, lower, b₂, l₂, a₂, _, n₂, upper⟩ := w p₀
  exact ⟨join _ _ _ _ _ b₁ l₁ _ _ _ _ _ a₁ 0 (-north) n₁ I hI t₀ ht
    (neg_ne_zero.mpr one_ne_zero) (Or.inl (lower t₀ ht)),
    join _ _ _ _ _ b₂ l₂ _ _ _ _ _ a₂ 0 north n₂ I hI t₀ ht one_ne_zero (Or.inr (upper t₀ ht))⟩

end QS
