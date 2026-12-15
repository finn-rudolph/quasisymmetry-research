module

public import QS.Proofs.ZeroJoinMeridianScale
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.Calculus.ContDiff.Operations

/-! Uniform interpolation on the closed slabs of X155 (1).
A first difference with a second derivative error works for any normed
target. If the first derivative retains a fraction r of the input exponent,
using that result twice bounds the second derivative with fraction r².
A new difference quotient then retains (1+r²)/2. This tends to one and
avoids both extensions beyond the slab and Taylor grids in product charts. -/

@[expose] public section

namespace QS.Meridian

open Set Filter Topology
open scoped ContDiff

variable {S C U : Set E3} {D : ℝ → Set E3} {F : ℝ → ℝ}
  {E : Type} [NormedAddCommGroup E] [NormedSpace ℝ E] {g : E3 → E}

private theorem directional_bound {W : Set E3} {x v : E3} {t M A B : ℝ}
    (ho : IsOpen U) (hs : W ⊆ U) (hg : ContDiffOn ℝ ∞ g U)
    (hA : ∀ y ∈ W, ‖g y‖ ≤ A) (hB : ∀ y ∈ W, ‖fderiv ℝ (fderiv ℝ g) y‖ ≤ B)
    (hB₀ : 0 ≤ B) (ht : 0 < t) (hv : ‖v‖ ≤ M)
    (hseg : segment ℝ x (x + t • v) ⊆ W) :
    ‖fderiv ℝ g x v‖ ≤ 2*A/t + B*M^2*t := by
  let y := x + t • v
  have hxy : y - x = t • v := add_sub_cancel_left _ _
  have hn : ‖y - x‖ ≤ t*M := by
    rw [hxy, norm_smul, Real.norm_eq_abs, abs_of_pos ht]
    exact mul_le_mul_of_nonneg_left hv ht.le
  have hc : Convex ℝ (segment ℝ x y) := convex_segment x y
  have h₁ := left_mem_segment ℝ x y
  have h₂ := right_mem_segment ℝ x y
  have hd : ContDiffOn ℝ ∞ (fderiv ℝ g) U := hg.fderiv_of_isOpen ho (by simp)
  have hL : ∀ z ∈ segment ℝ x y, ‖fderiv ℝ g z - fderiv ℝ g x‖ ≤ B * (t*M) := by
    intro z hz
    exact (hc.norm_image_sub_le_of_norm_fderiv_le
      (fun u hu => (hd.contDiffAt (ho.mem_nhds (hs (hseg hu)))).differentiableAt (by simp))
      (fun _ hu => hB _ (hseg hu)) h₁ hz).trans
      (mul_le_mul_of_nonneg_left ((norm_sub_le_of_mem_segment hz).trans hn) hB₀)
  have hr := hc.norm_image_sub_le_of_norm_fderiv_le'
    (fun z hz => (hg.contDiffAt (ho.mem_nhds (hs (hseg hz)))).differentiableAt (by simp)) hL h₁ h₂
  have hM := (norm_nonneg _).trans hv
  have hb := hr.trans (mul_le_mul_of_nonneg_left hn (by positivity))
  have ha := (norm_sub_le (g y) (g x)).trans (add_le_add (hA y (hseg h₂)) (hA x (hseg h₁)))
  have hle := (norm_sub_le (g y - g x) (g y - g x - fderiv ℝ g x (y - x))).trans (add_le_add ha hb)
  rw [sub_sub_cancel, hxy, map_smul, norm_smul, Real.norm_eq_abs, abs_of_pos ht] at hle
  rw [← sub_le_iff_le_add, le_div_iff₀ ht]
  linarith only [hle]

private theorem derivative_bound {W : Set E3} {x v : E3} {t M δ A B : ℝ}
    (ho : IsOpen U) (hs : W ⊆ U) (hg : ContDiffOn ℝ ∞ g U)
    (hA : ∀ y ∈ W, ‖g y‖ ≤ A) (hB : ∀ y ∈ W, ‖fderiv ℝ (fderiv ℝ g) y‖ ≤ B)
    (hA₀ : 0 ≤ A) (hB₀ : 0 ≤ B) (ht : 0 < t) (hδ : 0 < δ) (hv : ‖v‖ ≤ M)
    (hseg : ∀ w : E3, ‖w‖ ≤ δ → segment ℝ x (x + t • (v+w)) ⊆ W) :
    ‖fderiv ℝ g x‖ ≤ (2*A/t + B*(M+δ)^2*t) * 2 / δ := by
  have hd : ∀ w : E3, ‖w‖ ≤ δ →
      ‖fderiv ℝ g x (v+w)‖ ≤ 2*A/t + B*(M+δ)^2*t :=
    fun w hw => directional_bound ho hs hg hA hB hB₀ ht
      ((norm_add_le _ _).trans (add_le_add hv hw)) (hseg w hw)
  refine ContinuousLinearMap.opNorm_le_of_unit_norm (by positivity) fun z hz => ?_
  have h1 := hd (δ • z) (by rw [norm_smul, hz, mul_one, Real.norm_eq_abs, abs_of_pos hδ])
  have h0 := hd 0 (by rw [norm_zero]; exact hδ.le)
  have h2 := (norm_sub_le _ _).trans (add_le_add h1 h0)
  rw [add_zero, ← map_sub, add_sub_cancel_left, map_smul, norm_smul, Real.norm_eq_abs,
    abs_of_pos hδ] at h2
  rw [le_div_iff₀ hδ]
  linarith only [h2]

