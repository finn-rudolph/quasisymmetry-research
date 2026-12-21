module

public import QS.Data.FullSpeedTestPole
public import Mathlib.Basic.Real.Basic
import QS.Lib.CertSum
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith

/-! The arithmetic end of X313's regular full-speed ending (box 23F), in A, ω, I. From M279
(`QS/Proofs/Projected{FullCert,FullChain,FullPole}.lean` on branch M279 at cabacb1, ACCEPTED in
`swarm/M279/REVIEW.md` item 8), merged into one module by M330.

* `no_zero0`, `no_zero1`: X313's certificates full-0 and full-1 (`QS.Data.FullSpeedTestCert`): the
  four lowered inputs `F, D, J, L` in `R, v, u` have no common real zero.
* `regular_L_excluded`: if X312's regular lower tests `F, D, J` (the r₃ residue, C₄₂[0], the r₄
  residue) and the regular fifth-level test `Lreg` = 172800·L vanish at a point with A > 1, ω ≠ 0 on
  one of the two branches V = 0, 4V = ω(1 - 2AI²), there is a contradiction. I ≠ 0 follows from
  F = 0 (`rawF_I0`). Chain: V step and conversion to R = A², v = ω/(AI), u = AI²
  (`QS.Data.FullSpeedTestConvert`, X312 eliminate.py, eight `Step`s per branch), then the
  certificates.
* `H_rel`, `L_rel`, `regular_tests_excluded`: X313's order of deletions. With the fourth pole
  restored, 19's fifth-level tests are H = -8ω²I²J/3 and the 83-term L₈₃ = L + q·J
  (`QS.Data.FullSpeedTestPole`). `regular_tests_excluded` takes F, D, H, L₈₃ and derives J = 0 and
  then L = 0.

Not part of this module: that 19's frozen recursion on regular full-speed data gives these
polynomials (19π and the lower jets of 23F). -/

public section

namespace QS.FullSpeed

open QS.Cert QS.Products

section Cert

private theorem eval_const (x : ℕ → ℝ) (c : ℤ) : eval x [(c, 0)] = c := by
  simp [eval, mono]

/-- Certificate full-0 (branch `V = 0`): no real `R, v, u` make all four inputs vanish. -/
theorem no_zero0 (x : ℕ → ℝ) (hF : eval x in0F = 0) (hD : eval x in0D = 0)
    (hJ : eval x in0J = 0) (hL : eval x in0L = 0) : False := by
  have h := checkSum_sound x sum0 check0
  simp only [sum0, List.map_cons, List.map_nil, List.sum_cons, List.sum_nil, hF, hD, hJ, hL,
    mul_zero, eval_const, zero_add] at h
  norm_num at h

/-- Certificate full-1 (branch `V = n(1 - 2AI²)/4`). -/
theorem no_zero1 (x : ℕ → ℝ) (hF : eval x in1F = 0) (hD : eval x in1D = 0)
    (hJ : eval x in1J = 0) (hL : eval x in1L = 0) : False := by
  have h := checkSum_sound x sum1 check1
  simp only [sum1, List.map_cons, List.map_nil, List.sum_cons, List.sum_nil, hF, hD, hJ, hL,
    mul_zero, eval_const, zero_add] at h
  norm_num at h

end Cert

/-- The point of the raw tests: A, A⁻¹, ω, ω⁻¹, I, V. -/
@[expose] noncomputable def pt1 (A ω I V : ℝ) : ℕ → ℝ
  | 0 => A
  | 1 => A⁻¹
  | 2 => ω
  | 3 => ω⁻¹
  | 4 => I
  | 5 => V
  | _ => 0

/-- The point of the conversion: A, A⁻¹, ω, ω⁻¹, I, R = A², v = ω/(AI), u = AI². -/
private noncomputable def pt2 (A ω I : ℝ) : ℕ → ℝ
  | 0 => A
  | 1 => A⁻¹
  | 2 => ω
  | 3 => ω⁻¹
  | 4 => I
  | 5 => A ^ 2
  | 6 => ω / (A * I)
  | 7 => A * I ^ 2
  | _ => 0

private theorem mono8 (x : ℕ → ℝ) {m : ℕ} (h : m < 256 ^ 8) :
    mono x m = ∏ i ∈ Finset.range 8, x i ^ digit m i :=
  mono_eq_prod_lt x h

section Small

variable (A ω I V : ℝ)

private theorem eR : eval (pt2 A ω I) relR = 0 := by
  simp [relR, mono8, Finset.prod_range_succ, digit, pt2]

