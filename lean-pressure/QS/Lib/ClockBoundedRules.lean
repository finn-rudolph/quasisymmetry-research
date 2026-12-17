module

public import QS.Lib.ClockBoundedRows
public import QS.Lib.ClockBoundedOscillator
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! Specializations of the common integer polynomial calculation.
All rewrite rules are either true by the profile and speed hypotheses
or obtained directly from the equations on the same jet. -/

public section

namespace QS.ClockCurve.Curve.Bounded

open ActiveClock Packed IntegerJet Coeffs Divergent.Eliminate

variable {u : Curve} {w : EndPlace u} {J : IntegerJet w 2 2} {t : ℂ}

theorem vanish {X : ℕ → ℂ} {i : ℕ} (h : X i = 0) : Rule.Holds ⟨1,[i],zeroP⟩ X := by
  simpa only [Rule.Holds,List.map_cons,List.map_nil,List.prod_cons,List.prod_nil,h,
    zero_mul,mul_zero] using nil_gives X

theorem post_valid (J : IntegerJet w 2 2) (t : ℂ) : Valid (env J t) post := by
  intro s hs
  simp only [post,List.mem_cons,List.not_mem_nil,or_false] at hs
  rcases hs with rfl|rfl
  · change Gives (env J t) (const (-1)) (((1:ℤ):ℂ)*(Complex.I*(Complex.I*1)))
    rw [mul_one,Int.cast_one,one_mul,← pow_two,Complex.I_sq]
    simpa only [Int.cast_neg,Int.cast_one] using Packed.num (env J t) (-1)
  · change Gives (env J t) (const 1) (((1:ℤ):ℂ)*(u.n*(u.n⁻¹*1)))
    rw [mul_one,mul_inv_cancel₀ u.nn,mul_one]
    exact Packed.num _ _

theorem start_valid (J : IntegerJet w 2 2) (t : ℂ) {δ c₀ : ℂ} {r4 c48 : ℤ}
    (hr : 4*(w.index u.k:ℂ) = r4) (hp : u.Signature δ c₀)
    (hd : 4*δ = 2-r4) (hc : 48*c₀ = c48) :
    Valid (env J t) (start r4 c48) := by
  intro s hs
  simp only [start,List.mem_cons,List.not_mem_nil,or_false] at hs
  rcases hs with rfl|rfl|rfl|rfl|rfl
  · change Gives (env J t) (const r4) (((4:ℤ):ℂ)*((w.index u.k:ℂ)*1))
    rw [mul_one,Int.cast_ofNat,hr]
    exact Packed.num _ _
  · exact vanish (X := env J t) (i := 26) hp.1
  · exact vanish (X := env J t) (i := 29) hp.2.1
  · change Gives (env J t) _ (((4:ℤ):ℂ)*(env J t 25*1))
    have he : env J t 27 - env J t 25 = δ := hp.2.2.1
    have hh : ((4:ℤ):ℂ)*(env J t 25*1) = ((4:ℤ):ℂ)*env J t 27 + ((r4:ℂ)-((2:ℤ):ℂ)) := by
      rw [Int.cast_ofNat,Int.cast_ofNat]
      linear_combination -4*he - hd
    rw [hh]
    exact ((num _ 4).mul (var _ 27)).add (Divergent.gives_sub (num _ r4) (num _ 2))
  · change Gives (env J t) _ (((48:ℤ):ℂ)*(env J t 28*1))
    have he : env J t 28 - env J t 30 = c₀ := hp.2.2.2
    have hh : ((48:ℤ):ℂ)*(env J t 28*1) = ((48:ℤ):ℂ)*env J t 30 + (c48:ℂ) := by
      rw [Int.cast_ofNat]
      linear_combination 48*he + hc
    rw [hh]
    exact ((num _ 48).mul (var _ 30)).add (num _ _)

theorem Frame.equations (h : Frame J t) (hh : Rows J t) :
    ∀ s ∈ steps, Gives (env J t) s.eqn 0 := by
  intro s hs
  simp only [steps,List.mem_cons,List.not_mem_nil,or_false] at hs
  rcases hs with (rfl|rfl|rfl|rfl|rfl|rfl|rfl)
  · exact h.ric_eq 0 (by decide)
  · exact h.osc_eq (by decide) slot22 h.cos22 h.sin22 (l := 1) (by decide)
  · exact h.osc_eq (by decide) slot31 h.cos31 h.sin31 le_rfl
  · exact h.ric_eq 1 (by decide)
  · exact hh.lower
  · exact h.osc_eq (by decide) slot22 h.cos22 h.sin22 le_rfl
  · exact h.osc_eq (by decide) slot33 h.cos33 h.sin33 le_rfl

theorem Frame.valid (h : Frame J t) (hh : Rows J t) {r4 c48 : ℤ} {matched : Bool}
    (hi : Valid (env J t) (start r4 c48))
    (hm : if matched then 72*env J t 15 = Complex.I*u.n^3 else env J t 15 = 0) :
    Valid (env J t) (rules r4 c48 matched) := by
  have hp := post_valid J t
  refine Divergent.Eliminate.append (derive_valid hp ?_ (h.equations hh)) hp
  refine Divergent.Eliminate.append hi ?_
  intro s hs
  obtain rfl := List.mem_singleton.mp hs
  cases matched
  · exact vanish (X := env J t) (i := 15) hm
  · change Gives (env J t) (times (v 0) cube) (((72:ℤ):ℂ)*(env J t 15*1))
    change 72*env J t 15 = Complex.I*u.n^3 at hm
    rw [Int.cast_ofNat,mul_one,hm,pow_succ]
    exact (var _ 0).mul ((var _ 2).square.mul (var _ 2))

end QS.ClockCurve.Curve.Bounded
