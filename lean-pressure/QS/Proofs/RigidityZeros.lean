module

public import QS.Defs.QuasisymmetricFilling
import Mathlib.Analysis.Calculus.FDeriv.Comp
import Mathlib.Analysis.Calculus.FDeriv.Const
import Mathlib.Analysis.InnerProductSpace.Dual
import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

/-! Zeros of the field on a flux surface with Boozer angles (lane M274).

`QS.Rigidity` does not assume that the field is nonzero. On a regular level with Boozer angles a
zero of the tangent field makes both covariant coefficients vanish, so the field is orthogonal
to both coordinate directions and to the gradient of the label, hence zero on the whole level. -/

public section

namespace QS

variable {V : Set E3} {B : E3 → E3} {s : E3 → ℝ} {X : ℝ × ℝ → E3} {t : ℝ}

/-- On a regular level with Boozer angles the field is identically zero or nowhere zero. -/
theorem IsJointChart.field_zero_or_ne_zero (hreg : ∀ x ∈ V, gradient s x ≠ 0)
    (htan : ∀ x ∈ V, inner ℝ (B x) (gradient s x) = 0) (hX : IsJointChart (leaf V s t) B s X) :
    (∀ x ∈ leaf V s t, B x = 0) ∨ ∀ x ∈ leaf V s t, B x ≠ 0 := by
  by_cases h : ∃ x₀ ∈ leaf V s t, B x₀ = 0
  swap
  · right
    intro x hx hx0
    exact h ⟨x, hx, hx0⟩
  left
  obtain ⟨x₀, hx₀, h0⟩ := h
  obtain ⟨bθ, bφ, cθ, cφ, h1, h2⟩ := hX.coefficients
  have hmem : ∀ u, X u ∈ leaf V s t := fun u => hX.range_eq ▸ Set.mem_range_self u
  obtain ⟨u₀, rfl⟩ : x₀ ∈ Set.range X := hX.range_eq ▸ hx₀
  have hbθ : bθ = 0 := by
    have := (h1 u₀).1
    simpa [h0] using this.symm
  have hbφ : bφ = 0 := by
    have := (h2 u₀).1
    simpa [h0] using this.symm
  have hin : ∀ (x w : E3), inner ℝ (gradient s x) w = fderiv ℝ s x w := fun x w => by
    unfold gradient
    exact InnerProductSpace.toDual_symm_apply
  have hsd : ∀ x ∈ V, DifferentiableAt ℝ s x := by
    intro x hx
    by_contra hnd
    exact hreg x hx (by simp [gradient, fderiv_zero_of_not_differentiableAt hnd])
  have hXd : ∀ u, DifferentiableAt ℝ X u := fun u =>
    (hX.contDiff.differentiable (by norm_num)).differentiableAt
  have hchain : ∀ (u w : ℝ × ℝ), inner ℝ (gradient s (X u)) (fderiv ℝ X u w) = 0 := by
    intro u w
    have e1 : fderiv ℝ (s ∘ X) u = (fderiv ℝ s (X u)).comp (fderiv ℝ X u) :=
      fderiv_comp u (hsd _ (hmem u).1) (hXd u)
    have e2 : s ∘ X = fun _ => t := funext fun u => (hmem u).2
    rw [e2, fderiv_const_apply] at e1
    rw [hin]
    have := congrArg (fun L : ℝ × ℝ →L[ℝ] ℝ => L w) e1
    simpa using this.symm
  intro x hx
  obtain ⟨u, rfl⟩ : x ∈ Set.range X := hX.range_eq ▸ hx
  set g := gradient s (X u) with hg
  set a := fderiv ℝ X u (1, 0) with ha
  set c := fderiv ℝ X u (0, 1) with hc
  have hg0 : g ≠ 0 := hreg _ (hmem u).1
  have hga : inner ℝ g a = 0 := hchain u (1, 0)
  have hgc : inner ℝ g c = 0 := hchain u (0, 1)
  have hvg : inner ℝ (B (X u)) g = 0 := htan _ (hmem u).1
  have hva : inner ℝ (B (X u)) a = 0 := by rw [← hbθ]; exact (h1 u).1
  have hvc : inner ℝ (B (X u)) c = 0 := by rw [← hbφ]; exact (h2 u).1
  have hli : LinearIndependent ℝ ![g, a, c] := by
    rw [Fintype.linearIndependent_iff]
    intro w hw
    replace hw : w 0 • g + w 1 • a + w 2 • c = 0 := by simpa [Fin.sum_univ_three] using hw
    have hw0 : w 0 = 0 := by
      have := congrArg (fun y => inner ℝ g y) hw
      simp only [inner_add_right, real_inner_smul_right, hga, hgc, mul_zero, add_zero,
        inner_zero_right] at this
      rcases mul_eq_zero.1 this with h' | h'
      · exact h'
      · exact absurd (inner_self_eq_zero.1 h') hg0
    have hac : fderiv ℝ X u (w 1, w 2) = 0 := by
      have e : ((w 1, w 2) : ℝ × ℝ) = w 1 • ((1, 0) : ℝ × ℝ) + w 2 • ((0, 1) : ℝ × ℝ) := by
        ext <;> simp
      rw [e, map_add, map_smul, map_smul]
      rw [hw0, zero_smul, zero_add] at hw
      exact hw
    have hz : ((w 1, w 2) : ℝ × ℝ) = 0 := hX.immersion u (by rw [hac, map_zero])
    have hw1 : w 1 = 0 := congrArg Prod.fst hz
    have hw2 : w 2 = 0 := congrArg Prod.snd hz
    intro i
    fin_cases i
    · exact hw0
    · exact hw1
    · exact hw2
  have hspan : Submodule.span ℝ (Set.range ![g, a, c]) = ⊤ :=
    hli.span_eq_top_of_card_eq_finrank' (by simp)
  have hker : Submodule.span ℝ (Set.range ![g, a, c]) ≤ LinearMap.ker (innerₛₗ ℝ (B (X u))) := by
    rw [Submodule.span_le]
    rintro _ ⟨i, rfl⟩
    fin_cases i
    · simpa using hvg
    · simpa using hva
    · simpa using hvc
  have hself : B (X u) ∈ LinearMap.ker (innerₛₗ ℝ (B (X u))) := hker (hspan ▸ Submodule.mem_top)
  rw [LinearMap.mem_ker, innerₛₗ_apply_apply] at hself
  exact inner_self_eq_zero.1 hself

/-- In a quasisymmetric filling the field is identically zero or nowhere zero on each flux
surface. -/
theorem IsQuasisymmetricFilling.field_zero_or_ne_zero {U Γ : Set E3} {p : E3 → ℝ}
    (h : IsQuasisymmetricFilling U Γ B p s) {t : ℝ} (ht : t ∈ s '' (U \ Γ)) :
    (∀ x ∈ leaf (U \ Γ) s t, B x = 0) ∨ ∀ x ∈ leaf (U \ Γ) s t, B x ≠ 0 := by
  obtain ⟨X, M, N, b, hX, -⟩ := h.quasisymmetric t ht
  exact hX.field_zero_or_ne_zero h.label.regular h.label.tangent

end QS
