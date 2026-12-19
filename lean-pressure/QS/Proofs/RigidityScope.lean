module

public import QS.Defs.QuasisymmetricFilling

/-! Elementary relations between the hypotheses and conclusions of `QS.Rigidity` and the
frozen notions of `QS.PressureRigidity` (lane M274). Nothing here enters a proof of
`QS.Rigidity`. See `statements/Rigidity.md`, Scope. -/

public section

namespace QS

variable {S U Γ : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ} {X : ℝ × ℝ → E3}
  {M N : ℤ} {b : ℝ → ℝ} {o e : E3} {r : ℝ}

/-- The two alternatives on a level exclude each other. -/
theorem IsPrimitiveRepresentation.not_hasConstantStrength
    (h : IsPrimitiveRepresentation S B s X M N b) : ¬ HasConstantStrength S B := by
  obtain ⟨hX, hcop, -, ⟨u, v, huv⟩, hb⟩ := h
  intro hc
  have hMN : M ≠ 0 ∨ N ≠ 0 := by
    by_contra hcon
    push Not at hcon
    obtain ⟨rfl, rfl⟩ := hcon
    simp at hcop
  have key : ∀ w : ℝ, ∃ x ∈ S, ‖B x‖ = b w := by
    intro w
    rcases hMN with hM | hN
    · have hM' : (M : ℝ) ≠ 0 := Int.cast_ne_zero.mpr hM
      refine ⟨X (w / M, 0), hX.range_eq ▸ Set.mem_range_self _, ?_⟩
      rw [hb]
      congr 1
      field_simp
      ring
    · have hN' : (N : ℝ) ≠ 0 := Int.cast_ne_zero.mpr hN
      refine ⟨X (0, -w / N), hX.range_eq ▸ Set.mem_range_self _, ?_⟩
      rw [hb]
      congr 1
      field_simp
      ring
  obtain ⟨x, hx, hxu⟩ := key u
  obtain ⟨y, hy, hyv⟩ := key v
  exact huv (by rw [← hxu, ← hyv]; exact hc x hx y hy)

/-- The paper wording of X186: a periodic profile, possibly constant, in a primitive phase
of a joint chart gives one of the two alternatives. -/
theorem hasConstantStrength_or_representation (hX : IsJointChart S B s X)
    (hcop : Nat.Coprime M.natAbs N.natAbs) (hper : Function.Periodic b (2 * Real.pi))
    (hb : ∀ u : ℝ × ℝ, ‖B (X u)‖ = b ((M : ℝ) * u.1 - (N : ℝ) * u.2)) :
    HasConstantStrength S B ∨ IsPrimitiveRepresentation S B s X M N b := by
  by_cases h : ∃ u v : ℝ, b u ≠ b v
  · exact Or.inr ⟨hX, hcop, hper, h, hb⟩
  · left
    push Not at h
    intro x hx y hy
    rw [← hX.range_eq] at hx hy
    obtain ⟨u, rfl⟩ := hx
    obtain ⟨v, rfl⟩ := hy
    rw [hb, hb]
    exact h _ _

/-- An angular filling is a quasisymmetric filling, with every level in the second alternative. -/
theorem IsAngularFilling.isQuasisymmetricFilling (h : IsAngularFilling U Γ B p s I) :
    IsQuasisymmetricFilling U Γ B p s I :=
  ⟨h.solid, h.equilibrium, h.axis, h.label, h.enclosed, h.shrinking,
    fun t ht => Or.inr (h.angular t ht)⟩

/-- No level of an angular filling has constant strength. -/
theorem IsAngularFilling.not_hasConstantStrength (h : IsAngularFilling U Γ B p s I)
    {t : ℝ} (ht : t ∈ I) : ¬ HasConstantStrength (leaf (U \ Γ) s t) B := by
  obtain ⟨X, M, N, b, hrep⟩ := h.angular t ht
  exact hrep.not_hasConstantStrength

/-- A representation with the pair `(1, 0)` in the preferred marking is a preferred phase. -/
theorem IsPrimitiveRepresentation.hasPreferredPhase
    (h : IsPrimitiveRepresentation S B s X 1 0 b) (hmark : IsPreferredMarking B o e r X) :
    HasPreferredPhase S B s o e r :=
  ⟨X, b, h.1, hmark, h.2.2.1, fun u => by simpa using h.2.2.2.2 u⟩

/-- The preferred helicity of a varying level contains the phase `(1, 0)` that `QS.Rigidity`
asserts on the levels of constant strength. -/
theorem HasPreferredHelicity.hasPreferredPhase (h : HasPreferredHelicity S B s o e r) :
    HasPreferredPhase S B s o e r := by
  obtain ⟨⟨X, M, N, b, hrep, hmark⟩, hall⟩ := h
  obtain ⟨hM, rfl⟩ := (hall X M N b hrep).2 hmark
  obtain ⟨hX, -, hper, -, hb⟩ := hrep
  rcases hM with rfl | rfl
  · refine ⟨X, b, hX, hmark, hper, fun u => ?_⟩
    simpa using hb u
  · refine ⟨X, fun w => b (-w), hX, hmark, fun w => ?_, fun u => ?_⟩
    · change b (-(w + 2 * Real.pi)) = b (-w)
      rw [neg_add, ← sub_eq_add_neg]
      exact hper.sub_eq (-w)
    · simpa using hb u

end QS
