module

public import Mathlib.Analysis.Calculus.MeanValue
public import Mathlib.Analysis.Calculus.Taylor
public import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
public import Mathlib.Analysis.Complex.Trigonometric
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Inv

/-! Lane M321, B4.5 E2b: **elementary steps of cases (ii) and (iii)** (M280 B4.5_E2b §§3–4 and
§6, "Lean notes"). They do not depend on the collar, and are proved here for whoever proves the
body estimate (25) (`QS.FlatFixed.body`). None of them is used yet.

* `norm_one_sub_exp_ge`: `|1 - e^{ix}| ≥ (2/π)|x|` for `|x| ≤ π` (§4 Step 4);
* `two_point`: from `ϱ(l₁)u + w` and `ϱ(l₂)u + w` both `O(K)`, and `|ϱ(l₁) - ϱ(l₂)| ≥ c`, the
  bounds `|u| ≤ 2K/c` and `|w| ≤ K + |ϱ(l₁)| 2K/c` (§4 Steps 4–5, (E2b.1));
* `integrating_factor`: if `f' = a f + g` and `E' = a E` with `E(0) = 1`, then
  `|f(l) - E(l) f(0)| ≤ sup|E| sup|E⁻¹| sup|g| l` (§4 Step 1, the two amplitudes; also E1a Step 3);
* `flat_taylor`: a function on `[0, ε]` whose derivatives of order `≤ M` vanish at `0` is
  `O(ξ^{M+1})` (§4 Step 3: "Taylor's formula in `ψ` turns zero jet into `O_M(ξ^M)`");
* `absorb`: `V ≤ c V + K` with `c ≤ 1/2` gives `V ≤ 2K` (§3 Step 4). -/

public section

namespace QS.FlatFixedCases

open Set Real

/-- **Jordan's inequality for the chord** (B4.5_E2b §4 Step 4): `|1 - e^{ix}| ≥ (2/π)|x|` for
`|x| ≤ π`. -/
theorem norm_one_sub_exp_ge {x : ℝ} (hx : |x| ≤ π) :
    2 / π * |x| ≤ ‖1 - Complex.exp (Complex.I * x)‖ := by
  rw [norm_sub_rev, Complex.norm_exp_I_mul_ofReal_sub_one, norm_mul, Real.norm_eq_abs,
    Real.norm_eq_abs, abs_two]
  have hpi := Real.pi_pos
  have hy : |x / 2| ≤ π / 2 := by rw [abs_div, abs_two]; linarith
  have key : 2 / π * |x / 2| ≤ |Real.sin (x / 2)| := by
    rcases le_total 0 (x / 2) with h | h
    · rw [abs_of_nonneg h] at hy ⊢
      have := Real.mul_le_sin h hy
      exact this.trans (le_abs_self _)
    · rw [abs_of_nonpos h] at hy ⊢
      have := Real.mul_le_sin (neg_nonneg.2 h) hy
      rw [Real.sin_neg] at this
      exact this.trans (neg_le_abs _)
  rw [abs_div, abs_two] at key
  nlinarith

/-- **Two points of the cut meridian** (B4.5_E2b §4 Steps 4–5). Two relations
`ϱ₁ u + w = O(K)`, `ϱ₂ u + w = O(K)` with `|ϱ₁ - ϱ₂| ≥ c > 0` bound `u` and `w`. -/
theorem two_point {ϱ₁ ϱ₂ u w : ℂ} {K c : ℝ} (hc : 0 < c) (h₁ : ‖ϱ₁ * u + w‖ ≤ K)
    (h₂ : ‖ϱ₂ * u + w‖ ≤ K) (hgap : c ≤ ‖ϱ₁ - ϱ₂‖) :
    ‖u‖ ≤ 2 * K / c ∧ ‖w‖ ≤ K + ‖ϱ₁‖ * (2 * K / c) := by
  have hdiff : (ϱ₁ - ϱ₂) * u = (ϱ₁ * u + w) - (ϱ₂ * u + w) := by ring
  have h3 : ‖(ϱ₁ - ϱ₂) * u‖ ≤ 2 * K := by
    rw [hdiff]; exact (norm_sub_le _ _).trans (by linarith)
  rw [norm_mul] at h3
  have hu : ‖u‖ ≤ 2 * K / c := by
    rw [le_div_iff₀ hc]
    nlinarith [norm_nonneg u]
  refine ⟨hu, ?_⟩
  have hw : w = (ϱ₁ * u + w) - ϱ₁ * u := by ring
  rw [hw]
  refine (norm_sub_le _ _).trans ?_
  rw [norm_mul]
  exact add_le_add h₁ (mul_le_mul_of_nonneg_left hu (norm_nonneg _))

