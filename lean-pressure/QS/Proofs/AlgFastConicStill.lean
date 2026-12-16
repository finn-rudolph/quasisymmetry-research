module

public import QS.Proofs.AlgFastConicFixed
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! Elementary stationary cases. For p nonzero and beta zero,
the radial equation leaves three possible pairs of normalized tilt
and radial speed. The quartic fixes the remaining square in each. -/

@[expose] public section

namespace QS.Conic20

open IndependentClock

noncomputable section

variable {K : Type*} [Field K] [CharZero K] {x u v a b s m : K}

def Shapes (x u v a b s : K) :=
  (x = 0 ∧ u = 0 ∧ v = 0 ∧ s^2+4*a^4 = 0) ∨
  (∃ j, j^2+1 = 0 ∧ v+j*u = 0 ∧ b-j*(a+2*u) = 0 ∧ (x+4*u)*a+x*u = 0 ∧
    2*s-j*(x*u+x*a+4*u*a-4*a^2-8*u^2) = 0) ∨
  (b = 0 ∧ s = 0 ∧
    ((x = 0 ∧ u = 0 ∧ a = 0) ∨
     (v = 0 ∧ u = 0 ∧ a = 0) ∨
     (u ≠ 0 ∧ ((x = 0 ∧ a = 0 ∧ v^2 = u^2) ∨
      (x = 0 ∧ 3*a = 2*u ∧ 117*v^2+145*u^2 = 0) ∨
      (x = u ∧ a = u ∧ v = 0)))))

namespace Fixed

private theorem tilt (h : Fixed x 0 0 a b s m) (hx : x ≠ 0) : a = 0 ∧ b = 0 ∧ s = 0 := by
  have hm : m = -x := by
    apply add_eq_zero_iff_eq_neg.mp
    apply (mul_eq_zero.mp (show (m+x)*x = 0 by linear_combination h.dx)).resolve_right hx
  subst m
  have hs : s = x*b := by linear_combination h.db
  subst s
  have ha : a*(4*a+x) = 0 := by linear_combination -h.da
  have hd := h.ds
  unfold spin at hd
  have hi : x*b*(20*a+14*x) = 0 := by linear_combination -hd
  have hb : b = 0 := by
    by_contra hb
    have hh := (mul_eq_zero.mp hi).resolve_left (mul_ne_zero hx hb)
    apply hx
    rcases mul_eq_zero.mp ha with ha|ha
    · linear_combination hh/14-10*ha/7
    · linear_combination hh/9-5*ha/9
  subst b
  refine ⟨?_,rfl,mul_zero _⟩
  rcases mul_eq_zero.mp ha with ha|ha
  · exact ha
  have he : a = -x/4 := by linear_combination ha/4
  subst a
  have hq := h.q
  unfold quart at hq
  exact (pow_ne_zero 4 hx (by linear_combination 8*hq/105)).elim

theorem absent (h : Fixed x 0 v a b s m) : Shapes x 0 v a b s := by
  by_cases hv : v = 0
  · subst v
    by_cases hx : x = 0
    · subst x
      refine .inl ⟨rfl,rfl,rfl,?_⟩
      have hh := h.q
      unfold quart at hh
      linear_combination hh/8
    obtain ⟨ha,hb,hs⟩ := h.tilt hx
    exact .inr (.inr ⟨hb,hs,.inr (.inl ⟨rfl,rfl,ha⟩)⟩)
  have hb := (mul_eq_zero.mp (show b*v = 0 by linear_combination -h.dp)).resolve_right hv
  subst b
  have hs : s = 0 := by linear_combination h.db
  have hm : m = -a := add_eq_zero_iff_eq_neg.mp
    ((mul_eq_zero.mp (show (m+a)*v = 0 by linear_combination h.dt)).resolve_right hv)
  subst m
  have hx : x*(x-a) = 0 := by linear_combination h.dx
  have ha : a = 0 := by
    apply eq_zero_of_pow_eq_zero (n := 2)
    rcases mul_eq_zero.mp hx with hx|hx
    · linear_combination (a*hx-h.da)/6
    · linear_combination (a*hx-h.da)/5
  subst a
  have he : x = 0 := eq_zero_of_pow_eq_zero (n := 2) (by linear_combination hx)
  exact .inr (.inr ⟨rfl,hs,.inl ⟨he,rfl,rfl⟩⟩)

theorem constant (h : Fixed x u v a 0 s m) (hu : u ≠ 0) : Shapes x u v a 0 s := by
  have hs : s = 0 := by linear_combination h.db
  subst s
  have hm : m = -a := add_eq_zero_iff_eq_neg.mp
    ((mul_eq_zero.mp (show (m+a)*u = 0 by linear_combination h.dp)).resolve_right hu)
  subst m
  refine .inr (.inr ⟨rfl,rfl,.inr (.inr ⟨hu,?_⟩)⟩)
  have hq := h.q
  unfold quart at hq
  by_cases ha : a = 0
  · subst a
    have hx : x = 0 := eq_zero_of_pow_eq_zero (n := 2) (by linear_combination h.dx)
    subst x
    exact .inl ⟨rfl,rfl,sub_eq_zero.mp ((mul_eq_zero.mp
      (show u^2*(v^2-u^2) = 0 by linear_combination hq/64)).resolve_left (pow_ne_zero _ hu))⟩
  right
  rcases mul_eq_zero.mp (show x*(x-a) = 0 by linear_combination h.dx) with hx|hx
  · subst x
    have he := (mul_eq_zero.mp (show a*(3*a-2*u) = 0 by linear_combination -h.da/2)).resolve_left ha
    refine .inl ⟨rfl,sub_eq_zero.mp he,?_⟩
    rw [show a = 2*u/3 by linear_combination he/3] at hq
    apply (mul_eq_zero.mp (show u^2*(117*v^2+145*u^2) = 0 by
      linear_combination 81*hq/32)).resolve_left (pow_ne_zero _ hu)
  have he := sub_eq_zero.mp hx
  subst x
  have he := sub_eq_zero.mp ((mul_eq_zero.mp
    (show a*(a-u) = 0 by linear_combination -h.da/5)).resolve_left ha)
  subst a
  refine .inr ⟨rfl,rfl,?_⟩
  exact eq_zero_of_pow_eq_zero (n := 2) ((mul_eq_zero.mp
    (show u^2*v^2 = 0 by linear_combination -hq/54)).resolve_left (pow_ne_zero _ hu))

end Fixed
end

end QS.Conic20