/-- Uniform order-zero estimate on one family of slabs. -/
def Bound (D : ℝ → Set E3) (F : ℝ → ℝ) (a : ℝ) {E : Type} [NormedAddCommGroup E]
    (g : E3 → E) : Prop :=
  ∃ L ≥ 0, ∀ᶠ ε in 𝓝[>] (0 : ℝ), ∀ x ∈ D ε, ‖g x‖ ≤ L * F ε ^ a

/-- Estimate up to any positive loss of exponent. -/
def Order (D : ℝ → Set E3) (F : ℝ → ℝ) (a : ℝ) {E : Type} [NormedAddCommGroup E]
    (g : E3 → E) : Prop :=
  ∀ b : ℝ, 0 < b → b < a → Bound D F b g

variable {a b c : ℝ}

omit [NormedSpace ℝ E] in
theorem Bound.weaken (h : Bound D F a g) (hf : Rapid F) (hb : 0 ≤ b) (hab : b ≤ a) :
    Bound D F b g := by
  obtain ⟨L, hL, h⟩ := h
  refine ⟨L, hL, ?_⟩
  filter_upwards [h, hf.le_one] with ε he hε
  exact fun x hx => (he _ hx).trans (mul_le_mul_of_nonneg_left
    (Real.rpow_le_rpow_of_exponent_ge' (hf.nonneg _) hε hb hab) hL)

omit [NormedSpace ℝ E] in
theorem Bound.order (h : Bound D F a g) (hf : Rapid F) : Order D F a g :=
  fun _ hb hba => h.weaken hf hb.le hba.le

namespace Slabs

variable (h : Slabs S C U D)
include h

omit [NormedSpace ℝ E] in
theorem bound_zero (hg : ContinuousOn g U) : Bound D F 0 g := by
  obtain ⟨L, hL⟩ := h.compact.exists_bound_of_continuousOn (hg.mono h.inside)
  refine ⟨max L 0, le_max_right _ _, Eventually.of_forall fun ε x hx => ?_⟩
  rw [Real.rpow_zero, mul_one]
  exact (hL _ (h.subset _ hx)).trans (le_max_left _ _)

/-- Difference quotient at step F^(a-b). At F = 0 send the positive step
to zero inside the slab, so this estimate holds on zero slabs too. -/
theorem interpolate (hf : Rapid F) (hg : ContDiffOn ℝ ∞ g U)
    (hb : 0 < b) (hab : b < a) (hbc : 2*b ≤ a+c)
    (h₁ : Bound D F a g) (h₂ : Bound D F c (fderiv ℝ (fderiv ℝ g))) :
    Bound D F b (fderiv ℝ g) := by
  obtain ⟨M, hM, δ, hδ, hcone⟩ := h.cone
  obtain ⟨A, hA, ha⟩ := h₁
  obtain ⟨B, hB, hB'⟩ := h₂
  refine ⟨(2*A + B*(M+δ)^2)*2/δ, by positivity, ?_⟩
  filter_upwards [self_mem_nhdsWithin, hcone, ha, hB', hf.mesh (sub_pos.mpr hab), hf.le_one]
    with ε (hε : 0 < ε) hcone' ha' hb' hmesh hle
  intro x hx
  obtain ⟨v, hv, hdir⟩ := hcone' x hx
  have hF := hf.nonneg ε
  have haux : ∀ t ∈ Ioc 0 (ε/4), ‖fderiv ℝ g x‖ ≤
      (2*(A * F ε ^ a)/t + (B * F ε ^ c)*(M+δ)^2*t)*2/δ :=
    fun t ht => derivative_bound h.isOpen ((h.subset ε).trans h.inside) hg ha' hb'
      (by positivity) (by positivity) ht.1 hδ hv fun w hw => hdir w hw t ⟨ht.1.le, ht.2⟩
  rcases hF.eq_or_lt with hz | hp
  · rw [← hz, Real.zero_rpow hb.ne', mul_zero]
    have ha0 := (hb.trans hab).ne'
    have hlim : Tendsto (fun t : ℝ => ((B * F ε ^ c)*(M+δ)^2*t)*2/δ)
        (𝓝[>] (0 : ℝ)) (𝓝 0) := by
      have ht : ContinuousAt (fun t : ℝ => ((B * F ε ^ c)*(M+δ)^2*t)*2/δ) 0 := by fun_prop
      simpa [ContinuousWithinAt] using ht.continuousWithinAt (s := Ioi 0)
    refine le_of_tendsto_of_tendsto tendsto_const_nhds hlim ?_
    filter_upwards [self_mem_nhdsWithin, mem_nhdsWithin_of_mem_nhds
      (gt_mem_nhds (show 0 < ε/4 by positivity))] with t ht (ht' : t < ε/4)
    have he := haux t ⟨ht, ht'.le⟩
    rw [show F ε ^ a = 0 by rw [← hz, Real.zero_rpow ha0], mul_zero, mul_zero, zero_div,
      zero_add] at he
    exact he
  have hpow : F ε ^ a / F ε ^ (a-b) = F ε ^ b := by
    rw [← Real.rpow_sub hp, sub_sub_cancel]
  have hpow' : F ε ^ c * F ε ^ (a-b) ≤ F ε ^ b := by
    rw [← Real.rpow_add hp]
    exact Real.rpow_le_rpow_of_exponent_ge hp hle (by linarith)
  refine (haux _ ⟨Real.rpow_pos_of_pos hp _, hmesh⟩).trans ?_
  calc _ = (2*A*(F ε ^ a / F ε ^ (a-b)) + B*(M+δ)^2*(F ε ^ c * F ε ^ (a-b)))*2/δ := by ring
    _ ≤ (2*A*F ε ^ b + B*(M+δ)^2*F ε ^ b)*2/δ := by rw [hpow]; gcongr
    _ = _ := by ring


omit h in
private theorem exponent_step (n : ℕ) (ha : 0 < a) :
    2 * (a * ((n+1:ℕ) : ℝ) / (((n+1:ℕ) : ℝ)+2)) ≤
      a + (a * n / (n+2)) * n / (n+2) := by
  push_cast
  field_simp
  linarith

/-- At stage n the first derivative retains at least n/(n+2)
of the input exponent. Induction ranges over all target spaces. -/
private theorem bootstrap (hf : Rapid F) (n : ℕ) :
    ∀ {E : Type} [NormedAddCommGroup E] [NormedSpace ℝ E] {g : E3 → E}
      {a : ℝ}, 0 ≤ a → ContDiffOn ℝ ∞ g U → Bound D F a g →
        Bound D F (a * n / (n+2)) (fderiv ℝ g) := by
  induction n with
  | zero =>
    intro E _ _ g a _ hg _
    simp only [Nat.cast_zero, mul_zero, zero_div]
    exact h.bound_zero (hg.continuousOn_fderiv_of_isOpen h.isOpen (by simp))
  | succ n ih =>
    intro E _ _ g a ha hg hb
    rcases ha.eq_or_lt with rfl | hp
    · rw [zero_mul, zero_div]
      exact h.bound_zero (hg.continuousOn_fderiv_of_isOpen h.isOpen (by simp))
    have hd : ContDiffOn ℝ ∞ (fderiv ℝ g) U := hg.fderiv_of_isOpen h.isOpen (by simp)
    have h1 := ih ha hg hb
    have h2 := ih (by positivity) hd h1
    exact h.interpolate hf hg (by positivity)
      (by rw [div_lt_iff₀ (by positivity)]; linarith) (exponent_step n hp) hb h2

theorem fderiv_order (hf : Rapid F) (hg : ContDiffOn ℝ ∞ g U)
    (hg' : Order D F a g) : Order D F a (fderiv ℝ g) := by
  intro b hb hba
  obtain ⟨c, hbc, hca⟩ := exists_between hba
  obtain ⟨n, hn⟩ := exists_nat_gt (2*b/(c-b))
  rw [div_lt_iff₀ (sub_pos.mpr hbc)] at hn
  have hc := hb.trans hbc
  exact (h.bootstrap hf n hc.le hg (hg' c hc hca)).weaken hf hb.le (by
    rw [le_div_iff₀ (by positivity)]; linarith)

/-- Smooth functions with an order-zero bound up to arbitrarily small
losses have that same bound in each fixed derivative norm. -/
theorem jets (hf : Rapid F) (j : ℕ) :
    ∀ {E : Type} [NormedAddCommGroup E] [NormedSpace ℝ E] {g : E3 → E},
      ContDiffOn ℝ ∞ g U → Order D F a g → Order D F a (iteratedFDeriv ℝ j g) := by
  induction j with
  | zero =>
    intro E _ _ g _ hg
    simpa only [Order, Bound, norm_iteratedFDeriv_zero] using hg
  | succ j ih =>
    intro E _ _ g hg hg'
    have hd : ContDiffOn ℝ ∞ (fderiv ℝ g) U := hg.fderiv_of_isOpen h.isOpen (by simp)
    simpa only [Order, Bound, norm_iteratedFDeriv_fderiv] using ih hd (h.fderiv_order hf hg hg')

end Slabs
end QS.Meridian
