module

public import QS.Proofs.CoreBinormalTop
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

/-! Propagation along magnetic lines, X154/rank_one (16), last paragraph (lane M256,
companion 38).

With `E_t = inside U Γ s t` and `M` a bound of `j⁵(X, Y)` on `E_t`:

* `HasMagneticLines`: for small `t`, every point of `E_t` starts a forward line of `B` that stays
  in `E_t` for any prescribed time.
* `HasDriftPair e g f`: `De = g + o(M)`, `Dg = o(M)` and `g = f + o(M)`, `D = B·∇`. In the
  source `e = topCoeff U L N`, `g = f_* = traceCoeff V L N` and `f = topCoeff V L N`.
* `traceCoeff Y L N = L·(∇³ΔY)(N, N, N)`, the source's trace `f_*`.

Proved here:
* `abs_topCoeff_le`: `|topCoeff Z L N| ≤ 729 j⁵(X, Y)` for unit `L`, `N` and `Z ∈ {X, Y}`.
* `small_of_drift`: the integration step. With `|e| ≤ C₀ M`, integrating `De = g + o(M)` along a
  line for time `T` and `Dg = o(M)` give `T |g| ≤ 2 C₀ M + o_T(M)`; take `T` large, then the
  sublevel small. Hence `f = o(M)`. -/

public section

namespace QS.CoreBinormal

open scoped ContDiff Topology
open Filter Set QS.CoreVariation

/-- Forward magnetic lines in small sublevels: each point of `E_t` starts a line of `B` staying in
`E_t` on `[0, T]`, for every `T ≥ 0`. -/
@[expose] def HasMagneticLines (U Γ : Set E3) (s : E3 → ℝ) (I : Set ℝ) (B : E3 → E3) : Prop :=
  ∃ t₀ ∈ I, ∀ t ∈ I, t ≤ t₀ → ∀ y ∈ inside U Γ s t, ∀ T : ℝ, 0 ≤ T →
    ∃ γ : ℝ → E3, γ 0 = y ∧ ∀ τ ∈ Icc 0 T,
      γ τ ∈ inside U Γ s t ∧ HasDerivWithinAt γ (B (γ τ)) (Icc 0 T) τ

/-- The drift relations of X154/rank_one (16): `De = g + o(M)`, `Dg = o(M)`, `g = f + o(M)`. -/
@[expose] def HasDriftPair (U Γ : Set E3) (s : E3 → ℝ) (I : Set ℝ) (X Y B : E3 → E3)
    (e g f : E3 → ℝ) : Prop :=
  ∀ η : ℝ, 0 < η → ∃ t₀ ∈ I, ∀ t ∈ I, t ≤ t₀ → ∀ M : ℝ,
    (∀ z ∈ inside U Γ s t, jetNorm 5 X Y z ≤ M) → ∀ y ∈ inside U Γ s t,
      |fderiv ℝ e y (B y) - g y| ≤ η * M ∧ |fderiv ℝ g y (B y)| ≤ η * M ∧
        |g y - f y| ≤ η * M

/-- The trace `f_* = L·(∇³ΔY)(N, N, N)` of X154/rank_one (16). -/
@[expose] noncomputable def traceCoeff (Y L N : E3 → E3) (y : E3) : ℝ :=
  ∑ k : Fin 3, ∑ l : Fin 3 → Fin 3, ∑ i : Fin 3,
    L y k * (∏ j, N y (l j)) * pds (List.ofFn l ++ [i, i]) (comp Y k) y

/-- The top coefficient of either field is bounded by the fifth jet. -/
theorem abs_topCoeff_le {X Y Z L N : E3 → E3} (hL : ∀ y, ‖L y‖ ≤ 1) (hN : ∀ y, ‖N y‖ ≤ 1)
    (hZ : ∀ k : Fin 3, ∃ k' : Fin 3 ⊕ Fin 3, comp Z k = pairComp X Y k') (y : E3) :
    |topCoeff Z L N y| ≤ 729 * jetNorm 5 X Y y := by
  have hterm : ∀ k : Fin 3, ∀ l : Fin 5 → Fin 3,
      |L y k * (∏ j, N y (l j)) * pds (List.ofFn l) (comp Z k) y| ≤ jetNorm 5 X Y y := by
    intro k l
    obtain ⟨k', hk'⟩ := hZ k
    have hp := abs_pds_le_jetNorm (X := X) (Y := Y) (j := 5) (List.ofFn l) (by simp) k' y
    rw [← hk'] at hp
    have hprod : |∏ j, N y (l j)| ≤ 1 := by
      rw [Finset.abs_prod]
      exact Finset.prod_le_one₀ (fun j _ => abs_nonneg _) fun j _ => abs_apply_le_one (hN y) _
    rw [abs_mul, abs_mul]
    calc |L y k| * |∏ j, N y (l j)| * |pds (List.ofFn l) (comp Z k) y|
        ≤ 1 * 1 * jetNorm 5 X Y y := by
          apply mul_le_mul (mul_le_mul (abs_apply_le_one (hL y) k) hprod (abs_nonneg _)
            zero_le_one) hp (abs_nonneg _) (by norm_num)
      _ = jetNorm 5 X Y y := by ring
  unfold topCoeff
  calc _ ≤ ∑ k : Fin 3, ∑ l : Fin 5 → Fin 3,
        |L y k * (∏ j, N y (l j)) * pds (List.ofFn l) (comp Z k) y| :=
        (Finset.abs_sum_le_sum_abs _ _).trans
          (Finset.sum_le_sum fun k _ => Finset.abs_sum_le_sum_abs _ _)
    _ ≤ ∑ _k : Fin 3, ∑ _l : Fin 5 → Fin 3, jetNorm 5 X Y y :=
        Finset.sum_le_sum fun k _ => Finset.sum_le_sum fun l _ => hterm k l
    _ = 729 * jetNorm 5 X Y y := by
        simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, Fintype.card_fun,
          nsmul_eq_mul]
        push_cast
        ring

