module

public import QS.Lib.ParticularAlgFast
public import QS.Lib.ParticularAlgSpecialize
public import Mathlib.FieldTheory.RatFunc.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! In the fast recurrence the logarithms of R and H are at most
linear. Two differentiations of the comparisons suffice to kill
the slope of R, without a global constants theorem for derivations. -/

@[expose] public section

namespace QS.ParticularAlg.Fast

open Polynomial

noncomputable section

variable {F : Type} [Field F] [Algebra ℂ F] {L : Derivation ℂ F F}
  {R H W : F} {e a b d A B D : ℂ}

theorem num (L : Derivation ℂ F F) (m : ℕ) [m.AtLeastTwo] : L (OfNat.ofNat m) = 0 := by
  change L (m : F) = 0
  simp

theorem slope_zero (h : FastEquations R H W e a b d A B D)
    (hn : L W = 0) (hr : L (L R) = 0) (hh : L (L H) = 0) : L R = 0 := by
  let _ := charZero_of_injective_algebraMap (algebraMap ℂ F).injective
  have hm := congrArg L (congrArg L h.m8)
  have hf := congrArg L (congrArg L h.n7)
  simp only [pow_two, map_add, map_sub, map_zero, L.leibniz, smul_eq_mul,
    L.map_algebraMap, num L 36, num L 12, num L 5, num L 544, num L 192,
    hn, hr, hh, mul_zero, zero_add, add_zero] at hm hf
  have he : algebraMap ℂ F e * L R ^ 2 = 0 := by
    linear_combination hm/4 + hf/64
  exact sq_eq_zero_iff.mp ((mul_eq_zero.mp he).resolve_left
    ((_root_.map_ne_zero (algebraMap ℂ F)).mpr h.nonzero))

def rat {R : F} (hr : Transcendental ℂ R) : RatFunc ℂ →ₐ[ℂ] F :=
  RatFunc.liftAlgHom (aeval R)
    (nonZeroDivisors_le_comap_nonZeroDivisors_of_injective _ (transcendental_iff_injective.mp hr))

theorem rat_poly (hr : Transcendental ℂ R) (p : ℂ[X]) :
    rat hr (algebraMap ℂ[X] (RatFunc ℂ) p) = aeval R p := by
  unfold rat
  simpa using RatFunc.liftAlgHom_apply_div (aeval R)
    (nonZeroDivisors_le_comap_nonZeroDivisors_of_injective _ (transcendental_iff_injective.mp hr))
    p 1

theorem root (hr : Transcendental ℂ R) :
    rat hr (algebraMap ℂ[X] (RatFunc ℂ) X) = R := by rw [rat_poly, aeval_X]

theorem root_mem (hr : Transcendental ℂ R) : R ∈ (rat hr).fieldRange :=
  ⟨_, root hr⟩

theorem fourth_mem (hr : Transcendental ℂ R) (h : FastEquations R H W e a b d A B D) :
    H ∈ (rat hr).fieldRange := by
  let _ := charZero_of_injective_algebraMap (algebraMap ℂ F).injective
  have hd : 12*R - algebraMap ℂ F b ≠ 0 := by
    intro he
    have he' : algebraMap ℂ F (b/12) = R := by
      rw [map_div₀, map_ofNat, div_eq_iff (by norm_num)]
      linear_combination -he
    apply hr
    rw [← he']
    exact isAlgebraic_algebraMap _
  have he : H = (36*algebraMap ℂ F e*R^2 + algebraMap ℂ F a*R +
      algebraMap ℂ F d)/(12*R - algebraMap ℂ F b) := by
    apply (eq_div_iff hd).mpr
    linear_combination -h.m8
  let K := (rat hr).fieldRange
  have hm := root_mem hr
  rw [he]
  exact div_mem (add_mem (add_mem (mul_mem (mul_mem (ofNat_mem _ 36) (K.algebraMap_mem e))
    (pow_mem hm 2)) (mul_mem (K.algebraMap_mem a) hm)) (K.algebraMap_mem d))
    (sub_mem (mul_mem (ofNat_mem _ 12) hm) (K.algebraMap_mem b))

theorem horizontal_poly (hl : L R = 0) (p : ℂ[X]) : L (aeval R p) = 0 := by
  induction p using Polynomial.induction_on' with
  | add p q hp hq => rw [map_add, map_add, hp, hq, add_zero]
  | monomial n c =>
    rw [← C_mul_X_pow_eq_monomial, map_mul, map_pow, aeval_C, aeval_X,
      L.leibniz, L.map_algebraMap, L.leibniz_pow, hl]
    simp

theorem horizontal_range (hr : Transcendental ℂ R) (hl : L R = 0) :
    ∀ a ∈ (rat hr).range, L a = 0 := by
  rintro _ ⟨f,rfl⟩
  change L (rat hr f) = 0
  induction f using RatFunc.induction_on with
  | _ p q _ =>
    rw [map_div₀, rat_poly, rat_poly, L.leibniz_div, horizontal_poly hl, horizontal_poly hl]
    simp

end

end QS.ParticularAlg.Fast
