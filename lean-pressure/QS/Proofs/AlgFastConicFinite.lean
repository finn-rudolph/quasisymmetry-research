module

public import QS.Proofs.AlgFastConicView
public import QS.Proofs.AlgFastConicDescent
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp

/-! Read the p chart of the original residue. No algebraicity
assumption is needed on its coordinates. The sign of an isotropic
point is complex because it satisfies j² = -1. -/

@[expose] public section

namespace QS.Conic20

open ParticularAlg ParticularAlg.Fast.Branch IndependentClock

noncomputable section

variable {R : Subalgebra ℂ Germ} {L : Type} [Field L] [Algebra ℂ L]
  {π : R.toSubring →+* L} {e : Germ} {y : ℕ → L} {w : Polar}
  {v : Place w.k w.G} {z : Germ} {a : L}

section
variable {k G : Germ} {v' : Place k G}

theorem Seen.atVal (h : Seen π z a) (c : Centre v'.V π) {b : ℂ}
    (hb : a = algebraMap ℂ L b) : v'.At z b :=
  v'.small_iff.mpr (((h.sub (Seen.scalar c b)).small c).mpr (sub_eq_zero.mpr hb))

theorem Seen.vanish (h : Seen π z a) (c : Centre v'.V π) (ha : a = 0) : v'.Small z :=
  v'.small_iff.mpr ((h.small c).mpr ha)

end

structure Ratios (π : R.toSubring →+* L) (v : Place w.k w.G) (y : ℕ → L) : Prop where
  finite : FiniteFace w v
  x : Seen π w.x (y 4/y 5)
  t : Seen π w.v (y 12/y 5)
  a : Seen π w.a (y 40/y 5)
  b : Seen π w.B (y 41/y 5)
  s : Seen π w.S (y 42/y 5^2)

theorem View.ratios (q : View π w e y) (c : Centre v.V π) (hp : y 5 ≠ 0) :
    Ratios π v y := by
  obtain ⟨hn,r⟩ := q.finite_p hp
  have hr {u : Germ} {i : ℕ} (hi : i ≠ 42) (hu : Seen π (w.c*u) (Slice.chart y 5 i)) :
      Seen π (u*w.c) (y i/y 5) := by
    rw [mul_comm,div_eq_inv_mul]
    simpa only [Slice.chart,hi,↓reduceIte,pow_one] using hu
  have hs : Seen π w.S (y 42/y 5^2) := by
    rw [Polar.S,mul_comm,div_eq_inv_mul,← inv_pow]
    exact r.s
  have hx := hr (by decide) r.x
  have ht := hr (by decide) r.t
  have ha := hr (by decide) r.a
  have hb := hr (by decide) r.b
  exact ⟨⟨hn,r.zero.vanish c rfl,hx.mem c,ht.mem c,ha.mem c,hb.mem c,hs.mem c⟩,
    hx,ht,ha,hb,hs⟩

namespace Ratios

variable (q : Ratios π v y) (c : Centre v.V π)
include q c

theorem isotropic [CharZero L] (hp : y 5 ≠ 0) (g : Shell.IsotropicCone y) :
    Face w v := by
  obtain ⟨j,hj,ht,hb,ha,hs⟩ := g
  obtain ⟨k,hk,hj'⟩ := sign hj
  let u : Signed w := ⟨q.finite.hp,k,hk⟩
  have hm : Seen π u.J j := hj' ▸ Seen.scalar c k
  have h₂ := Seen.two π
  have h₄ := Seen.four π
  have hi : Seen π (2:Germ)⁻¹ (2:L)⁻¹ := h₂.inv (by norm_num)
  refine .iso u q.finite ⟨q.t.atVal c ?_,(q.b.sub (hm.mul (q.a.add h₂))).vanish c ?_,
    ?_,(((h₄.mul q.a).add (q.a.mul q.x)).add q.x).vanish c ?_⟩
  · change y 12/y 5 = algebraMap ℂ L (-k)
    rw [map_neg,hj',div_eq_iff hp]
    linear_combination ht
  · field_simp
    linear_combination hb
  · rw [div_eq_mul_inv]
    apply (q.s.sub (hm.mul (((((q.x.mul ((Seen.one π).add q.a)).mul hi).add
      (h₂.mul q.a)).sub (h₂.mul (q.a.pow 2))).sub h₄))).vanish c
    field_simp
    linear_combination hs
  · field_simp
    linear_combination ha

theorem straight [CharZero L] (hp : y 5 ≠ 0) (hb : y 41 = 0) (hs : y 42 = 0)
    (hg : (y 4 = 0 ∧ y 40 = 0 ∧ y 12^2 = y 5^2) ∨
      (y 4 = 0 ∧ 3*y 40 = 2*y 5 ∧ 117*y 12^2+145*y 5^2 = 0) ∨
      (y 4 = y 5 ∧ y 40 = y 5 ∧ y 12 = 0)) : Face w v := by
  have hB := q.b.vanish c (by rw [hb,zero_div])
  have hS := q.s.vanish c (by rw [hs,zero_div])
  rcases hg with ⟨hx,ha,ht⟩|⟨hx,ha,ht⟩|⟨hx,ha,ht⟩
  · refine .angle q.finite ⟨q.x.vanish c (by rw [hx,zero_div]),q.a.vanish c
      (by rw [ha,zero_div]),hS.add hB.two,?_⟩
    have h₂ := Seen.two π
    apply (((q.b.add (h₂.mul q.t)).pow 2).sub (h₂.mul ((Seen.one π).add (q.t.pow 2)))).vanish c
    rw [hb,zero_div,zero_add,mul_pow,div_pow,ht,div_self (pow_ne_zero _ hp)]
    norm_num
  · refine .stationary q.finite (.inl ⟨q.x.atVal c (by rw [hx,zero_div,map_zero]),
      q.a.atVal c ?_,(q.t.pow 2).atVal c ?_,hB,hS⟩)
    · rw [map_div₀,map_ofNat,map_ofNat]
      field_simp
      linear_combination ha
    rw [map_div₀,map_neg,map_ofNat,map_ofNat]
    field_simp
    linear_combination ht
  exact .stationary q.finite (.inr ⟨q.x.atVal c (by rw [hx,div_self hp,map_one]),
    q.a.atVal c (by rw [ha,div_self hp,map_one]),
    (q.t.pow 2).atVal c (by rw [ht,zero_div,map_zero]; norm_num),hB,hS⟩)

end Ratios
end

end QS.Conic20
