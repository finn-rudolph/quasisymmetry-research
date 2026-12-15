module

public import QS.Proofs.AlgFastBranchDual
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! Eigenvalue tests on the section. The two nonintegral roots in
the middle case are removed by the R row, after eliminating W. -/

@[expose] public section

namespace QS.ParticularAlg.Fast.Branch.Fixed.Forbidden

noncomputable section

variable {r : ℂ} (h : Forbidden r)

include h in
theorem neg : r+2 ≠ 0 := by
  intro he
  have hp := h.pos
  rw [add_eq_zero_iff_eq_neg.mp he] at hp
  norm_num at hp

include h in
theorem one : r-1 ≠ 0 := sub_ne_zero.mpr (by simpa using h.excludes 1 (by decide))
include h in
theorem two : r-2 ≠ 0 := sub_ne_zero.mpr (by simpa using h.excludes 2 (by decide))
include h in
theorem four : r-4 ≠ 0 := sub_ne_zero.mpr (by simpa using h.excludes 4 (by decide))
include h in
theorem six : r-6 ≠ 0 := sub_ne_zero.mpr (by simpa using h.excludes 6 (by decide))

variable {t a b s y : ℂ}

include h

theorem star (hy : r*y = 2*y) (ha : r*a = 4*a+y/2)
    (hb : r*b = -2*a+4*b+s) (hs : r*s = 4*a+2*s+y) :
    a = 0 ∧ b = 0 ∧ s = 0 ∧ y = 0 := by
  have y₀ := (mul_eq_zero.mp (show (r-2)*y = 0 by linear_combination hy)).resolve_left h.two
  subst y
  have a₀ := (mul_eq_zero.mp (show (r-4)*a = 0 by linear_combination ha)).resolve_left h.four
  subst a
  have s₀ := (mul_eq_zero.mp (show (r-2)*s = 0 by linear_combination hs)).resolve_left h.two
  subst s
  exact ⟨rfl,(mul_eq_zero.mp (show (r-4)*b = 0 by linear_combination hb)).resolve_left h.four,rfl,rfl⟩

theorem rim (i : ℂ) (ht : r*t = -2*b) (hy : r*y = 2*y)
    (ha : r*a = 2*a) (hb : r*b = s) (hs : r*s = -2*s-2*i*y) :
    t = 0 ∧ a = 0 ∧ b = 0 ∧ s = 0 ∧ y = 0 := by
  have y₀ := (mul_eq_zero.mp (show (r-2)*y = 0 by linear_combination hy)).resolve_left h.two
  subst y
  have a₀ := (mul_eq_zero.mp (show (r-2)*a = 0 by linear_combination ha)).resolve_left h.two
  have s₀ := (mul_eq_zero.mp (show (r+2)*s = 0 by linear_combination hs)).resolve_left h.neg
  rw [s₀] at hb
  have b₀ := (mul_eq_zero.mp hb).resolve_left h.nonzero
  subst b
  rw [mul_zero] at ht
  exact ⟨(mul_eq_zero.mp ht).resolve_left h.nonzero,a₀,rfl,s₀,rfl⟩

theorem side₁ (hy : r*y = 8*a) (ha : r*a = -2*a)
    (hb : r*b = -a+b+s) (hs : r*s = -5*a-9*b-5*s-2*y) :
    a = 0 ∧ b = 0 ∧ s = 0 ∧ y = 0 := by
  have a₀ := (mul_eq_zero.mp (show (r+2)*a = 0 by linear_combination ha)).resolve_left h.neg
  subst a
  rw [mul_zero] at hy
  have y₀ := (mul_eq_zero.mp hy).resolve_left h.nonzero
  subst y
  have b₀ := (mul_eq_zero.mp (show (r+2)^2*b = 0 by
    linear_combination (r+5)*hb+hs)).resolve_left (pow_ne_zero _ h.neg)
  subst b
  exact ⟨rfl,rfl,by linear_combination -hb,rfl⟩

theorem side₂ (hy : r*y = 8*a) (ha : r*a = -a+y/4)
    (hb : r*b = -2*a+3*b+s) (hs : r*s = -3*a-7*b-3*s-5*y/4)
    (hR : a = 0 → y = 0 → 44*b+24*s = 0) :
    a = 0 ∧ b = 0 ∧ s = 0 ∧ y = 0 := by
  have a₀ := (mul_eq_zero.mp (show ((r-1)*(r+2))*a = 0 by
    linear_combination r*ha+hy/4)).resolve_left (mul_ne_zero h.one h.neg)
  subst a
  rw [mul_zero] at hy
  have y₀ := (mul_eq_zero.mp hy).resolve_left h.nonzero
  subst y
  have hq : (r^2-2)*b = 0 := by linear_combination (r+3)*hb+hs
  have hl : (6*r-7)*b = 0 := by linear_combination 6*hb+hR rfl rfl / 4
  have b₀ : b = 0 := by linear_combination ((6*r+7)*hl-36*hq)/23
  subst b
  exact ⟨rfl,rfl,by linear_combination -hb,rfl⟩

theorem side₃ (hy : r*y = 8*a) (ha : r*a = y/2)
    (hb : r*b = -3*a+5*b+s) (hs : r*s = 11*a-9*b-s-y/2) :
    a = 0 ∧ b = 0 ∧ s = 0 ∧ y = 0 := by
  have a₀ := (mul_eq_zero.mp (show ((r-2)*(r+2))*a = 0 by
    linear_combination r*ha+hy/2)).resolve_left (mul_ne_zero h.two h.neg)
  subst a
  rw [mul_zero] at hy
  have y₀ := (mul_eq_zero.mp hy).resolve_left h.nonzero
  subst y
  have b₀ := (mul_eq_zero.mp (show (r-2)^2*b = 0 by
    linear_combination (r+1)*hb+hs)).resolve_left (pow_ne_zero _ h.two)
  subst b
  exact ⟨rfl,rfl,by linear_combination -hb,rfl⟩

end

end QS.ParticularAlg.Fast.Branch.Fixed.Forbidden