variable {U Γ : Set E3} {s : E3 → ℝ} {I : Set ℝ}

/-- **Integration along magnetic lines** (X154/rank_one (16), last paragraph). If `|e| ≤ C₀ M`,
`De = g + o(M)`, `Dg = o(M)` and `g = f + o(M)` on small sublevels with forward magnetic lines,
then `f = o(M)`. -/
theorem small_of_drift {W : Set E3} {X Y B : E3 → E3} {e g f : E3 → ℝ} {C₀ : ℝ}
    (hW : IsOpen W) (hΓW : Γ ⊆ W) (he : DifferentiableOn ℝ e W) (hg : DifferentiableOn ℝ g W)
    (hshrink : ∀ W : Set E3, IsOpen W → Γ ⊆ W → ∃ t ∈ I, inside U Γ s t ⊆ W)
    (hlines : HasMagneticLines U Γ s I B) (hC₀ : 0 ≤ C₀)
    (hbd : ∀ y, |e y| ≤ C₀ * jetNorm 5 X Y y) (hdrift : HasDriftPair U Γ s I X Y B e g f) :
    ∀ η : ℝ, 0 < η → ∃ t₀ ∈ I, ∀ t ∈ I, t ≤ t₀ → ∀ M : ℝ,
      (∀ z ∈ inside U Γ s t, jetNorm 5 X Y z ≤ M) → ∀ y ∈ inside U Γ s t, |f y| ≤ η * M := by
  intro η hη
  obtain ⟨T, hT_def⟩ : ∃ T : ℝ, T = 6 * (C₀ + 1) / η := ⟨_, rfl⟩
  have hT : 0 < T := by rw [hT_def]; positivity
  obtain ⟨ε, hε_def⟩ : ∃ ε : ℝ, ε = η / (3 * (1 + T)) := ⟨_, rfl⟩
  have hε : 0 < ε := by rw [hε_def]; positivity
  obtain ⟨t₁, ht₁, h1⟩ := hdrift ε hε
  obtain ⟨t₂, ht₂, h2⟩ := hlines
  obtain ⟨t₃, ht₃, h3⟩ := hshrink W hW hΓW
  refine ⟨min t₁ (min t₂ t₃), min_mem ht₁ (min_mem ht₂ ht₃), ?_⟩
  intro t ht htle M hM y hy
  have hle1 : t ≤ t₁ := htle.trans (min_le_left _ _)
  have hle2 : t ≤ t₂ := htle.trans ((min_le_right _ _).trans (min_le_left _ _))
  have hle3 : t ≤ t₃ := htle.trans ((min_le_right _ _).trans (min_le_right _ _))
  have hEW : inside U Γ s t ⊆ W := (inside_mono hle3).trans h3
  have hM0 : 0 ≤ M := (jetNorm_nonneg y).trans (hM y hy)
  have hεM : 0 ≤ ε * M := mul_nonneg hε.le hM0
  have heM : ∀ z ∈ inside U Γ s t, |e z| ≤ C₀ * M := fun z hz =>
    (hbd z).trans (mul_le_mul_of_nonneg_left (hM z hz) hC₀)
  obtain ⟨γ, hγ0, hγ⟩ := h2 t ht hle2 y hy T hT.le
  have hD : ∀ τ ∈ Icc 0 T, |fderiv ℝ e (γ τ) (B (γ τ)) - g (γ τ)| ≤ ε * M ∧
      |fderiv ℝ g (γ τ) (B (γ τ))| ≤ ε * M ∧ |g (γ τ) - f (γ τ)| ≤ ε * M :=
    fun τ hτ => h1 t ht hle1 M hM (γ τ) (hγ τ hτ).1
  -- `g` varies by at most `ε M τ` along the line
  have hgd : ∀ τ ∈ Icc 0 T, HasDerivWithinAt (fun τ => g (γ τ))
      (fderiv ℝ g (γ τ) (B (γ τ))) (Icc 0 T) τ := by
    intro τ hτ
    have hmem := hEW (hγ τ hτ).1
    have hdiff : DifferentiableAt ℝ g (γ τ) := (hg _ hmem).differentiableAt (hW.mem_nhds hmem)
    exact hdiff.hasFDerivAt.comp_hasDerivWithinAt τ (hγ τ hτ).2
  have hgvar : ∀ τ ∈ Icc 0 T, ‖g (γ τ) - g (γ 0)‖ ≤ ε * M * (τ - 0) :=
    norm_image_sub_le_of_norm_deriv_le_segment' hgd fun τ hτ => by
      rw [Real.norm_eq_abs]; exact (hD τ (Ico_subset_Icc_self hτ)).2.1
  -- `e` minus the linear term `τ g(y)`
  have hφd : ∀ τ ∈ Icc 0 T, HasDerivWithinAt (fun τ => e (γ τ) - τ * g y)
      (fderiv ℝ e (γ τ) (B (γ τ)) - 1 * g y) (Icc 0 T) τ := by
    intro τ hτ
    have hmem := hEW (hγ τ hτ).1
    have hdiff : DifferentiableAt ℝ e (γ τ) := (he _ hmem).differentiableAt (hW.mem_nhds hmem)
    exact (hdiff.hasFDerivAt.comp_hasDerivWithinAt τ (hγ τ hτ).2).sub
      ((hasDerivWithinAt_id τ (Icc 0 T)).mul_const (g y))
  have hφvar := norm_image_sub_le_of_norm_deriv_le_segment' hφd (C := ε * M * (1 + T))
    (fun τ hτ => by
      have hτ' := Ico_subset_Icc_self hτ
      have h1' := (hD τ hτ').1
      have h2' := hgvar τ hτ'
      rw [Real.norm_eq_abs] at h2' ⊢
      rw [hγ0] at h2'
      have h3' : ε * M * (τ - 0) ≤ ε * M * T :=
        mul_le_mul_of_nonneg_left (by linarith [hτ.2]) hεM
      calc |fderiv ℝ e (γ τ) (B (γ τ)) - 1 * g y|
          = |(fderiv ℝ e (γ τ) (B (γ τ)) - g (γ τ)) + (g (γ τ) - g y)| := by ring_nf
        _ ≤ |fderiv ℝ e (γ τ) (B (γ τ)) - g (γ τ)| + |g (γ τ) - g y| := abs_add_le _ _
        _ ≤ ε * M + ε * M * T := add_le_add h1' (h2'.trans h3')
        _ = ε * M * (1 + T) := by ring) T ⟨hT.le, le_rfl⟩
  rw [Real.norm_eq_abs, hγ0] at hφvar
  have hA := heM (γ T) (hγ T ⟨hT.le, le_rfl⟩).1
  have hB := heM y hy
  have key : T * |g y| ≤ 2 * C₀ * M + ε * M * (1 + T) * T := by
    have hid : T * g y = (e (γ T) - e y) - ((e (γ T) - T * g y) - (e y - 0 * g y)) := by ring
    calc T * |g y| = |T * g y| := by rw [abs_mul, abs_of_pos hT]
      _ = |(e (γ T) - e y) - ((e (γ T) - T * g y) - (e y - 0 * g y))| := by rw [← hid]
      _ ≤ |e (γ T) - e y| + |(e (γ T) - T * g y) - (e y - 0 * g y)| := abs_sub _ _
      _ ≤ (|e (γ T)| + |e y|) + ε * M * (1 + T) * (T - 0) := add_le_add (abs_sub _ _) hφvar
      _ ≤ 2 * C₀ * M + ε * M * (1 + T) * T := by linarith
  have hεT : ε * (1 + T) = η / 3 := by
    rw [hε_def]
    have : (1 + T) ≠ 0 := by linarith
    field_simp
  have hTη : T * η = 6 * (C₀ + 1) := by
    rw [hT_def]
    field_simp
  have h3 : T * |g y| ≤ T * (2 / 3 * η * M) := by
    have e1 : T * (2 / 3 * η * M) = 2 / 3 * (T * η) * M := by ring
    have e2 : ε * M * (1 + T) * T = (ε * (1 + T)) * M * T := by ring
    have e3 : η / 3 * M * T = (T * η) * M / 3 := by ring
    rw [e2, hεT, e3, hTη] at key
    rw [e1, hTη]
    linarith
  have hg_small : |g y| ≤ 2 / 3 * η * M := le_of_mul_le_mul_left h3 hT
  have hgf := (h1 t ht hle1 M hM y hy).2.2
  have hεη : ε ≤ η / 3 := by
    rw [hε_def]
    exact div_le_div_of_nonneg_left hη.le (by norm_num) (by linarith)
  calc |f y| = |g y - (g y - f y)| := by congr 1; ring
    _ ≤ |g y| + |g y - f y| := abs_sub _ _
    _ ≤ 2 / 3 * η * M + ε * M := add_le_add hg_small hgf
    _ ≤ η * M := by nlinarith [mul_le_mul_of_nonneg_right hεη hM0]

end QS.CoreBinormal