private theorem eu : eval (pt2 A ω I) relu = 0 := by
  simp [relu, mono8, Finset.prod_range_succ, digit, pt2]

private theorem ew (hA : A ≠ 0) (hI : I ≠ 0) : eval (pt2 A ω I) relw = 0 := by
  simp [relw, mono8, Finset.prod_range_succ, digit, pt2]
  field_simp
  ring

private theorem eI : eval (pt2 A ω I) fI = I := by
  simp [fI, mono8, Finset.prod_range_succ, digit, pt2]

private theorem eV0 : eval (pt1 A ω I 0) relV0 = 0 := by
  simp [relV0, mono8, Finset.prod_range_succ, digit, pt1]

private theorem eV1 (hV : 4 * V = ω * (1 - 2 * A * I ^ 2)) : eval (pt1 A ω I V) relV1 = 0 := by
  simp [relV1, mono8, Finset.prod_range_succ, digit, pt1]
  linear_combination hV

end Small

private theorem units1 (A ω I V : ℝ) (hA : A ≠ 0) (hω : ω ≠ 0) :
    pt1 A ω I V 0 * pt1 A ω I V 1 = 1 ∧ pt1 A ω I V 2 * pt1 A ω I V 3 = 1 :=
  ⟨mul_inv_cancel₀ hA, mul_inv_cancel₀ hω⟩

private theorem units2 (A ω I : ℝ) (hA : A ≠ 0) (hω : ω ≠ 0) :
    pt2 A ω I 0 * pt2 A ω I 1 = 1 ∧ pt2 A ω I 2 * pt2 A ω I 3 = 1 :=
  ⟨mul_inv_cancel₀ hA, mul_inv_cancel₀ hω⟩

private theorem agree (A ω I V : ℝ) : ∀ i < 5, pt1 A ω I V i = pt2 A ω I i := by
  intro i hi
  interval_cases i <;> rfl

/-- A V step followed by the change of layout. -/
private theorem stepV (s : Step) (hc : checkProducts s.ts [] = true) (hb : below 5 s.out = true)
    (A ω I V : ℝ) (hA : A ≠ 0) (hω : ω ≠ 0) (hraw : eval (pt1 A ω I V) s.raw = 0)
    (hrest : ∀ p ∈ s.rest, eval (pt1 A ω I V) p.2 = 0) (hc0 : eval (pt1 A ω I V) s.c ≠ 0)
    (hfs : s.fs = []) : eval (pt2 A ω I) s.out = 0 := by
  rw [← eval_below _ _ 5 _ hb (agree A ω I V)]
  exact Step.sound s _ hc (units1 A ω I V hA hω).1 (units1 A ω I V hA hω).2 hraw hrest hc0
    (by simp [hfs])

