module

public import QS.Statements.FlatFrontierEstimates
import QS.Proofs.FlatFrontierEstimatesChart
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Topology.Order.LeftRightNhds

/-! C.2 (M280 proofs/B4.5 §3.3), by the interpolation of `ZeroJoinMeridianInterpolation`
moved from physical slabs to the coordinate strips `[0, τ] × ℝ²`.
The route departs from I1–I3 (one-sided product grids): a first difference with a second
derivative error, used twice, bootstraps the exponent (n / (n + 2) at stage n). In the strip
the cone condition is explicit: move inwards in `r` from the nearer side. -/

namespace QS.FlatCollar

open Set Filter Topology
open scoped ContDiff

section Interp

variable {E : Type} [NormedAddCommGroup E] [NormedSpace ℝ E] {g : ℝ × ℝ × ℝ → E}

/-- Uniform estimate on short strips with exponent `a`. -/
def SBound (F : ℝ → ℝ) (a : ℝ) {E : Type} [NormedAddCommGroup E] (g : ℝ × ℝ × ℝ → E) : Prop :=
  ∃ L ≥ 0, ∀ᶠ τ in 𝓝[>] (0 : ℝ), ∀ y ∈ strip τ, ‖g y‖ ≤ L * F τ ^ a

/-- The estimate up to any positive loss of exponent. -/
def SOrder (F : ℝ → ℝ) (a : ℝ) {E : Type} [NormedAddCommGroup E] (g : ℝ × ℝ × ℝ → E) : Prop :=
  ∀ b : ℝ, 0 < b → b < a → SBound F b g

/-- Slab sizes below every power on short strips. -/
structure SRapid (F : ℝ → ℝ) : Prop where
  nonneg : ∀ᶠ τ in 𝓝[>] (0 : ℝ), 0 ≤ F τ
  small : ∀ n : ℕ, ∀ᶠ τ in 𝓝[>] (0 : ℝ), F τ ≤ τ ^ n