/-- **The integrating factor** (B4.5_E2b §4 Step 1; B4.5_expansions §3 Step 3). If
`f' = a f + g` and `E' = a E` on `[0, l]` with `E(0) = 1`, `|E| ≤ B₁`, `|E⁻¹| ≤ B₂` and `|g| ≤ G`,
then `|f(t) - E(t) f(0)| ≤ B₁ B₂ G t` on `[0, l]`. -/
theorem integrating_factor {f E a g : ℝ → ℂ} {l B₁ B₂ G : ℝ}
    (hf : ∀ t ∈ Icc 0 l, HasDerivAt f (a t * f t + g t) t)
    (hE : ∀ t ∈ Icc 0 l, HasDerivAt E (a t * E t) t) (hE0 : E 0 = 1)
    (hEne : ∀ t ∈ Icc 0 l, E t ≠ 0) (hB₁ : ∀ t ∈ Icc 0 l, ‖E t‖ ≤ B₁)
    (hB₂ : ∀ t ∈ Icc 0 l, ‖(E t)⁻¹‖ ≤ B₂) (hG : ∀ t ∈ Icc 0 l, ‖g t‖ ≤ G) :
    ∀ t ∈ Icc 0 l, ‖f t - E t * f 0‖ ≤ B₁ * B₂ * G * t := by
  -- `w = f / E` has `w' = g / E`
  have hw : ∀ t ∈ Icc 0 l, HasDerivAt (fun s => f s * (E s)⁻¹) (g t * (E t)⁻¹) t := by
    intro t ht
    have hinv : HasDerivAt (fun s => (E s)⁻¹) (-(a t * E t) / (E t) ^ 2) t :=
      (hE t ht).inv (hEne t ht)
    have h := (hf t ht).mul hinv
    convert h using 1
    field_simp [hEne t ht]
    ring
  intro t ht
  have hsub : Icc 0 t ⊆ Icc 0 l := fun s hs => ⟨hs.1, hs.2.trans ht.2⟩
  have hbound : ∀ s ∈ Ico 0 t, ‖g s * (E s)⁻¹‖ ≤ G * B₂ := by
    intro s hs
    have hs' := hsub (Ico_subset_Icc_self hs)
    rw [norm_mul]
    exact mul_le_mul (hG s hs') (hB₂ s hs') (norm_nonneg _) ((norm_nonneg _).trans (hG s hs'))
  have hmv := norm_image_sub_le_of_norm_deriv_le_segment'
    (f := fun s => f s * (E s)⁻¹) (f' := fun s => g s * (E s)⁻¹)
    (fun s hs => (hw s (hsub hs)).hasDerivWithinAt) hbound t ⟨ht.1, le_rfl⟩
  have hw0 : f 0 * (E 0)⁻¹ = f 0 := by rw [hE0, inv_one, mul_one]
  rw [hw0, sub_zero] at hmv
  have hEt := hEne t ht
  have hid : f t - E t * f 0 = E t * (f t * (E t)⁻¹ - f 0) := by
    field_simp
  rw [hid, norm_mul]
  have hB₁0 : 0 ≤ B₁ := (norm_nonneg _).trans (hB₁ t ht)
  calc ‖E t‖ * ‖f t * (E t)⁻¹ - f 0‖ ≤ B₁ * (G * B₂ * t) :=
        mul_le_mul (hB₁ t ht) hmv (norm_nonneg _) hB₁0
    _ = B₁ * B₂ * G * t := by ring

/-- **A flat function is small** (B4.5_E2b §4 Step 3): if the derivatives of order `≤ M` of `f`
vanish at `0`, then `|f(ξ)| ≤ C ξ^{M+1}/M!` on `[0, ε]`, with `C` a bound of the next
derivative. -/
theorem flat_taylor {F : Type*} [NormedAddCommGroup F] [NormedSpace ℝ F] {f : ℝ → F} {ε C : ℝ}
    {M : ℕ} (hf : ContDiffOn ℝ (M + 1) f (Icc 0 ε))
    (h0 : ∀ k ≤ M, iteratedDerivWithin k f (Icc 0 ε) 0 = 0)
    (hC : ∀ y ∈ Icc 0 ε, ‖iteratedDerivWithin (M + 1) f (Icc 0 ε) y‖ ≤ C) :
    ∀ ξ ∈ Icc 0 ε, ‖f ξ‖ ≤ C * ξ ^ (M + 1) / M.factorial := by
  intro ξ hξ
  have h := taylor_mean_remainder_bound hf hξ hC
  have hT : taylorWithinEval f M (Icc 0 ε) 0 ξ = 0 := by
    rw [taylor_within_apply]
    refine Finset.sum_eq_zero fun k hk => ?_
    rw [h0 k (Nat.lt_succ_iff.1 (Finset.mem_range.1 hk)), smul_zero]
  rwa [hT, sub_zero, sub_zero] at h

/-- **Absorption** (B4.5_E2b §3 Step 4). -/
theorem absorb {V c K : ℝ} (hc : c ≤ 1 / 2) (hV : 0 ≤ V) (h : V ≤ c * V + K) : V ≤ 2 * K := by
  nlinarith

end QS.FlatFixedCases

end
