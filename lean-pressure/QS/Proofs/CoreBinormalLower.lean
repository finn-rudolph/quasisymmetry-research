module

public import QS.Proofs.CoreBinormalPaths
public import QS.Proofs.CoreVariationBound
import QS.Proofs.CoreBinormalFlat
import QS.Lib.Vector3
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.Calculus.Deriv.Comp
import Mathlib.Analysis.InnerProductSpace.LinearMap

/-! Lower jets are small on the inner sublevels (lane M256, companion 38).

X154/rank_one, (14)–(15): "Lower jets `j^{m-1}(U, V) = o(1)` uniformly by the short paths and
vanishing on the core", after division by `C_ε = sup_{E_ε} |j^m(U, V)|`, `m = 5`.

`small_lower_jets`: if `X, Y` are smooth on an open `W₀ ⊇ Γ` and flat at every core point, and
the sublevels `inside U Γ s t` have short paths to the core (`HasShortCorePaths`) and shrink
to `Γ`, then for every `η > 0` and all small `t`, any bound `M` of `jetNorm 5 X Y` on
`inside U Γ s t` gives `jetNorm 4 X Y ≤ η M` there. Each `∂^l Z`, `|l| ≤ 4`, vanishes at the
start of a path and its gradient is bounded by `M` (`abs_pds_le_jetNorm`), so the mean value
inequality along the path gives `|∂^l Z| ≤ 3 η' M`. -/

public section

namespace QS.CoreBinormal

open scoped ContDiff Topology
open Filter Set QS.CoreVariation

/-- The lower jets are small against any bound of the top jet on the inner sublevels. -/
@[expose] def HasSmallLowerJets (U Γ : Set E3) (s : E3 → ℝ) (I : Set ℝ) (X Y : E3 → E3) :
    Prop :=
  ∀ η : ℝ, 0 < η → ∃ t₀ ∈ I, ∀ t ∈ I, t ≤ t₀ → ∀ M : ℝ,
    (∀ z ∈ inside U Γ s t, jetNorm 5 X Y z ≤ M) →
      ∀ y ∈ inside U Γ s t, jetNorm 4 X Y y ≤ η * M

section Flat

variable {W : Set E3} {x : E3}

/-- A coordinate derivative of a smooth function flat at `x` is flat at `x`. -/
theorem flat_pd (hW : IsOpen W) {g : E3 → ℝ} (hg : ContDiffOn ℝ ∞ g W) (hx : x ∈ W)
    (hg0 : ∀ n : ℕ, iteratedFDeriv ℝ n g x = 0) (i : Fin 3) (n : ℕ) :
    iteratedFDeriv ℝ n (pd i g) x = 0 := by
  have hDg : ContDiffOn ℝ ∞ (fderiv ℝ g) W := hg.fderiv_of_isOpen hW (by simp)
  have h := flat_bilinear (ContinuousLinearMap.apply ℝ ℝ) hW
    (contDiffOn_const (c := EuclideanSpace.single i (1 : ℝ))) hDg hx (Or.inr (flat_fderiv hg0)) n
  exact h

/-- Iterated coordinate derivatives of a smooth function flat at `x` are flat at `x`. -/
theorem flat_pds (hW : IsOpen W) {g : E3 → ℝ} (hg : ContDiffOn ℝ ∞ g W) (hx : x ∈ W)
    (hg0 : ∀ n : ℕ, iteratedFDeriv ℝ n g x = 0) :
    ∀ l : List (Fin 3), ∀ n : ℕ, iteratedFDeriv ℝ n (pds l g) x = 0
  | [] => hg0
  | i :: l => flat_pd hW (contDiffOn_pds hW hg l) hx (flat_pds hW hg hx hg0 l) i

/-- The components of a smooth field flat at `x` are flat at `x`. -/
theorem flat_comp (hW : IsOpen W) {X : E3 → E3} (hX : ContDiffOn ℝ ∞ X W) (hx : x ∈ W)
    (hX0 : ∀ n : ℕ, iteratedFDeriv ℝ n X x = 0) (k : Fin 3) (n : ℕ) :
    iteratedFDeriv ℝ n (comp X k) x = 0 := by
  have h := flat_bilinear (innerSL ℝ) hW
    (contDiffOn_const (c := EuclideanSpace.single k (1 : ℝ))) hX hx (Or.inr hX0) n
  have e : (fun y => innerSL ℝ (EuclideanSpace.single k (1 : ℝ)) (X y)) = comp X k := by
    funext y
    simp [comp, innerSL_apply_apply, EuclideanSpace.inner_single_left]
  rwa [e] at h

