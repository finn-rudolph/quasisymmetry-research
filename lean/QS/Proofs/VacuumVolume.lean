module

public import QS.Proofs.VacuumGradient
import QS.Proofs.N_witness_lemmas
import Mathlib.Analysis.Calculus.FDeriv.WithLp
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! Transport of the volume determinant and the rank of the two scalar coordinates. -/

public section

namespace QS

open scoped ContDiff
open NWitness

private theorem differentiableAt_cross {f g : E3 → E3} {x : E3}
    (hf : DifferentiableAt ℝ f x) (hg : DifferentiableAt ℝ g x) :
    DifferentiableAt ℝ (fun y => cross (f y) (g y)) x := by
  apply differentiableAt_euclidean.2
  intro i
  have hf' := fun j => (hasFDerivAt_component hf j).differentiableAt
  have hg' := fun j => (hasFDerivAt_component hg j).differentiableAt
  fin_cases i <;> exact DifferentiableAt.sub ((hf' _).mul (hg' _)) ((hf' _).mul (hg' _))

/-- The real scalar triple product under curl-free and divergence-free transport. -/
theorem IsVacuumArc.fieldDeriv_W {N : Set E3} {B : E3 → E3} {σ : ℝ → E3} {I : Set ℝ}
    (hv : IsVacuumArc N B σ I) {x : E3} (hx : x ∈ N) :
    fieldDeriv B (fieldW B) x =
      inner ℝ (cross (gradient (fieldF B) x) (gradient (fieldH B) x)) (B x) := by
  have hn := hv.isOpen.mem_nhds hx
  have hf := hv.contDiffOn_F.contDiffAt hn
  have hg := hv.contDiffOn_G.contDiffAt hn
  have hB := (hv.contDiffAt_B hx).differentiableAt (by simp)
  have df := differentiableAt_gradient hf
  have dg := differentiableAt_gradient hg
  have h₁ := fderiv_gradient_along hB (hv.curl_eq x hx) hf
  have h₂ := fderiv_gradient_along hB (hv.curl_eq x hx) hg
  change _ = gradient (fieldG B) x - _ at h₁
  change _ = gradient (fieldH B) x - _ at h₂
  have htrace := triple_fderiv_sum_eq_zero (hv.div_eq x hx) (gradient (fieldF B) x)
    (gradient (fieldG B) x) (B x)
  unfold fieldDeriv fieldW
  rw [fderiv_inner_apply ℝ (differentiableAt_cross df dg) hB, fderiv_cross df dg, h₁, h₂]
  have hself : inner ℝ (cross (gradient (fieldF B) x) (gradient (fieldG B) x)) (fderiv ℝ B x (B x)) = 0 := by
    rw [gradient_fieldF_eq hB (hv.curl_eq x hx)]
    simp [inner_eq, cross_eq]
    ring
  simp [inner_eq, cross_eq] at hself htrace ⊢
  linear_combination 2 * hself - htrace

/-- Nonvanishing of the scalar triple product supplies a right inverse to the two differentials. -/
theorem fieldFG_deriv_surjective {B : E3 → E3} {x : E3} (hw : fieldW B x ≠ 0) :
    Function.Surjective ((fderiv ℝ (fieldF B) x).prod (fderiv ℝ (fieldG B) x)) := by
  let A := gradient (fieldF B) x
  let C := gradient (fieldG B) x
  let V := B x
  have h₁ : inner ℝ A (cross C V) = fieldW B x := by
    change inner ℝ A (cross C V) = inner ℝ (cross A C) V
    exact (cross_inner_cyclic _ _ _).symm
  have h₂ : inner ℝ C (cross V A) = fieldW B x := by
    change inner ℝ C (cross V A) = inner ℝ (cross A C) V
    exact (cross_inner_cyclic_right _ _ _).symm
  have zeroR (a b : E3) : inner ℝ a (cross a b) = 0 := by simp [inner_eq, cross_eq]; ring
  rintro ⟨p, q⟩
  refine ⟨(p / fieldW B x) • cross C V + (q / fieldW B x) • cross V A, Prod.ext ?_ ?_⟩
  · change fderiv ℝ (fieldF B) x _ = p
    rw [← inner_gradient_left]
    change inner ℝ A _ = p
    simp [inner_add_right, real_inner_smul_right, h₁, inner_cross_repeat_right, hw]
  · change fderiv ℝ (fieldG B) x _ = q
    rw [← inner_gradient_left]
    change inner ℝ C _ = q
    simp [inner_add_right, real_inner_smul_right, h₂, zeroR, hw]

end QS
