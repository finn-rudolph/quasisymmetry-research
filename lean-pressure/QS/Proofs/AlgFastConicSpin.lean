module

public import QS.Proofs.AlgFastConicStill
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! The stationary case with nonzero angular speed. The two planar
equations give an isotropic pair. At x = 0 the radial equation factors
through a. At x = -m it factors as (4a-m)(u-a). Only a few univariate
quartic evaluations are then needed. -/

@[expose] public section

namespace QS.Conic20

open IndependentClock

noncomputable section

namespace Fixed

variable {K : Type*} [Field K] [CharZero K] {x u v a b s m j : K}

private def atJ (x u a m j : K) :=
  Fixed x u (-j*u) a (j*(a+m)) (-m*(j*(a+m))) m

omit [CharZero K] in
private theorem angular_eq (h : atJ x u a m j) (hj : j^2 = -1) :
    (4*(2*a-m)*(m-2*u)-5*x^2-9*x*u-12*x*a+5*x*m)*(a+m)+5*x^2*u+13*x*u*a = 0 := by
  have hn : j ≠ 0 := fun he => by simp [he] at hj
  apply (mul_eq_zero.mp (show j*((4*(2*a-m)*(m-2*u)-5*x^2-9*x*u-12*x*a+5*x*m)*(a+m)+
    5*x^2*u+13*x*u*a) = 0 from ?_)).resolve_left hn
  have hh := h.ds
  unfold spin at hh
  linear_combination hh+4*j*u*(a+m)^2*hj

private theorem centred (h : atJ 0 u a m j) (hu : u ≠ 0)
    (hk : a+m ≠ 0) (hj : j^2 = -1) : a = 0 ∧ m = 2*u := by
  have hd := angular_eq h hj
  have hf := (mul_eq_zero.mp (show ((2*a-m)*(m-2*u))*(a+m) = 0 by
    linear_combination hd/4)).resolve_right hk
  have hm : m = 2*u := by
    rcases mul_eq_zero.mp hf with he|he
    · have ha := (mul_eq_zero.mp (show u*a = 0 by
        linear_combination h.da/4 + a*he/2)).resolve_left hu
      exact (hk (by linear_combination 3*ha-he)).elim
    exact sub_eq_zero.mp he
  subst m
  refine ⟨?_,rfl⟩
  rcases mul_eq_zero.mp (show a*(a-2*u) = 0 by linear_combination -h.da/4) with ha|ha
  · exact ha
  have hz := sub_eq_zero.mp ha
  subst a
  have hq := h.q
  unfold quart at hq
  ring_nf at hq
  simp only [show j^4 = 1 by rw [show 4=2*2 by rfl,pow_mul,hj];norm_num,hj] at hq
  exact (pow_ne_zero 4 hu (by linear_combination -hq/1152)).elim

private theorem other (h : atJ (-m) u a m j) (hu : u ≠ 0)
    (hk : a+m ≠ 0) (hj : j^2 = -1) : a = u ∧ m = 2*u := by
  have hd := angular_eq h hj
  have hj4 : j^4 = 1 := by rw [show 4=2*2 by rfl,pow_mul,hj];norm_num
  rcases mul_eq_zero.mp (show (4*a-m)*(u-a) = 0 by linear_combination h.da) with ha|ha
  · have hm : m = 4*a := by linear_combination -ha
    subst m
    have hn : a ≠ 0 := fun he => hk (by rw [he]; ring)
    have hh := (mul_eq_zero.mp (show a^2*(5*a-2*u) = 0 by
      linear_combination -hd/144)).resolve_left (pow_ne_zero _ hn)
    have he : a = 2*u/5 := by linear_combination hh/5
    subst a
    have hq := h.q
    unfold quart at hq
    ring_nf at hq
    simp only [hj4,hj] at hq
    exact (pow_ne_zero 4 hu (by linear_combination 625*hq/152320)).elim
  have he := (sub_eq_zero.mp ha).symm
  subst a
  refine ⟨rfl,?_⟩
  by_contra hn
  have hm := sub_ne_zero.mpr hn
  have h₂ := (mul_eq_zero.mp (show (m-2*u)*(7*m^2-4*u^2) = 0 by
    linear_combination -hd/2)).resolve_left hm
  have hq := h.q
  unfold quart at hq
  ring_nf at hq
  simp only [hj4,hj] at hq
  have h₃ := (mul_eq_zero.mp (show
      (m-2*u)*(7*m^3+14*m^2*u+64*m*u^2+48*u^3) = 0 by
    linear_combination hq/2)).resolve_left hm
  have h₁ := (mul_eq_zero.mp (show u^2*(17*m+14*u) = 0 by
    linear_combination (h₃-(m+2*u)*h₂)/4)).resolve_left (pow_ne_zero _ hu)
  exact pow_ne_zero 2 hu (by linear_combination (289*h₂-7*(17*m-14*u)*h₁)/216)

theorem rotating (h : Fixed x u v a b s m) (hu : u ≠ 0) (hb : b ≠ 0) :
    Shapes x u v a b s := by
  have hv := (mul_eq_zero.mp (show b*(v^2+u^2) = 0 by
    linear_combination u*h.dt-v*h.dp)).resolve_left hb
  obtain ⟨j,rfl⟩ : ∃ j, v = -j*u := ⟨-(v/u),by rw [neg_neg,div_mul_cancel₀ _ hu]⟩
  have hj : j^2 = -1 := by
    apply add_eq_zero_iff_eq_neg.mp
    exact (mul_eq_zero.mp (show (j^2+1)*u^2 = 0 by linear_combination hv)).resolve_right
      (pow_ne_zero _ hu)
  have he := sub_eq_zero.mp ((mul_eq_zero.mp
    (show (b-j*(a+m))*u = 0 by linear_combination h.dt)).resolve_right hu)
  subst b
  have hk := right_ne_zero_of_mul hb
  have hs : s = -m*(j*(a+m)) := by linear_combination h.db
  subst s
  refine .inr (.inl ⟨j,by linear_combination hj,by ring,?_⟩)
  rcases mul_eq_zero.mp (show x*(x+m) = 0 by linear_combination h.dx) with hx|hx
  · subst x
    obtain ⟨rfl,rfl⟩ := centred h hu hk hj
    exact ⟨by ring,by ring,by ring⟩
  have hx' := add_eq_zero_iff_eq_neg.mp hx
  subst x
  obtain ⟨rfl,rfl⟩ := other h hu hk hj
  exact ⟨by ring,by ring,by ring⟩

theorem classify (h : Fixed x u v a b s m) : Shapes x u v a b s := by
  by_cases hu : u = 0
  · subst u; exact h.absent
  by_cases hb : b = 0
  · subst b; exact h.constant hu
  exact h.rotating hu hb

end Fixed
end

end QS.Conic20
