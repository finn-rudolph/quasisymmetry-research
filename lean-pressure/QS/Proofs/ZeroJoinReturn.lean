module

public import Mathlib.Analysis.SpecialFunctions.Exp
public import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Analysis.SpecialFunctions.Complex.Circle
import Mathlib.MeasureTheory.Integral.Bochner.ContinuousLinearMap

/-! Lane M250, companion 34 (`statements/ZeroPairingJoin.md`). The return (period) lemma for a
periodic linear equation along a closed meridian, an input of the open fixed-mode lemma
(X155/continuation §3: "Integrate `Th + i n ω h = ℰ_n` with the scalar integrating factor for a
full turn starting at any point. The phase shift is `n A ∮ I'`") and of X186's return argument
(`rotation.md` §4: "the return multiplier ... Integrating from a maximum").

If `y' = q y + E` on `[0, P]` and `y(P) = y(0)`, then with `Λ = ∫₀^P q`,
`|e^Λ - 1| |y(0)| ≤ ϱ ε P`, where `ϱ` bounds `|exp ∫_l^P q|` and `ε` bounds `|E|`. For a pure
phase `q = i ω` this is `|e^{iΘ} - 1| |y(0)| ≤ ε P`. General (no hypothesis of the problem). -/

public section

namespace QS

open Complex intervalIntegral Set MeasureTheory

/-- The variation-of-constants identity over one period:
`(1 - e^{Λ(P)}) y(0) = ∫₀^P e^{∫_l^P q} E(l) dl` when `y(P) = y(0)`. -/
theorem return_identity {y E q : ℝ → ℂ} {P : ℝ} (hP : 0 ≤ P) (hq : Continuous q)
    (hE : ContinuousOn E (Icc 0 P))
    (hy : ∀ l ∈ Icc 0 P, HasDerivAt y (q l * y l + E l) l) (hper : y P = y 0) :
    (1 - exp (∫ t in (0 : ℝ)..P, q t)) * y 0 =
      ∫ l in (0 : ℝ)..P, exp (∫ t in l..P, q t) * E l := by
  set Λ : ℝ → ℂ := fun u => ∫ t in (0 : ℝ)..u, q t with hΛ
  have hΛd : ∀ u, HasDerivAt Λ (q u) u := fun u => (hq.integral_hasStrictDerivAt 0 u).hasDerivAt
  have hΛc : Continuous Λ := continuous_iff_continuousAt.2 fun u => (hΛd u).continuousAt
  have hderiv : ∀ l ∈ uIcc 0 P, HasDerivAt (fun u => exp (-Λ u) * y u) (exp (-Λ l) * E l) l := by
    intro l hl
    rw [uIcc_of_le hP] at hl
    have h1 : HasDerivAt (fun u => exp (-Λ u)) (exp (-Λ l) * -q l) l := (hΛd l).neg.cexp
    refine (h1.mul (hy l hl)).congr_deriv ?_
    ring
  have hint : IntervalIntegrable (fun l => exp (-Λ l) * E l) volume 0 P := by
    refine ContinuousOn.intervalIntegrable ?_
    rw [uIcc_of_le hP]
    exact ((continuous_exp.comp hΛc.neg).continuousOn).mul hE
  have hFTC := integral_eq_sub_of_hasDerivAt hderiv hint
  have hΛ0 : Λ 0 = 0 := integral_same
  simp only [hper, hΛ0, neg_zero, exp_zero, one_mul] at hFTC
  -- multiply by `e^{Λ(P)}`
  have hsplit : ∀ l, exp (∫ t in l..P, q t) = exp (Λ P) * exp (-Λ l) := by
    intro l
    rw [← exp_add, ← sub_eq_add_neg, hΛ]
    simp only
    rw [integral_interval_sub_left (hq.intervalIntegrable _ _) (hq.intervalIntegrable _ _)]
  have hrhs : ∫ l in (0 : ℝ)..P, exp (∫ t in l..P, q t) * E l =
      exp (Λ P) * ∫ l in (0 : ℝ)..P, exp (-Λ l) * E l := by
    rw [← intervalIntegral.integral_const_mul]
    congr 1
    funext l
    rw [hsplit, mul_assoc]
  rw [hrhs, hFTC]
  have : exp (Λ P) * exp (-Λ P) = 1 := by rw [← exp_add, add_neg_cancel, exp_zero]
  linear_combination (-(y 0)) * this

/-- **Return lemma.** For a periodic solution of `y' = q y + E` over `[0, P]`,
`|e^{∫₀^P q} - 1| |y(0)| ≤ ϱ ε P` with `|exp ∫_l^P q| ≤ ϱ` and `|E| ≤ ε`. -/
theorem norm_exp_sub_one_mul_le {y E q : ℝ → ℂ} {P ϱ ε : ℝ} (hP : 0 ≤ P) (hq : Continuous q)
    (hE : ContinuousOn E (Icc 0 P))
    (hy : ∀ l ∈ Icc 0 P, HasDerivAt y (q l * y l + E l) l) (hper : y P = y 0)
    (hϱ : ∀ l ∈ Icc 0 P, ‖exp (∫ t in l..P, q t)‖ ≤ ϱ) (hε : ∀ l ∈ Icc 0 P, ‖E l‖ ≤ ε) :
    ‖exp (∫ t in (0 : ℝ)..P, q t) - 1‖ * ‖y 0‖ ≤ ϱ * ε * P := by
  have h := congrArg norm (return_identity hP hq hE hy hper)
  rw [norm_mul, ← norm_neg, neg_sub] at h
  rw [h]
  have hb := norm_integral_le_of_norm_le_const (a := 0) (b := P) (C := ϱ * ε)
    (f := fun l => exp (∫ t in l..P, q t) * E l) fun l hl => by
      rw [uIoc_of_le hP] at hl
      have hl' : l ∈ Icc 0 P := Ioc_subset_Icc_self hl
      rw [norm_mul]
      exact mul_le_mul (hϱ l hl') (hε l hl') (norm_nonneg _)
        ((norm_nonneg _).trans (hϱ l hl'))
  rwa [sub_zero, abs_of_nonneg hP] at hb

/-- **Return lemma, pure phase.** For `y' = i ω y + E` periodic over `[0, P]` with `ω` real,
`|e^{iΘ} - 1| |y(0)| ≤ ε P`, `Θ = ∫₀^P ω`. -/
theorem norm_exp_mul_I_sub_one_mul_le {y E : ℝ → ℂ} {ω : ℝ → ℝ} {P ε : ℝ} (hP : 0 ≤ P)
    (hω : Continuous ω) (hE : ContinuousOn E (Icc 0 P))
    (hy : ∀ l ∈ Icc 0 P, HasDerivAt y ((ω l : ℂ) * I * y l + E l) l) (hper : y P = y 0)
    (hε : ∀ l ∈ Icc 0 P, ‖E l‖ ≤ ε) :
    ‖exp ((∫ t in (0 : ℝ)..P, ω t : ℝ) * I) - 1‖ * ‖y 0‖ ≤ ε * P := by
  have hq : Continuous fun l => (ω l : ℂ) * I := (continuous_ofReal.comp hω).mul continuous_const
  have hint : ∀ a b : ℝ, ∫ t in a..b, (ω t : ℂ) * I = ((∫ t in a..b, ω t : ℝ) : ℂ) * I := by
    intro a b
    rw [intervalIntegral.integral_mul_const, intervalIntegral.integral_ofReal]
  have h := norm_exp_sub_one_mul_le (q := fun l => (ω l : ℂ) * I) (ϱ := 1) hP hq hE hy hper
    (fun l _ => by rw [hint, norm_exp_ofReal_mul_I]) hε
  rw [hint, one_mul] at h
  exact h

end QS