private theorem branch0 (A ω I : ℝ) (hA : A ≠ 0) (hω : ω ≠ 0) (hI : I ≠ 0)
    (hF : eval (pt1 A ω I 0) rawF = 0) (hD : eval (pt1 A ω I 0) rawD = 0)
    (hJ : eval (pt1 A ω I 0) rawJ = 0) (hL : eval (pt1 A ω I 0) Lreg = 0) : False := by
  have u2 := units2 A ω I hA hω
  have hR := eR A ω I
  have hu := eu A ω I
  have hw := ew A ω I hA hI
  have hfI := eI A ω I
  have hV := eV0 A ω I
  have fV : eval (pt2 A ω I) rawF0V = 0 :=
    stepV vF0 vF0_check vF0_below A ω I 0 hA hω hF (by simp [vF0, hV]) (by simp [vF0, mono_zero]) rfl
  have f' : eval (pt2 A ω I) (liftP 5 in0F) = 0 :=
    Step.sound cF0 _ cF0_check u2.1 u2.2 fV (by simp [cF0, hR, hu, hw]) (by simp [cF0, mono_zero])
      (by simp [cF0, hfI, hI])
  have dV : eval (pt2 A ω I) rawD0V = 0 :=
    stepV vD0 vD0_check vD0_below A ω I 0 hA hω hD (by simp [vD0, hV]) (by simp [vD0, mono_zero]) rfl
  have d' : eval (pt2 A ω I) (liftP 5 in0D) = 0 :=
    Step.sound cD0 _ cD0_check u2.1 u2.2 dV (by simp [cD0, hR, hu, hw, f']) (by simp [cD0, mono_zero])
      (by simp [cD0, hfI, hI])
  have jV : eval (pt2 A ω I) rawJ0V = 0 :=
    stepV vJ0 vJ0_check vJ0_below A ω I 0 hA hω hJ (by simp [vJ0, hV]) (by simp [vJ0, mono_zero]) rfl
  have j' : eval (pt2 A ω I) (liftP 5 in0J) = 0 :=
    Step.sound cJ0 _ cJ0_check u2.1 u2.2 jV (by simp [cJ0, hR, hu, hw, f'])
      (by simp [cJ0, mono_zero]) (by simp [cJ0, hfI, hI])
  have lV : eval (pt2 A ω I) rawL0V = 0 :=
    stepV vL0 vL0_check vL0_below A ω I 0 hA hω hL (by simp [vL0, hV]) (by simp [vL0, mono_zero]) rfl
  have l' : eval (pt2 A ω I) (liftP 5 in0L) = 0 :=
    Step.sound cL0 _ cL0_check u2.1 u2.2 lV (by simp [cL0, hR, hu, hw, f', d', j'])
      (by simp [cL0, mono_zero]) (by simp [cL0, hfI, hI])
  rw [eval_liftP] at f' d' j' l'
  exact no_zero0 _ f' d' j' l'

private theorem branch1 (A ω I V : ℝ) (hA : A ≠ 0) (hω : ω ≠ 0) (hI : I ≠ 0)
    (hV : 4 * V = ω * (1 - 2 * A * I ^ 2))
    (hF : eval (pt1 A ω I V) rawF = 0) (hD : eval (pt1 A ω I V) rawD = 0)
    (hJ : eval (pt1 A ω I V) rawJ = 0) (hL : eval (pt1 A ω I V) Lreg = 0) : False := by
  have u2 := units2 A ω I hA hω
  have hR := eR A ω I
  have hu := eu A ω I
  have hw := ew A ω I hA hI
  have hfI := eI A ω I
  have hV1 := eV1 A ω I V hV
  have fV : eval (pt2 A ω I) rawF1V = 0 :=
    stepV vF1 vF1_check vF1_below A ω I V hA hω hF (by simp [vF1, hV1]) (by simp [vF1, mono_zero]) rfl
  have f' : eval (pt2 A ω I) (liftP 5 in1F) = 0 :=
    Step.sound cF1 _ cF1_check u2.1 u2.2 fV (by simp [cF1, hR, hu, hw]) (by simp [cF1, mono_zero])
      (by simp [cF1, hfI, hI])
  have dV : eval (pt2 A ω I) rawD1V = 0 :=
    stepV vD1 vD1_check vD1_below A ω I V hA hω hD (by simp [vD1, hV1]) (by simp [vD1, mono_zero]) rfl
  have d' : eval (pt2 A ω I) (liftP 5 in1D) = 0 :=
    Step.sound cD1 _ cD1_check u2.1 u2.2 dV (by simp [cD1, hR, hu, hw, f']) (by simp [cD1, mono_zero])
      (by simp [cD1, hfI, hI])
  have jV : eval (pt2 A ω I) rawJ1V = 0 :=
    stepV vJ1 vJ1_check vJ1_below A ω I V hA hω hJ (by simp [vJ1, hV1]) (by simp [vJ1, mono_zero]) rfl
  have j' : eval (pt2 A ω I) (liftP 5 in1J) = 0 :=
    Step.sound cJ1 _ cJ1_check u2.1 u2.2 jV (by simp [cJ1, hR, hu, hw, f'])
      (by simp [cJ1, mono_zero]) (by simp [cJ1, hfI, hI])
  have lV : eval (pt2 A ω I) rawL1V = 0 :=
    stepV vL1 vL1_check vL1_below A ω I V hA hω hL (by simp [vL1, hV1]) (by simp [vL1, mono_zero]) rfl
  have l' : eval (pt2 A ω I) (liftP 5 in1L) = 0 :=
    Step.sound cL1 _ cL1_check u2.1 u2.2 lV (by simp [cL1, hR, hu, hw, f', d', j'])
      (by simp [cL1, mono_zero]) (by simp [cL1, hfI, hI])
  rw [eval_liftP] at f' d' j' l'
  exact no_zero1 _ f' d' j' l'

/-- At I = 0 the r₃ residue is `3 + 2(A - A⁻¹)ω² > 0` for A > 1 (X312 regular.py, X313 box 23F). -/
theorem rawF_I0 (A ω V : ℝ) (hA : 1 < A) : eval (pt1 A ω 0 V) rawF ≠ 0 := by
  simp [rawF, mono8, Finset.prod_range_succ, digit, pt1]
  have h1 : A⁻¹ < 1 := inv_lt_one_of_one_lt₀ hA
  have h2 : 0 ≤ (A - A⁻¹) * ω ^ 2 := mul_nonneg (by linarith) (sq_nonneg ω)
  nlinarith

/-- **Regular full-speed exclusion, arithmetic part.** For A > 1, ω ≠ 0 on either branch of V,
X312's regular lower tests `F, D, J` and the regular fifth-level test `L` cannot all vanish. -/
theorem regular_L_excluded (A ω I V : ℝ) (hA : 1 < A) (hω : ω ≠ 0)
    (hV : V = 0 ∨ 4 * V = ω * (1 - 2 * A * I ^ 2))
    (hF : eval (pt1 A ω I V) rawF = 0) (hD : eval (pt1 A ω I V) rawD = 0)
    (hJ : eval (pt1 A ω I V) rawJ = 0) (hL : eval (pt1 A ω I V) Lreg = 0) : False := by
  have hA0 : A ≠ 0 := by positivity
  have hI : I ≠ 0 := by
    rintro rfl
    exact rawF_I0 A ω V hA hF
  rcases hV with rfl | hV
  · exact branch0 A ω I hA0 hω hI hF hD hJ hL
  · exact branch1 A ω I V hA0 hω hI hV hF hD hJ hL

private theorem egH (A ω I V : ℝ) : eval (pt1 A ω I V) gH = 2 * ω ^ 2 * I ^ 2 := by
  simp [gH, mono8, Finset.prod_range_succ, digit, pt1]
  ring

/-- Hreg + 2ω²I²·rawJ = 0 at every regular point (Hreg = 9H, rawJ = 12J, H = -8ω²I²J/3). -/
theorem H_rel (A ω I V : ℝ) (hA : A ≠ 0) (hω : ω ≠ 0) :
    eval (pt1 A ω I V) Hreg + 2 * ω ^ 2 * I ^ 2 * eval (pt1 A ω I V) rawJ = 0 := by
  have e := checkProducts_sound (pt1 A ω I V) _ [] hcheck (mul_inv_cancel₀ hA) (mul_inv_cancel₀ hω)
  simp [mono_zero, egH] at e
  linear_combination e

/-- -Lreg + 480·L83 + qJ·rawJ = 0 at every regular point (L₈₃ = L + q·J). -/
theorem L_rel (A ω I V : ℝ) (hA : A ≠ 0) (hω : ω ≠ 0) :
    -eval (pt1 A ω I V) Lreg + 480 * eval (pt1 A ω I V) L83 +
      eval (pt1 A ω I V) qJ * eval (pt1 A ω I V) rawJ = 0 := by
  have e := checkProducts_sound (pt1 A ω I V) _ [] lcheck (mul_inv_cancel₀ hA) (mul_inv_cancel₀ hω)
  simp [mono_zero] at e
  linear_combination e

/-- **Regular full-speed exclusion from 19's tests with the fourth pole restored.** For A > 1,
ω ≠ 0 on either branch of V, the r₃ residue F, D = C₄₂[0] and the fifth-level tests H and L₈₃
cannot all vanish. -/
theorem regular_tests_excluded (A ω I V : ℝ) (hA : 1 < A) (hω : ω ≠ 0)
    (hV : V = 0 ∨ 4 * V = ω * (1 - 2 * A * I ^ 2))
    (hF : eval (pt1 A ω I V) rawF = 0) (hD : eval (pt1 A ω I V) rawD = 0)
    (hH : eval (pt1 A ω I V) Hreg = 0) (hL : eval (pt1 A ω I V) L83 = 0) : False := by
  have hA0 : A ≠ 0 := by positivity
  have hI : I ≠ 0 := by
    rintro rfl
    exact rawF_I0 A ω V hA hF
  have hJ : eval (pt1 A ω I V) rawJ = 0 := by
    have h := H_rel A ω I V hA0 hω
    rw [hH, zero_add] at h
    have hc : 2 * ω ^ 2 * I ^ 2 ≠ 0 := by positivity
    exact (mul_eq_zero.mp h).resolve_left hc
  have hLreg : eval (pt1 A ω I V) Lreg = 0 := by
    have h := L_rel A ω I V hA0 hω
    rw [hL, hJ] at h
    linear_combination -h
  exact regular_L_excluded A ω I V hA hω hV hF hD hJ hLreg

end QS.FullSpeed