/-- Smooth on the strip of width `ε'`, with every derivative bounded there. -/
def Good (ε' : ℝ) {E : Type} [NormedAddCommGroup E] [NormedSpace ℝ E]
    (g : ℝ × ℝ × ℝ → E) : Prop :=
  (∀ y ∈ strip ε', ContDiffAt ℝ ∞ g y) ∧
    ∀ j : ℕ, ∃ C : ℝ, ∀ y ∈ strip ε', ‖iteratedFDeriv ℝ j g y‖ ≤ C

theorem SRapid.le_one {F : ℝ → ℝ} (h : SRapid F) : ∀ᶠ τ in 𝓝[>] (0 : ℝ), F τ ≤ 1 := by
  simpa using h.small 0

theorem SRapid.mesh {F : ℝ → ℝ} (h : SRapid F) {a : ℝ} (ha : 0 < a) :
    ∀ᶠ τ in 𝓝[>] (0 : ℝ), F τ ^ a ≤ τ / 4 := by
  obtain ⟨n, hn⟩ := exists_nat_gt (2 / a)
  have hn' := (div_lt_iff₀ ha).mp hn
  filter_upwards [self_mem_nhdsWithin, h.small n, h.nonneg,
    mem_nhdsWithin_of_mem_nhds (gt_mem_nhds (show (0 : ℝ) < 1 / 4 by norm_num))]
    with τ (hτ : 0 < τ) hF hF0 (he : τ < 1 / 4)
  calc F τ ^ a ≤ (τ ^ n) ^ a := Real.rpow_le_rpow hF0 hF ha.le
    _ = τ ^ ((n : ℝ) * a) := by rw [Real.rpow_mul hτ.le, Real.rpow_natCast]
    _ ≤ τ ^ (2 : ℝ) := Real.rpow_le_rpow_of_exponent_ge hτ (by linarith) hn'.le
    _ ≤ τ / 4 := by rw [Real.rpow_two]; nlinarith

theorem Good.fderiv {ε' : ℝ} (h : Good ε' g) : Good ε' (fderiv ℝ g) := by
  refine ⟨fun y hy => (h.1 y hy).fderiv_right (by simp), fun j => ?_⟩
  obtain ⟨C, hC⟩ := h.2 (j + 1)
  exact ⟨C, fun y hy => by rw [norm_iteratedFDeriv_fderiv]; exact hC y hy⟩

theorem Good.bound_zero {ε' : ℝ} (hε' : 0 < ε') (F : ℝ → ℝ) (h : Good ε' g) :
    SBound F 0 g := by
  obtain ⟨C, hC⟩ := h.2 0
  refine ⟨max C 0, le_max_right _ _, ?_⟩
  filter_upwards [Ioo_mem_nhdsGT hε'] with τ hτ
  intro y hy
  rw [Real.rpow_zero, mul_one]
  have := hC y (strip_mono' hτ.2.le hy)
  rw [norm_iteratedFDeriv_zero] at this
  exact this.trans (le_max_left _ _)

omit [NormedSpace ℝ E] in
theorem SBound.weaken {F : ℝ → ℝ} {a b : ℝ} (h : SBound F a g) (hf : SRapid F) (hb : 0 ≤ b)
    (hab : b ≤ a) : SBound F b g := by
  obtain ⟨L, hL, h⟩ := h
  refine ⟨L, hL, ?_⟩
  filter_upwards [h, hf.le_one, hf.nonneg] with τ he hτ h0
  exact fun x hx => (he _ hx).trans (mul_le_mul_of_nonneg_left
    (Real.rpow_le_rpow_of_exponent_ge' h0 hτ hb hab) hL)

omit [NormedSpace ℝ E] in
theorem SBound.order {F : ℝ → ℝ} {a : ℝ} (h : SBound F a g) (hf : SRapid F) : SOrder F a g :=
  fun _ hb hba => h.weaken hf hb.le hba.le

/-- A directional derivative from a difference with a second-derivative error. -/
theorem s_directional_bound {W : Set (ℝ × ℝ × ℝ)} {x v : ℝ × ℝ × ℝ} {t M A B : ℝ}
    (hs : ∀ y ∈ W, ContDiffAt ℝ ∞ g y)
    (hA : ∀ y ∈ W, ‖g y‖ ≤ A) (hB : ∀ y ∈ W, ‖fderiv ℝ (fderiv ℝ g) y‖ ≤ B)
    (hB₀ : 0 ≤ B) (ht : 0 < t) (hv : ‖v‖ ≤ M)
    (hseg : segment ℝ x (x + t • v) ⊆ W) :
    ‖fderiv ℝ g x v‖ ≤ 2 * A / t + B * M ^ 2 * t := by
  let y := x + t • v
  have hxy : y - x = t • v := add_sub_cancel_left _ _
  have hn : ‖y - x‖ ≤ t * M := by
    rw [hxy, norm_smul, Real.norm_eq_abs, abs_of_pos ht]
    exact mul_le_mul_of_nonneg_left hv ht.le
  have hc : Convex ℝ (segment ℝ x y) := convex_segment x y
  have h₁ := left_mem_segment ℝ x y
  have h₂ := right_mem_segment ℝ x y
  have hL : ∀ z ∈ segment ℝ x y, ‖fderiv ℝ g z - fderiv ℝ g x‖ ≤ B * (t * M) := by
    intro z hz
    exact (hc.norm_image_sub_le_of_norm_fderiv_le
      (fun u hu => ((hs u (hseg hu)).fderiv_right (m := ∞) (by simp)).differentiableAt
        (by simp))
      (fun _ hu => hB _ (hseg hu)) h₁ hz).trans
      (mul_le_mul_of_nonneg_left ((norm_sub_le_of_mem_segment hz).trans hn) hB₀)
  have hr := hc.norm_image_sub_le_of_norm_fderiv_le'
    (fun z hz => (hs z (hseg hz)).differentiableAt (by simp)) hL h₁ h₂
  have hM := (norm_nonneg _).trans hv
  have hb := hr.trans (mul_le_mul_of_nonneg_left hn (by positivity))
  have ha := (norm_sub_le (g y) (g x)).trans (add_le_add (hA y (hseg h₂)) (hA x (hseg h₁)))
  have hle := (norm_sub_le (g y - g x) (g y - g x - fderiv ℝ g x (y - x))).trans
    (add_le_add ha hb)
  rw [sub_sub_cancel, hxy, map_smul, norm_smul, Real.norm_eq_abs, abs_of_pos ht] at hle
  rw [← sub_le_iff_le_add, le_div_iff₀ ht]
  linarith only [hle]

/-- The full first derivative from directional derivatives in a cone. -/
theorem s_derivative_bound {W : Set (ℝ × ℝ × ℝ)} {x v : ℝ × ℝ × ℝ} {t M δ A B : ℝ}
    (hs : ∀ y ∈ W, ContDiffAt ℝ ∞ g y)
    (hA : ∀ y ∈ W, ‖g y‖ ≤ A) (hB : ∀ y ∈ W, ‖fderiv ℝ (fderiv ℝ g) y‖ ≤ B)
    (hA₀ : 0 ≤ A) (hB₀ : 0 ≤ B) (ht : 0 < t) (hδ : 0 < δ) (hv : ‖v‖ ≤ M)
    (hseg : ∀ w : ℝ × ℝ × ℝ, ‖w‖ ≤ δ → segment ℝ x (x + t • (v + w)) ⊆ W) :
    ‖fderiv ℝ g x‖ ≤ (2 * A / t + B * (M + δ) ^ 2 * t) * 2 / δ := by
  have hd : ∀ w : ℝ × ℝ × ℝ, ‖w‖ ≤ δ →
      ‖fderiv ℝ g x (v + w)‖ ≤ 2 * A / t + B * (M + δ) ^ 2 * t :=
    fun w hw => s_directional_bound hs hA hB hB₀ ht
      ((norm_add_le _ _).trans (add_le_add hv hw)) (hseg w hw)
  refine ContinuousLinearMap.opNorm_le_of_unit_norm (by positivity) fun z hz => ?_
  have h1 := hd (δ • z) (by rw [norm_smul, hz, mul_one, Real.norm_eq_abs, abs_of_pos hδ])
  have h0 := hd 0 (by rw [norm_zero]; exact hδ.le)
  have h2 := (norm_sub_le _ _).trans (add_le_add h1 h0)
  rw [add_zero, ← map_sub, add_sub_cancel_left, map_smul, norm_smul, Real.norm_eq_abs,
    abs_of_pos hδ] at h2
  rw [le_div_iff₀ hδ]
  linarith only [h2]

/-- The cone condition of the coordinate strips: move inwards in `r`. -/
theorem strip_cone {τ : ℝ} {x : ℝ × ℝ × ℝ} (hx : x ∈ strip τ) :
    ∃ v : ℝ × ℝ × ℝ, ‖v‖ ≤ 1 ∧ ∀ w : ℝ × ℝ × ℝ, ‖w‖ ≤ 1 / 4 → ∀ t ∈ Icc 0 (τ / 4),
      segment ℝ x (x + t • (v + w)) ⊆ strip τ := by
  have hconv : Convex ℝ (strip τ) := (convex_Icc 0 τ).prod convex_univ
  have hw1 : ∀ w : ℝ × ℝ × ℝ, ‖w‖ ≤ 1 / 4 → -(1 / 4) ≤ w.1 ∧ w.1 ≤ 1 / 4 := by
    intro w hw
    have := norm_fst_le w
    rw [Real.norm_eq_abs] at this
    exact abs_le.mp (this.trans hw)
  have hx1 := hx.1
  by_cases h : x.1 ≤ τ / 2
  · refine ⟨(1, 0, 0), by simp [Prod.norm_def], fun w hw t ht => hconv.segment_subset hx ?_⟩
    obtain ⟨w1, w2⟩ := hw1 w hw
    have p1 : 0 ≤ t * (1 + w.1) := mul_nonneg ht.1 (by linarith)
    have p2 : t * (1 + w.1) ≤ τ / 4 * (5 / 4) := by nlinarith [ht.1, ht.2]
    refine ⟨⟨?_, ?_⟩, trivial⟩ <;> simp <;> nlinarith [hx1.1]
  · push Not at h
    refine ⟨(-1, 0, 0), by simp [Prod.norm_def], fun w hw t ht => hconv.segment_subset hx ?_⟩
    obtain ⟨w1, w2⟩ := hw1 w hw
    have p1 : 0 ≤ t * (1 - w.1) := mul_nonneg ht.1 (by linarith)
    have p2 : t * (1 - w.1) ≤ τ / 4 * (5 / 4) := by nlinarith [ht.1, ht.2]
    refine ⟨⟨?_, ?_⟩, trivial⟩ <;> simp <;> nlinarith [hx1.2]

variable {a b c ε' : ℝ} {F : ℝ → ℝ}

/-- Difference quotient at step `F ^ (a - b)`. At `F = 0` send the step to zero. -/
theorem s_interpolate (hε' : 0 < ε') (hf : SRapid F) (hg : ∀ y ∈ strip ε', ContDiffAt ℝ ∞ g y)
    (hb : 0 < b) (hab : b < a) (hbc : 2 * b ≤ a + c)
    (h₁ : SBound F a g) (h₂ : SBound F c (fderiv ℝ (fderiv ℝ g))) :
    SBound F b (fderiv ℝ g) := by
  obtain ⟨A, hA, ha⟩ := h₁
  obtain ⟨B, hB, hB'⟩ := h₂
  have hM : (0 : ℝ) < 1 := one_pos
  have hδ : (0 : ℝ) < 1 / 4 := by norm_num
  refine ⟨(2 * A + B * (1 + 1 / 4) ^ 2) * 2 / (1 / 4), by positivity, ?_⟩
  filter_upwards [self_mem_nhdsWithin, Ioo_mem_nhdsGT hε', ha, hB', hf.mesh (sub_pos.mpr hab),
    hf.le_one, hf.nonneg]
    with τ (hτ : 0 < τ) hτε ha' hb' hmesh hle hF
  intro x hx
  obtain ⟨v, hv, hdir⟩ := strip_cone hx
  have hsτ : ∀ y ∈ strip τ, ContDiffAt ℝ ∞ g y := fun y hy => hg y (strip_mono' hτε.2.le hy)
  have haux : ∀ t ∈ Ioc 0 (τ / 4), ‖fderiv ℝ g x‖ ≤
      (2 * (A * F τ ^ a) / t + (B * F τ ^ c) * (1 + 1 / 4) ^ 2 * t) * 2 / (1 / 4) :=
    fun t ht => s_derivative_bound hsτ ha' hb' (by positivity) (by positivity) ht.1 hδ hv
      fun w hw => hdir w hw t ⟨ht.1.le, ht.2⟩
  rcases hF.eq_or_lt with hz | hp
  · rw [← hz, Real.zero_rpow hb.ne', mul_zero]
    have ha0 := (hb.trans hab).ne'
    have hlim : Tendsto (fun t : ℝ => ((B * F τ ^ c) * (1 + 1 / 4) ^ 2 * t) * 2 / (1 / 4))
        (𝓝[>] (0 : ℝ)) (𝓝 0) := by
      have ht : ContinuousAt (fun t : ℝ => ((B * F τ ^ c) * (1 + 1 / 4) ^ 2 * t) * 2 / (1 / 4))
          0 := by fun_prop
      simpa [ContinuousWithinAt] using ht.continuousWithinAt (s := Ioi 0)
    refine le_of_tendsto_of_tendsto tendsto_const_nhds hlim ?_
    filter_upwards [self_mem_nhdsWithin, mem_nhdsWithin_of_mem_nhds
      (gt_mem_nhds (show 0 < τ / 4 by positivity))] with t ht (ht' : t < τ / 4)
    have he := haux t ⟨ht, ht'.le⟩
    rw [show F τ ^ a = 0 by rw [← hz, Real.zero_rpow ha0], mul_zero, mul_zero, zero_div,
      zero_add] at he
    exact he
  have hpow : F τ ^ a / F τ ^ (a - b) = F τ ^ b := by
    rw [← Real.rpow_sub hp, sub_sub_cancel]
  have hpow' : F τ ^ c * F τ ^ (a - b) ≤ F τ ^ b := by
    rw [← Real.rpow_add hp]
    exact Real.rpow_le_rpow_of_exponent_ge hp hle (by linarith)
  refine (haux _ ⟨Real.rpow_pos_of_pos hp _, hmesh⟩).trans ?_
  calc _ = (2 * A * (F τ ^ a / F τ ^ (a - b)) +
        B * (1 + 1 / 4) ^ 2 * (F τ ^ c * F τ ^ (a - b))) * 2 / (1 / 4) := by ring
    _ ≤ (2 * A * F τ ^ b + B * (1 + 1 / 4) ^ 2 * F τ ^ b) * 2 / (1 / 4) := by
        rw [hpow]; gcongr
    _ = _ := by ring

theorem s_exponent_step (n : ℕ) (ha : 0 < a) :
    2 * (a * ((n + 1 : ℕ) : ℝ) / (((n + 1 : ℕ) : ℝ) + 2)) ≤
      a + (a * n / (n + 2)) * n / (n + 2) := by
  push_cast
  field_simp
  linarith

/-- At stage `n` the first derivative retains at least `n / (n + 2)` of the exponent. -/
theorem s_bootstrap (hε' : 0 < ε') (hf : SRapid F) (n : ℕ) :
    ∀ {E : Type} [NormedAddCommGroup E] [NormedSpace ℝ E] {g : ℝ × ℝ × ℝ → E}
      {a : ℝ}, 0 ≤ a → Good ε' g → SBound F a g →
        SBound F (a * n / (n + 2)) (fderiv ℝ g) := by
  induction n with
  | zero =>
    intro E _ _ g a _ hg _
    simp only [Nat.cast_zero, mul_zero, zero_div]
    exact hg.fderiv.bound_zero hε' F
  | succ n ih =>
    intro E _ _ g a ha hg hb
    rcases ha.eq_or_lt with rfl | hp
    · rw [zero_mul, zero_div]
      exact hg.fderiv.bound_zero hε' F
    have h1 := ih ha hg hb
    have h2 := ih (by positivity) hg.fderiv h1
    exact s_interpolate hε' hf hg.1 (by positivity)
      (by rw [div_lt_iff₀ (by positivity)]; linarith) (s_exponent_step n hp) hb h2

theorem s_fderiv_order (hε' : 0 < ε') (hf : SRapid F) (hg : Good ε' g)
    (hg' : SOrder F a g) : SOrder F a (fderiv ℝ g) := by
  intro b hb hba
  obtain ⟨c, hbc, hca⟩ := exists_between hba
  obtain ⟨n, hn⟩ := exists_nat_gt (2 * b / (c - b))
  rw [div_lt_iff₀ (sub_pos.mpr hbc)] at hn
  have hc := hb.trans hbc
  exact (s_bootstrap hε' hf n hc.le hg (hg' c hc hca)).weaken hf hb.le (by
    rw [le_div_iff₀ (by positivity)]; linarith)

/-- Smooth functions with an order-zero bound up to small losses have the same bound in
each fixed derivative norm. -/
theorem s_jets (hε' : 0 < ε') (hf : SRapid F) (j : ℕ) :
    ∀ {E : Type} [NormedAddCommGroup E] [NormedSpace ℝ E] {g : ℝ × ℝ × ℝ → E},
      Good ε' g → SOrder F a g → SOrder F a (iteratedFDeriv ℝ j g) := by
  induction j with
  | zero =>
    intro E _ _ g _ hg
    simpa only [SOrder, SBound, norm_iteratedFDeriv_zero] using hg
  | succ j ih =>
    intro E _ _ g hg hg'
    simpa only [SOrder, SBound, norm_iteratedFDeriv_fderiv] using
      ih hg.fderiv (s_fderiv_order hε' hf hg hg')

/-- Finitely many orders at once. -/
theorem s_jets_upto (hf : SRapid F) (hbd : ∀ i : ℕ, SBound F a (iteratedFDeriv ℝ i g))
    (j : ℕ) : ∃ L ≥ 0, ∀ᶠ τ in 𝓝[>] (0 : ℝ), ∀ y ∈ strip τ, ∀ i ≤ j,
      ‖iteratedFDeriv ℝ i g y‖ ≤ L * F τ ^ a := by
  induction j with
  | zero =>
    obtain ⟨L, hL, h⟩ := hbd 0
    refine ⟨L, hL, ?_⟩
    filter_upwards [h] with τ hτ y hy i hi
    rw [Nat.le_zero.mp hi]
    exact hτ y hy
  | succ j ih =>
    obtain ⟨L₁, hL₁, h₁⟩ := ih
    obtain ⟨L₂, hL₂, h₂⟩ := hbd (j + 1)
    refine ⟨max L₁ L₂, le_max_of_le_left hL₁, ?_⟩
    filter_upwards [h₁, h₂, hf.nonneg] with τ hτ₁ hτ₂ hF0 y hy i hi
    have hF : 0 ≤ F τ ^ a := Real.rpow_nonneg hF0 a
    rcases Nat.lt_succ_iff_lt_or_eq.mp (Nat.lt_succ_of_le hi) with hlt | heq
    · exact (hτ₁ y hy i (Nat.lt_succ_iff.mp hlt)).trans
        (mul_le_mul_of_nonneg_right (le_max_left _ _) hF)
    · subst heq
      exact (hτ₂ y hy).trans (mul_le_mul_of_nonneg_right (le_max_right _ _) hF)

end Interp

/-! ### C.2 -/

/-- Slab maxima are nonnegative. -/
public theorem F_nonneg_of_valid (d : FlatCollar) (hd : d.Valid) :
    ∀ τ ∈ Ioc 0 d.ε, 0 ≤ d.F τ := by
  intro τ hτ
  obtain ⟨x, -, hx⟩ := (hd.maximum τ hτ).1
  rw [← hx]
  exact norm_nonneg _

/-- The slab sizes of a valid collar are rapid. -/
theorem srapid_of_valid (d : FlatCollar) (hd : d.Valid) : SRapid d.F := by
  have hε := hd.width
  refine ⟨?_, fun n => ?_⟩
  · filter_upwards [Ioo_mem_nhdsGT hε] with τ hτ
    obtain ⟨x, -, hx⟩ := (hd.maximum τ ⟨hτ.1, hτ.2.le⟩).1
    rw [← hx]; exact norm_nonneg _
  · obtain ⟨C, hC, h⟩ := departure_flat_of_valid d hd (n + 1)
    filter_upwards [Ioo_mem_nhdsGT hε, Ioo_mem_nhdsGT (inv_pos.mpr hC)] with τ hτ hτC
    have h1 := h τ ⟨hτ.1, hτ.2.le⟩
    have hCτ : C * τ ≤ 1 :=
      calc C * τ ≤ C * C⁻¹ := mul_le_mul_of_nonneg_left hτC.2.le hC.le
        _ = 1 := mul_inv_cancel₀ hC.ne'
    calc d.F τ ≤ C * τ ^ (n + 1) := h1
      _ = (C * τ) * τ ^ n := by ring
      _ ≤ 1 * τ ^ n := mul_le_mul_of_nonneg_right hCτ (pow_nonneg hτ.1.le n)
      _ = τ ^ n := one_mul _

/-- C.2 for a valid collar. -/
public theorem departure_bound_of_valid (d : FlatCollar) (hd : d.Valid) :
    d.VectorBound 1 d.departure := by
  intro i
  have hε := hd.width
  have hε2 : 0 < d.ε / 2 := by linarith
  have hV := hd.frontier.band.label.isOpen
  have hf : ContDiffOn ℝ ∞ (fun x => ((d.departure x i : ℝ) : ℂ)) d.V :=
    Complex.ofRealCLM.contDiff.comp_contDiffOn
      ((EuclideanSpace.proj i : E3 →L[ℝ] ℝ).contDiff.comp_contDiffOn (departure_smooth d hd))
  set g : ℝ × ℝ × ℝ → ℂ := fun y => ((d.departure (d.χ y) i : ℝ) : ℂ) with hgdef
  have hgs : ∀ y ∈ strip (d.ε / 2), ContDiffAt ℝ ∞ g y := fun y hy =>
    contDiffAt_comp_chart d hd hV hd.sub hf (mem_box_of_strip d hd (by linarith) hy)
  have hgood : Good (d.ε / 2) g := ⟨hgs, fun j => chart_bound d hd hV hd.sub hf j⟩
  have hr := srapid_of_valid d hd
  have h0 : SBound d.F 1 g := by
    refine ⟨1, zero_le_one, ?_⟩
    filter_upwards [Ioo_mem_nhdsGT hε] with τ hτ y hy
    rw [Real.rpow_one, one_mul]
    have hmax := (hd.maximum τ ⟨hτ.1, hτ.2.le⟩).2 ⟨d.χ y, ⟨y, hy, rfl⟩, rfl⟩
    calc ‖g y‖ = |d.departure (d.χ y) i| := by simp [hgdef]
      _ ≤ ‖d.departure (d.χ y)‖ := by
          have := PiLp.norm_apply_le (d.departure (d.χ y)) i
          rwa [Real.norm_eq_abs] at this
      _ ≤ d.F τ := hmax
  have hjets : ∀ j, SOrder d.F 1 (iteratedFDeriv ℝ j g) :=
    fun j => s_jets hε2 hr j hgood (h0.order hr)
  refine ⟨⟨d.ε / 2, ⟨hε2, by linarith⟩, ?_⟩, ?_⟩
  · rintro _ rfl y hy
    exact hgs y hy
  · intro j γ h0' h1 _
    obtain ⟨L, hL, hev⟩ := s_jets_upto hr (fun i => hjets i (1 - γ) (by linarith) (by linarith)) j
    obtain ⟨u, hu, hsub⟩ := mem_nhdsGT_iff_exists_Ioo_subset.mp hev
    refine ⟨L + 1, by linarith, min (u / 2) d.ε, ⟨lt_min (by linarith [hu.out]) hε,
      min_le_right _ _⟩, ?_⟩
    rintro τ hτ _ rfl y hy k hk
    have hτu : τ ∈ Ioo 0 u := ⟨hτ.1, by linarith [hτ.2.trans (min_le_left _ _), hu.out]⟩
    have hFτ : 0 ≤ d.F τ ^ (1 - γ) := by
      have := F_nonneg_of_valid d hd τ ⟨hτ.1, hτ.2.trans (min_le_right _ _)⟩
      positivity
    exact (hsub hτu y hy k hk).trans (mul_le_mul_of_nonneg_right (by linarith) hFτ)

/-- Interpolation for one signal (the argument of C.2): smooth with bounded derivatives on the
half strip, and of size `F^{1-γ}` on short strips for every `γ`, gives `𝔏`. -/
public theorem bound_one_of_order (d : FlatCollar) (hd : d.Valid) {g : Signal}
    (hgs : ∀ y ∈ strip (d.ε / 2), ContDiffAt ℝ ∞ g y)
    (hgb : ∀ j : ℕ, ∃ C : ℝ, ∀ y ∈ strip (d.ε / 2), ‖iteratedFDeriv ℝ j g y‖ ≤ C)
    (h0 : ∀ γ ∈ Ioo (0 : ℝ) 1, ∃ C : ℝ, ∃ η > 0, ∀ τ ∈ Ioc 0 η, ∀ y ∈ strip τ,
      ‖g y‖ ≤ C * d.F τ ^ (1 - γ)) :
    d.Bound 1 {g} := by
  have hε := hd.width
  have hε2 : 0 < d.ε / 2 := by linarith
  have hgood : Good (d.ε / 2) g := ⟨hgs, hgb⟩
  have hr := srapid_of_valid d hd
  have hord : SOrder d.F 1 g := by
    intro b hb hb1
    obtain ⟨C, η, hη, h⟩ := h0 (1 - b) ⟨by linarith, by linarith⟩
    refine ⟨max C 0, le_max_right _ _, ?_⟩
    filter_upwards [Ioo_mem_nhdsGT hη, Ioo_mem_nhdsGT hε] with τ hτ hτε y hy
    have hF : 0 ≤ d.F τ ^ b := Real.rpow_nonneg (F_nonneg_of_valid d hd τ ⟨hτε.1, hτε.2.le⟩) b
    have := h τ ⟨hτ.1, hτ.2.le⟩ y hy
    rw [show (1 : ℝ) - (1 - b) = b by ring] at this
    exact this.trans (mul_le_mul_of_nonneg_right (le_max_left _ _) hF)
  have hjets : ∀ j, SOrder d.F 1 (iteratedFDeriv ℝ j g) :=
    fun j => s_jets hε2 hr j hgood hord
  refine ⟨⟨d.ε / 2, ⟨hε2, by linarith⟩, ?_⟩, ?_⟩
  · rintro _ rfl y hy
    exact hgs y hy
  · intro j γ h0' h1 _
    obtain ⟨L, hL, hev⟩ := s_jets_upto hr (fun i => hjets i (1 - γ) (by linarith) (by linarith)) j
    obtain ⟨u, hu, hsub⟩ := mem_nhdsGT_iff_exists_Ioo_subset.mp hev
    refine ⟨L + 1, by linarith, min (u / 2) d.ε, ⟨lt_min (by linarith [hu.out]) hε,
      min_le_right _ _⟩, ?_⟩
    rintro τ hτ _ rfl y hy k hk
    have hτu : τ ∈ Ioo 0 u := ⟨hτ.1, by linarith [hτ.2.trans (min_le_left _ _), hu.out]⟩
    have hFτ : 0 ≤ d.F τ ^ (1 - γ) := by
      have := F_nonneg_of_valid d hd τ ⟨hτ.1, hτ.2.trans (min_le_right _ _)⟩
      positivity
    exact (hsub hτu y hy k hk).trans (mul_le_mul_of_nonneg_right (by linarith) hFτ)

/-! ### Interpolation for uniform families

The same argument with the constants uniform over an index type: rules 3 and 6 apply it to
families of signals. -/

section Fam

variable {ι : Type}

/-- Uniform estimate for a family on short strips with exponent `a`. -/
def FBound (F : ℝ → ℝ) (a : ℝ) {E : Type} [NormedAddCommGroup E]
    (g : ι → ℝ × ℝ × ℝ → E) : Prop :=
  ∃ L ≥ 0, ∀ᶠ τ in 𝓝[>] (0 : ℝ), ∀ q, ∀ y ∈ strip τ, ‖g q y‖ ≤ L * F τ ^ a

/-- The family estimate up to any positive loss of exponent. -/
def FOrder (F : ℝ → ℝ) (a : ℝ) {E : Type} [NormedAddCommGroup E]
    (g : ι → ℝ × ℝ × ℝ → E) : Prop :=
  ∀ b : ℝ, 0 < b → b < a → FBound F b g

/-- A family, smooth on the strip of width `ε'`, with each derivative uniformly bounded on
short strips. -/
def FGood (ε' : ℝ) {E : Type} [NormedAddCommGroup E] [NormedSpace ℝ E]
    (g : ι → ℝ × ℝ × ℝ → E) : Prop :=
  (∀ q, ∀ y ∈ strip ε', ContDiffAt ℝ ∞ (g q) y) ∧
    ∀ j : ℕ, ∃ C : ℝ, ∀ᶠ τ in 𝓝[>] (0 : ℝ), ∀ q, ∀ y ∈ strip τ,
      ‖iteratedFDeriv ℝ j (g q) y‖ ≤ C

variable {E : Type} [NormedAddCommGroup E] [NormedSpace ℝ E] {g : ι → ℝ × ℝ × ℝ → E}

theorem FGood.fderiv {ε' : ℝ} (h : FGood ε' g) : FGood ε' (fun q => fderiv ℝ (g q)) := by
  refine ⟨fun q y hy => (h.1 q y hy).fderiv_right (by simp), fun j => ?_⟩
  obtain ⟨C, hC⟩ := h.2 (j + 1)
  refine ⟨C, ?_⟩
  filter_upwards [hC] with τ hτ q y hy
  rw [norm_iteratedFDeriv_fderiv]
  exact hτ q y hy

theorem FGood.bound_zero {ε' : ℝ} (_hε' : 0 < ε') (F : ℝ → ℝ) (h : FGood ε' g) :
    FBound F 0 g := by
  obtain ⟨C, hC⟩ := h.2 0
  refine ⟨max C 0, le_max_right _ _, ?_⟩
  filter_upwards [hC] with τ hτ q y hy
  rw [Real.rpow_zero, mul_one]
  have := hτ q y hy
  rw [norm_iteratedFDeriv_zero] at this
  exact this.trans (le_max_left _ _)

omit [NormedSpace ℝ E] in
theorem FBound.weaken {F : ℝ → ℝ} {a b : ℝ} (h : FBound F a g) (hf : SRapid F) (hb : 0 ≤ b)
    (hab : b ≤ a) : FBound F b g := by
  obtain ⟨L, hL, h⟩ := h
  refine ⟨L, hL, ?_⟩
  filter_upwards [h, hf.le_one, hf.nonneg] with τ he hτ h0
  exact fun q x hx => (he q _ hx).trans (mul_le_mul_of_nonneg_left
    (Real.rpow_le_rpow_of_exponent_ge' h0 hτ hb hab) hL)

variable {a b c ε' : ℝ} {F : ℝ → ℝ}

theorem f_interpolate (hε' : 0 < ε') (hf : SRapid F)
    (hg : ∀ q, ∀ y ∈ strip ε', ContDiffAt ℝ ∞ (g q) y)
    (hb : 0 < b) (hab : b < a) (hbc : 2 * b ≤ a + c)
    (h₁ : FBound F a g) (h₂ : FBound F c (fun q => fderiv ℝ (fderiv ℝ (g q)))) :
    FBound F b (fun q => fderiv ℝ (g q)) := by
  obtain ⟨A, hA, ha⟩ := h₁
  obtain ⟨B, hB, hB'⟩ := h₂
  have hδ : (0 : ℝ) < 1 / 4 := by norm_num
  refine ⟨(2 * A + B * (1 + 1 / 4) ^ 2) * 2 / (1 / 4), by positivity, ?_⟩
  filter_upwards [self_mem_nhdsWithin, Ioo_mem_nhdsGT hε', ha, hB', hf.mesh (sub_pos.mpr hab),
    hf.le_one, hf.nonneg]
    with τ (hτ : 0 < τ) hτε ha' hb' hmesh hle hF
  intro q x hx
  show ‖fderiv ℝ (g q) x‖ ≤ _
  obtain ⟨v, hv, hdir⟩ := strip_cone hx
  have hsτ : ∀ y ∈ strip τ, ContDiffAt ℝ ∞ (g q) y := fun y hy =>
    hg q y (strip_mono' hτε.2.le hy)
  have haux : ∀ t ∈ Ioc 0 (τ / 4), ‖fderiv ℝ (g q) x‖ ≤
      (2 * (A * F τ ^ a) / t + (B * F τ ^ c) * (1 + 1 / 4) ^ 2 * t) * 2 / (1 / 4) :=
    fun t ht => s_derivative_bound hsτ (ha' q) (hb' q) (by positivity) (by positivity) ht.1 hδ hv
      fun w hw => hdir w hw t ⟨ht.1.le, ht.2⟩
  rcases hF.eq_or_lt with hz | hp
  · rw [← hz, Real.zero_rpow hb.ne', mul_zero]
    have ha0 := (hb.trans hab).ne'
    have hlim : Tendsto (fun t : ℝ => ((B * F τ ^ c) * (1 + 1 / 4) ^ 2 * t) * 2 / (1 / 4))
        (𝓝[>] (0 : ℝ)) (𝓝 0) := by
      have ht : ContinuousAt (fun t : ℝ => ((B * F τ ^ c) * (1 + 1 / 4) ^ 2 * t) * 2 / (1 / 4))
          0 := by fun_prop
      simpa [ContinuousWithinAt] using ht.continuousWithinAt (s := Ioi 0)
    refine le_of_tendsto_of_tendsto tendsto_const_nhds hlim ?_
    filter_upwards [self_mem_nhdsWithin, mem_nhdsWithin_of_mem_nhds
      (gt_mem_nhds (show 0 < τ / 4 by positivity))] with t ht (ht' : t < τ / 4)
    have he := haux t ⟨ht, ht'.le⟩
    rw [show F τ ^ a = 0 by rw [← hz, Real.zero_rpow ha0], mul_zero, mul_zero, zero_div,
      zero_add] at he
    exact he
  have hpow : F τ ^ a / F τ ^ (a - b) = F τ ^ b := by
    rw [← Real.rpow_sub hp, sub_sub_cancel]
  have hpow' : F τ ^ c * F τ ^ (a - b) ≤ F τ ^ b := by
    rw [← Real.rpow_add hp]
    exact Real.rpow_le_rpow_of_exponent_ge hp hle (by linarith)
  refine (haux _ ⟨Real.rpow_pos_of_pos hp _, hmesh⟩).trans ?_
  calc _ = (2 * A * (F τ ^ a / F τ ^ (a - b)) +
        B * (1 + 1 / 4) ^ 2 * (F τ ^ c * F τ ^ (a - b))) * 2 / (1 / 4) := by ring
    _ ≤ (2 * A * F τ ^ b + B * (1 + 1 / 4) ^ 2 * F τ ^ b) * 2 / (1 / 4) := by
        rw [hpow]; gcongr
    _ = _ := by ring

theorem f_bootstrap (hε' : 0 < ε') (hf : SRapid F) (n : ℕ) :
    ∀ {E : Type} [NormedAddCommGroup E] [NormedSpace ℝ E] {g : ι → ℝ × ℝ × ℝ → E}
      {a : ℝ}, 0 ≤ a → FGood ε' g → FBound F a g →
        FBound F (a * n / (n + 2)) (fun q => fderiv ℝ (g q)) := by
  induction n with
  | zero =>
    intro E _ _ g a _ hg _
    simp only [Nat.cast_zero, mul_zero, zero_div]
    exact hg.fderiv.bound_zero hε' F
  | succ n ih =>
    intro E _ _ g a ha hg hb
    rcases ha.eq_or_lt with rfl | hp
    · rw [zero_mul, zero_div]
      exact hg.fderiv.bound_zero hε' F
    have h1 := ih ha hg hb
    have h2 := ih (by positivity) hg.fderiv h1
    exact f_interpolate hε' hf hg.1 (by positivity)
      (by rw [div_lt_iff₀ (by positivity)]; linarith) (s_exponent_step n hp) hb h2

theorem f_fderiv_order (hε' : 0 < ε') (hf : SRapid F) (hg : FGood ε' g)
    (hg' : FOrder F a g) : FOrder F a (fun q => fderiv ℝ (g q)) := by
  intro b hb hba
  obtain ⟨c, hbc, hca⟩ := exists_between hba
  obtain ⟨n, hn⟩ := exists_nat_gt (2 * b / (c - b))
  rw [div_lt_iff₀ (sub_pos.mpr hbc)] at hn
  have hc := hb.trans hbc
  exact (f_bootstrap hε' hf n hc.le hg (hg' c hc hca)).weaken hf hb.le (by
    rw [le_div_iff₀ (by positivity)]; linarith)

theorem f_jets (hε' : 0 < ε') (hf : SRapid F) (j : ℕ) :
    ∀ {E : Type} [NormedAddCommGroup E] [NormedSpace ℝ E] {g : ι → ℝ × ℝ × ℝ → E},
      FGood ε' g → FOrder F a g → FOrder F a (fun q => iteratedFDeriv ℝ j (g q)) := by
  induction j with
  | zero =>
    intro E _ _ g _ hg
    simpa only [FOrder, FBound, norm_iteratedFDeriv_zero] using hg
  | succ j ih =>
    intro E _ _ g hg hg'
    simpa only [FOrder, FBound, norm_iteratedFDeriv_fderiv] using
      ih hg.fderiv (f_fderiv_order hε' hf hg hg')

theorem f_jets_upto (hf : SRapid F) (hbd : ∀ l : ℕ, FBound F a (fun q => iteratedFDeriv ℝ l (g q)))
    (j : ℕ) : ∃ L ≥ 0, ∀ᶠ τ in 𝓝[>] (0 : ℝ), ∀ q, ∀ y ∈ strip τ, ∀ l ≤ j,
      ‖iteratedFDeriv ℝ l (g q) y‖ ≤ L * F τ ^ a := by
  induction j with
  | zero =>
    obtain ⟨L, hL, h⟩ := hbd 0
    refine ⟨L, hL, ?_⟩
    filter_upwards [h] with τ hτ q y hy l hl
    rw [Nat.le_zero.mp hl]
    exact hτ q y hy
  | succ j ih =>
    obtain ⟨L₁, hL₁, h₁⟩ := ih
    obtain ⟨L₂, hL₂, h₂⟩ := hbd (j + 1)
    refine ⟨max L₁ L₂, le_max_of_le_left hL₁, ?_⟩
    filter_upwards [h₁, h₂, hf.nonneg] with τ hτ₁ hτ₂ hF0 q y hy l hl
    have hF : 0 ≤ F τ ^ a := Real.rpow_nonneg hF0 a
    rcases Nat.lt_succ_iff_lt_or_eq.mp (Nat.lt_succ_of_le hl) with hlt | heq
    · exact (hτ₁ q y hy l (Nat.lt_succ_iff.mp hlt)).trans
        (mul_le_mul_of_nonneg_right (le_max_left _ _) hF)
    · subst heq
      exact (hτ₂ q y hy).trans (mul_le_mul_of_nonneg_right (le_max_right _ _) hF)

end Fam

/-- Interpolation for a uniform family of signals: uniformly smooth on a strip, each derivative
uniformly bounded on short strips, and of size `F^b` on short strips for every `b < k`,
gives the class of order `k`. -/
public theorem bound_of_family (d : FlatCollar) (hd : d.Valid) {k : ℝ} (S : Set Signal)
    {ε' : ℝ} (hε' : 0 < ε') (hε'ε : ε' ≤ d.ε)
    (hs : ∀ f ∈ S, ∀ y ∈ strip ε', ContDiffAt ℝ ∞ f y)
    (hb : ∀ j : ℕ, ∃ C : ℝ, ∃ η > 0, ∀ τ ∈ Ioc 0 η, ∀ f ∈ S, ∀ y ∈ strip τ,
      ‖iteratedFDeriv ℝ j f y‖ ≤ C)
    (h0 : ∀ b : ℝ, 0 < b → b < k → ∃ C : ℝ, ∃ η > 0, ∀ τ ∈ Ioc 0 η, ∀ f ∈ S, ∀ y ∈ strip τ,
      ‖f y‖ ≤ C * d.F τ ^ b) :
    d.Bound k S := by
  set g : S → Signal := fun f => f.1 with hgdef
  have hgood : FGood ε' g := ⟨fun q y hy => hs q.1 q.2 y hy, fun j => by
    obtain ⟨C, η, hη, hC⟩ := hb j
    refine ⟨C, ?_⟩
    filter_upwards [Ioo_mem_nhdsGT hη] with τ hτ q y hy
    exact hC τ ⟨hτ.1, hτ.2.le⟩ q.1 q.2 y hy⟩
  have hr := srapid_of_valid d hd
  have hε := hd.width
  have hord : FOrder d.F k g := by
    intro b hb0 hbk
    obtain ⟨C, η, hη, h⟩ := h0 b hb0 hbk
    refine ⟨max C 0, le_max_right _ _, ?_⟩
    filter_upwards [Ioo_mem_nhdsGT hη, Ioo_mem_nhdsGT hε] with τ hτ hτε q y hy
    have hF : 0 ≤ d.F τ ^ b := Real.rpow_nonneg (F_nonneg_of_valid d hd τ ⟨hτε.1, hτε.2.le⟩) b
    exact (h τ ⟨hτ.1, hτ.2.le⟩ q.1 q.2 y hy).trans
      (mul_le_mul_of_nonneg_right (le_max_left _ _) hF)
  have hjets : ∀ l, FOrder d.F k (fun q => iteratedFDeriv ℝ l (g q)) :=
    fun l => f_jets hε' hr l hgood hord
  refine ⟨⟨ε', ⟨hε', hε'ε⟩, fun f hf y hy => hs f hf y hy⟩, ?_⟩
  intro j γ h0' _ hγk
  obtain ⟨L, hL, hev⟩ := f_jets_upto hr (fun l => hjets l (k - γ) (by linarith) (by linarith)) j
  obtain ⟨u, hu, hsub⟩ := mem_nhdsGT_iff_exists_Ioo_subset.mp hev
  refine ⟨L + 1, by linarith, min (u / 2) d.ε, ⟨lt_min (by linarith [hu.out]) hε,
    min_le_right _ _⟩, ?_⟩
  intro τ hτ f hf y hy l hl
  have hτu : τ ∈ Ioo 0 u := ⟨hτ.1, by linarith [hτ.2.trans (min_le_left _ _), hu.out]⟩
  have hFτ : 0 ≤ d.F τ ^ (k - γ) := by
    have := F_nonneg_of_valid d hd τ ⟨hτ.1, hτ.2.trans (min_le_right _ _)⟩
    positivity
  exact (hsub hτu ⟨f, hf⟩ y hy l hl).trans (mul_le_mul_of_nonneg_right (by linarith) hFτ)

end QS.FlatCollar