end Flat

variable {U Γ : Set E3} {s : E3 → ℝ} {I : Set ℝ}

theorem inside_mono {t t' : ℝ} (h : t ≤ t') : inside U Γ s t ⊆ inside U Γ s t' := by
  rintro y (hy | ⟨hy, hyt⟩)
  · exact Or.inl hy
  · exact Or.inr ⟨hy, hyt.trans h⟩

/-- **Lower jets are small** (X154/rank_one, (14)–(15)). -/
theorem small_lower_jets {W₀ : Set E3} {X Y : E3 → E3} (hW₀ : IsOpen W₀) (hΓW₀ : Γ ⊆ W₀)
    (hX : ContDiffOn ℝ ∞ X W₀) (hY : ContDiffOn ℝ ∞ Y W₀)
    (hflat : ∀ x ∈ Γ, ∀ n : ℕ, iteratedFDeriv ℝ n X x = 0 ∧ iteratedFDeriv ℝ n Y x = 0)
    (hshrink : ∀ W : Set E3, IsOpen W → Γ ⊆ W → ∃ t ∈ I, inside U Γ s t ⊆ W)
    (hpaths : HasShortCorePaths U Γ s I) : HasSmallLowerJets U Γ s I X Y := by
  intro η hη
  obtain ⟨N, hN_def⟩ : ∃ N : ℝ,
      N = ∑ n ∈ Finset.range 5, ∑ _l : Fin n → Fin 3, ∑ _k : Fin 3 ⊕ Fin 3, (1 : ℝ) :=
    ⟨_, rfl⟩
  have hN : 0 ≤ N := by
    rw [hN_def]
    exact Finset.sum_nonneg fun _ _ => Finset.sum_nonneg fun _ _ =>
      Finset.sum_nonneg fun _ _ => zero_le_one
  obtain ⟨η', hη'_def⟩ : ∃ η' : ℝ, η' = η / (3 * (N + 1)) := ⟨_, rfl⟩
  have hη' : 0 < η' := by rw [hη'_def]; exact div_pos hη (by positivity)
  obtain ⟨t₁, ht₁, hpath⟩ := hpaths η' hη'
  obtain ⟨t₂, ht₂, hsub⟩ := hshrink W₀ hW₀ hΓW₀
  refine ⟨min t₁ t₂, by rcases min_choice t₁ t₂ with h | h <;> rw [h] <;> assumption, ?_⟩
  intro t _ htle M hM y hy
  have hinW : inside U Γ s t ⊆ W₀ := (inside_mono (htle.trans (min_le_right _ _))).trans hsub
  obtain ⟨γ, γ', hγ0, hγ1, hγ⟩ := hpath t ‹_› (htle.trans (min_le_left _ _)) y hy
  have hM0 : 0 ≤ M := (jetNorm_nonneg y).trans (hM y hy)
  have key : ∀ l : List (Fin 3), l.length ≤ 4 → ∀ k : Fin 3 ⊕ Fin 3,
      |pds l (pairComp X Y k) y| ≤ 3 * η' * M := by
    intro l hl k
    have hZ : ContDiffOn ℝ ∞ (pairComp X Y k) W₀ := contDiffOn_pairComp hX hY k
    have hf : ContDiffOn ℝ ∞ (pds l (pairComp X Y k)) W₀ := contDiffOn_pds hW₀ hZ l
    have hZ0 : ∀ n : ℕ, iteratedFDeriv ℝ n (pairComp X Y k) (γ 0) = 0 := by
      have hγ0W := hΓW₀ hγ0
      cases k with
      | inl i => exact flat_comp hW₀ hX hγ0W (fun n => (hflat _ hγ0 n).1) i
      | inr i => exact flat_comp hW₀ hY hγ0W (fun n => (hflat _ hγ0 n).2) i
    have hfx : pds l (pairComp X Y k) (γ 0) = 0 := by
      have h := congrArg (fun T => T 0) (flat_pds hW₀ hZ (hΓW₀ hγ0) hZ0 l 0)
      simpa only [iteratedFDeriv_zero_apply, zero_apply] using h
    have hderiv : ∀ τ ∈ Icc (0 : ℝ) 1, HasDerivWithinAt (pds l (pairComp X Y k) ∘ γ)
        (fderiv ℝ (pds l (pairComp X Y k)) (γ τ) (γ' τ)) (Icc 0 1) τ := fun τ hτ =>
      (differentiableAt_of_contDiffOn hW₀ hf (hinW (hγ τ hτ).1)).hasFDerivAt.comp_hasDerivWithinAt
        τ (hγ τ hτ).2.1
    have hbound : ∀ τ ∈ Ico (0 : ℝ) 1,
        ‖fderiv ℝ (pds l (pairComp X Y k)) (γ τ) (γ' τ)‖ ≤ 3 * η' * M := by
      intro τ hτ
      obtain ⟨hin, -, hsp⟩ := hγ τ (Ico_subset_Icc_self hτ)
      rw [fderiv_eq_sum_pd, Real.norm_eq_abs]
      calc |∑ i : Fin 3, γ' τ i * pd i (pds l (pairComp X Y k)) (γ τ)|
          ≤ ∑ i : Fin 3, |γ' τ i * pd i (pds l (pairComp X Y k)) (γ τ)| :=
            Finset.abs_sum_le_sum_abs _ _
        _ ≤ ∑ _i : Fin 3, η' * M := by
            refine Finset.sum_le_sum fun i _ => ?_
            rw [abs_mul]
            have h1 : |γ' τ i| ≤ η' := by
              have := PiLp.norm_apply_le (γ' τ) i
              rw [Real.norm_eq_abs] at this
              linarith
            have h2 : |pd i (pds l (pairComp X Y k)) (γ τ)| ≤ M :=
              (abs_pds_le_jetNorm (X := X) (Y := Y) (j := 5) (i :: l)
                (by simp only [List.length_cons]; omega) k (γ τ)).trans (hM _ hin)
            exact mul_le_mul h1 h2 (abs_nonneg _) hη'.le
        _ = 3 * η' * M := by
            rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
            push_cast
            ring
    have h := norm_image_sub_le_of_norm_deriv_le_segment' hderiv hbound 1
      ⟨zero_le_one, le_refl 1⟩
    simp only [Function.comp, hγ1, hfx, sub_zero, Real.norm_eq_abs] at h
    linarith
  calc jetNorm 4 X Y y
      = ∑ n ∈ Finset.range 5, ∑ l : Fin n → Fin 3, ∑ k : Fin 3 ⊕ Fin 3,
          |pds (List.ofFn l) (pairComp X Y k) y| := rfl
    _ ≤ ∑ n ∈ Finset.range 5, ∑ _l : Fin n → Fin 3, ∑ _k : Fin 3 ⊕ Fin 3, 3 * η' * M := by
        refine Finset.sum_le_sum fun n hn => Finset.sum_le_sum fun l _ =>
          Finset.sum_le_sum fun k _ => key _ ?_ k
        rw [List.length_ofFn]
        have := Finset.mem_range.mp hn
        omega
    _ = N * (3 * η' * M) := by
        rw [hN_def, Finset.sum_mul]
        refine Finset.sum_congr rfl fun n _ => ?_
        rw [Finset.sum_mul]
        refine Finset.sum_congr rfl fun l _ => ?_
        rw [Finset.sum_mul]
        simp only [one_mul]
    _ ≤ η * M := by
        rw [hη'_def]
        have h3 : (0 : ℝ) < 3 * (N + 1) := by positivity
        rw [show N * (3 * (η / (3 * (N + 1))) * M) = (N / (N + 1)) * (η * M) by
          field_simp]
        have hfrac : N / (N + 1) ≤ 1 := by
          rw [div_le_one (by positivity)]; linarith
        have hηM : 0 ≤ η * M := mul_nonneg hη.le hM0
        nlinarith

end QS.CoreBinormal
