module

public import QS.Statements.BinormalTraceRotation
import QS.Proofs.CoreVariationCore
import QS.Proofs.CoreTraceEquality
import QS.Proofs.CoreTraceLocal
import QS.Proofs.CoreTraceTransport
import Mathlib.Analysis.Calculus.ContDiff.Basic

/-! Proof of 37 (lane M255), X154/continuation §§1–4.

1. `exists_setting_near_core` (M247): an open `W ⊇ Γ` in `U` with `B·K > 0` and the local
   hypotheses of X154 §1.
2. `CoreTrace.entry_ne_zero`: the binormal entry at one core point is nonzero at every core point.
3. `CoreTrace.local_vanishing`: at each core point `U = aK - R` vanishes nearby
   (trace estimate (8) and unique continuation (12)).
4. The union of these neighborhoods is an open `W₁ ⊇ Γ` with `U = 0`;
   `CoreTrace.matchesRotationNearCore_of_varU` turns this into `K = R` near `Γ`. -/

namespace QS

open Set

/-- Order zero of flat agreement: `K = R` on the core. -/
private theorem eq_rotation_of_matches {Γ : Set E3} {K : E3 → E3} {o e : E3}
    (h : MatchesRotationToAllOrders Γ K o e) {x : E3} (hx : x ∈ Γ) :
    K x = rotationField o e x := by
  have h0 := congrArg norm (h x hx 0)
  rw [norm_iteratedFDeriv_zero, norm_zero, norm_eq_zero, Pi.sub_apply, sub_eq_zero] at h0
  exact h0

public theorem BinormalTraceRotation.proof : BinormalTraceRotation := by
  intro U Γ B p s I hF Φ K Ψ A a F₀ A₀ Ψ₀ hC o e r hcirc hmatch htest
  obtain ⟨x₀, hx₀, htest⟩ := htest
  obtain ⟨W, -, hΓW, -, -, hS⟩ := CoreVariation.exists_setting_near_core hF hC
  have hloc : ∀ x ∈ Γ, ∃ O : Set E3, IsOpen O ∧ x ∈ O ∧ O ⊆ W ∧
      ∀ y ∈ O, CoreVariation.varU B K o e y = 0 := fun x hx =>
    CoreTrace.local_vanishing hF hC hcirc hmatch hS hx (hΓW hx)
      (CoreTrace.entry_ne_zero hF hC hcirc hmatch hx₀ htest hx)
  choose! O hO hxO hOW hU0 using hloc
  have hW₁o : IsOpen (⋃ x ∈ Γ, O x) := isOpen_biUnion hO
  have hW₁W : (⋃ x ∈ Γ, O x) ⊆ W := iUnion₂_subset hOW
  refine CoreTrace.matchesRotationNearCore_of_varU hF hC hcirc
    (fun x hx => eq_rotation_of_matches hmatch hx) (hS.mono hW₁o hW₁W)
    (fun x hx => mem_biUnion hx (hxO x hx)) ?_
  intro y hy
  obtain ⟨x, hx, hyx⟩ := mem_iUnion₂.1 hy
  exact hU0 x hx y hyx

end QS
