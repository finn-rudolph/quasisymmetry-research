module

import QS.Statements.AngularRigidity
import QS.Statements.Rigidity
import QS.Statements.FillingBand
import QS.Statements.InnerVariation
import QS.Statements.InnerFilling
import QS.Statements.IsodynamicContinuation
import QS.Statements.QuasisymmetricMarking

/-! Interface check only. No imports of proofs. The internal force-free argument
of P1 (B6) is explicit, using the hypotheses read by ProfileForceFree.of_rotation. -/

namespace QS

example (angular : AngularRigidity) (band : FillingBand) (variation : InnerVariation)
    (restrictSolid : InnerFilling) (extendRotation : IsodynamicContinuation)
    (marking : QuasisymmetricMarking)
    (profile : ∀ (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ),
      IsEquilibrium U B p → IsRegularLabel (U \ Γ) B p s I → HasJointCharts (U \ Γ) B s I →
        ∀ o e : E3, ‖e‖ = 1 → IsRotationSymmetry U Γ B s I o e →
          ForceFreeProfileOn U Γ B s I) : Rigidity := by
  intro U Γ B p s h
  let V := U \ Γ
  let J := s '' V
  obtain ⟨eqm, _, _, _, reg, charts⟩ := band U Γ B p s h
  obtain ⟨t₀, ht₀, varies⟩ := variation U Γ B p s eqm h.axis h.label reg.label.pressure
  let W := Γ ∪ {x ∈ V | s x < t₀}
  let D := J ∩ Set.Iio t₀
  have hw : IsAngularFilling W Γ B p s D :=
    restrictSolid U Γ B p s h t₀ ht₀ (fun t ht hlt => varies t ht hlt.le)
  obtain ⟨o, e, r, circle, innerRot⟩ := angular W Γ B p s D hw
  have hD : IsBandInterval J D :=
    ⟨Set.inter_subset_left, hw.label.interval_open, hw.label.interval_connected,
      hw.label.interval_nonempty⟩
  have hdom : {x ∈ V | s x ∈ D} = W \ Γ := by
    ext x
    constructor
    · rintro ⟨hx, _, hlt⟩
      exact ⟨Or.inr ⟨hx, hlt⟩, hx.2⟩
    · rintro ⟨hx | ⟨hx, hlt⟩, hn⟩
      · exact (hn hx).elim
      exact ⟨hx, Set.mem_image_of_mem s hx, hlt⟩
  have start : IsRotationSymmetry {x ∈ V | s x ∈ D} ∅ B s D o e := by
    rw [hdom]
    intro v
    rw [Set.sdiff_empty]
    obtain ⟨_, field, levels⟩ := innerRot v
    have mem : ∀ x ∈ W \ Γ, s x ∈ D := fun x hx =>
      hw.label.image_eq ▸ Set.mem_image_of_mem s hx
    refine ⟨Set.Subset.antisymm ?_ ?_, fun x hx => field x hx.1, levels⟩
    · rintro _ ⟨x, hx, rfl⟩
      have htx : rotatePoint o e v x ∈ leaf (W \ Γ) s (s x) := by
        rw [← levels _ (mem x hx)]
        exact ⟨x, ⟨hx, rfl⟩, rfl⟩
      exact htx.1
    · intro x hx
      have hx' : x ∈ leaf (W \ Γ) s (s x) := ⟨hx, rfl⟩
      rw [← levels _ (mem x hx)] at hx'
      obtain ⟨y, hy, heq⟩ := hx'
      exact ⟨y, hy.1, heq⟩
  have full := extendRotation V B p s J reg h.quasisymmetric o e circle.1 D hD start
  have cover : W ∪ V = U := by
    ext x
    constructor
    · rintro ((hx | hx) | hx)
      · exact h.axis.1 hx
      · exact hx.1.1
      · exact hx.1
    · intro hx
      by_cases hΓ : x ∈ Γ
      · exact Or.inl (Or.inl hΓ)
      · exact Or.inr ⟨hx, hΓ⟩
  have symm : IsRotationSymmetry U Γ B s J o e := by
    intro v
    obtain ⟨dom, field, levels⟩ := full v
    rw [Set.sdiff_empty] at levels
    refine ⟨?_, ?_, levels⟩
    · rw [← cover, Set.image_union, (innerRot v).1, dom]
    · intro x hx
      rw [← cover] at hx
      exact hx.elim ((innerRot v).2.1 x) (field x)
  obtain ⟨hel, phase⟩ := marking U Γ B p s h o e r circle symm
  exact ⟨o, e, r, circle, symm, ⟨t₀, ht₀, varies⟩, hel, phase,
    profile U Γ B p s J eqm reg.label charts o e circle.1 symm⟩

end QS
