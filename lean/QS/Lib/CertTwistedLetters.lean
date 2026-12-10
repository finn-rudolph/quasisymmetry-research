module

public import QS.Defs.CertTwisted
public import QS.Defs.CertChart
public import QS.Defs.Places
public import QS.Lib.CertPlaceArithmetic
import QS.Proofs.PlaceTwisted
import QS.Lib.CertChart
import Mathlib.Tactic.Ring

public section
namespace QS.Cert.Place

open TStar

@[expose] noncomputable def clearingLetters (k : Constants ℂ) (twisted : Bool) (j : ℕ) : ChartRing :=
  if h : j < 24 then chartSymbols k ⟨j,h⟩
  else if j = 24 then D k (coord .t)
  else if j = 25 then D k (coord .a)
  else
    let i := j - 26
    let n := i / 2 + 1
    if twisted then (if i % 2 = 0 then twistC k n else twistD k n)
    else (if i % 2 = 0 then jetR k n else jetS k n)

theorem clearingPairs (k : Constants ℂ) : ∀ ij ∈ twistPairs,
    clearingLetters k true ij.1 * clearingLetters k true ij.2 = 1 := by
  intro ij hij
  simp only [twistPairs, List.mem_cons, List.not_mem_nil, or_false] at hij
  rcases hij with rfl | rfl | rfl
  · exact coord_t_mul_inv
  · exact coord_c_mul_inv
  · exact coord_d_mul_inv

theorem qeval_variable {A : Type*} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (j : ℕ) :
    (Poly.variable j).qeval x = x j := by
  simp [Poly.variable, Poly.qeval, Branch.coord, mono_unit]

private theorem eval_ratio (k : Constants ℂ) (j : ℕ) :
    eval (clearingLetters k true) (ratioAt j).num =
      if j % 2 = 0 then jetR k (j / 2 + 1) else jetS k (j / 2 + 1) := by
  have hd : digit (256^(26+j)) (8+j%2) < 255 := by
    rw [digit_unit, ite_eq_right (by omega)]
    decide
  have ht := (PlaceTwisted.proof k).1 (j / 2 + 1)
  simp only [ratioAt, eval_cons, eval_nil, Int.cast_one, one_mul, add_zero, mono_add_unit _ _ _ hd,
    mono_unit]
  have hl : clearingLetters k true (26+j) =
      (if j%2 = 0 then twistC k (j/2+1) else twistD k (j/2+1)) := by
    simp [clearingLetters, show ¬26+j < 24 by omega, show 26+j ≠ 24 by omega,
      show 26+j ≠ 25 by omega]
  rw [hl]
  by_cases h : j%2 = 0
  · rw [ite_eq_left h, ite_eq_left h, h, ← ht.1]
    change coord .c * _ * proj (xi 1) = _
    rw [mul_right_comm, coord_c_mul_inv, one_mul]
  · have hj : j%2 = 1 := by omega
    rw [ite_eq_right h, ite_eq_right h, hj, ← ht.2]
    change coord .d * _ * proj (xi 2) = _
    rw [mul_right_comm, coord_d_mul_inv, one_mul]

theorem twistImage_den (j : ℕ) : 0 < (twistImage j).den := by
  unfold twistImage
  repeat' split
  all_goals simp [ratioAt, Poly.variable]

theorem twistImage_eval (k : Constants ℂ) (j : ℕ) :
    (twistImage j).qeval (clearingLetters k true) = clearingLetters k false j := by
  unfold twistImage
  split
  next h =>
    obtain rfl : j = 4 := beq_iff_eq.mp h
    change algebraMap ℚ ChartRing (1 / (1 : ℚ)) * _ = coord .u
    rw [one_div_one, map_one, one_mul, eval_ratio]
    simp [jetR]
  split
  next h =>
    obtain rfl : j = 5 := beq_iff_eq.mp h
    change algebraMap ℚ ChartRing (1 / (1 : ℚ)) * _ = coord .v
    rw [one_div_one, map_one, one_mul, eval_ratio]
    simp [jetS]
  split
  next h =>
    obtain rfl : j = 6 := beq_iff_eq.mp h
    change algebraMap ℚ ChartRing (1 / (2 : ℚ)) * eval (clearingLetters k true) (addP (ratioAt 2).num (negP (ratioAt 3).num)) = coord .eta
    rw [eval_addP, eval_negP, eval_ratio, eval_ratio]
    change algebraMap ℚ ChartRing (1/2) * (jetR k 2 + -jetS k 2) = _
    rw [← sub_eq_add_neg, ← (PlaceTwisted.proof k).2, ← mul_assoc]
    rw [← map_ofNat (algebraMap ℚ ChartRing) 2, ← map_mul]
    norm_num
  split
  next h =>
    change algebraMap ℚ ChartRing (1 / (1 : ℚ)) * _ = _
    rw [one_div_one, map_one, one_mul, eval_ratio]
    simp [clearingLetters, show ¬ j < 24 by omega, show j ≠ 24 by omega, show j ≠ 25 by omega]
  next h =>
    rw [qeval_variable]
    by_cases hj : j < 24
    · simp [clearingLetters, hj]
    · have : j = 24 ∨ j = 25 := by omega
      rcases this with rfl | rfl <;> rfl

end QS.Cert.Place
