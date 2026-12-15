module

public import QS.Lib.ClockEndBalanceEdge
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum

/-! When Y diverges more slowly than k, its own index enters the
leading equation. The last match has Y of index 1/2 and k of index
3/4. In this case the orders 1/3 and 2/3 are measured relative to k. -/

@[expose] public section

namespace QS.ClockCurve.Curve.Rates

variable {u : Curve} {w : EndPlace u} {s : ℚ} {a b : ℂ}

structure Inner (w : EndPlace u) (a b : ℂ) : Prop where
  sign : Signed w 1
  ny : u.Y ≠ 0
  pole : w.o u.Y < 0
  lt : w.o u.k < w.o u.Y
  pair : Pair w u.Y a b
  eqs : Balance (w.index u.k) 1 (w.index u.Y) 1 0 a b

namespace Inner

variable (h : Inner w a b)
include h

theorem coupled : Coupled.Data w 1 0 a 0 := by
  have hz : AtValue w (u.Y/u.k) 0 := by
    apply Coupled.zero
    exact Or.inr (by rw [w.law.div h.ny u.nk]; exact sub_pos.mpr h.lt)
  obtain ⟨a',b',f⟩ := pairs h.sign u.state.1 u.nk h.sign.hk.le le_rfl hz.regular
  have he := h.pair.ha.unique f.ha
  have ha : a = a' := mul_left_cancel₀ u.nn (mul_left_cancel₀ Complex.I_ne_zero he)
  have hv : AtValue w (u.cosMode 2 2/(u.K*u.k)) 0 := by
    have hh := h.pair.hb.mul hz
    rw [mul_zero] at hh
    convert hh using 1
    have hk := u.nk
    have hK := u.nK
    have hy := h.ny
    field_simp
  have hb : b' = 0 := by
    have hh := f.hb.unique hv
    exact (mul_eq_zero.mp ((mul_eq_zero.mp hh).resolve_left Complex.I_ne_zero)).resolve_left
      (pow_ne_zero 2 u.nn)
  subst a' b'
  exact ⟨h.sign,hz,f,by norm_num⟩

theorem not_quarter (ha : a = 0) : 4*w.index u.k ≠ 1 := by
  intro he
  have hr : w.index u.k = 1/4 := by linarith
  have hi : w.index u.Y < w.index u.k := (div_lt_div_right_of_neg w.pole).mpr h.lt
  have hb : b = 0 := by by_contra hn; linarith [h.eqs.mb hn]
  have hc := h.eqs.c
  rw [column,ha,hb,hr] at hc
  have hh : (w.index u.Y:ℂ)^2 + w.index u.Y/2 - 3/2 = 0 := by
    push_cast at hc
    linear_combination hc
  have hf : (w.index u.Y)^2 + w.index u.Y/2 - 3/2 = 0 := by
    apply (show Function.Injective (fun x : ℚ => (x:ℂ)) from Rat.cast_injective)
    push_cast
    exact hh
  nlinarith [h.eqs.pos]

/-- X152 I §2. At power 2/3, U and X are the k correction and first
cosine amplitude in the phase parameter. The nonzero leading spin
amplitude v is arbitrary. -/
theorem fractional_raw (ha : a = 0) (hr : w.index u.k = 3/4) (hy : w.index u.Y = 1/2)
    (hb : b = 1/4) (hm : AtValue w (u.cosMode 3 3/u.k^4) (Complex.I*(u.n^3*(1/72)))) :
    ∃ v U X : ℂ, v ≠ 0 ∧ -5*u.n^2*(U+X-2*v^2)/4 = 0 ∧ -35*u.n^2*X/16 = 0 ∧
      (X = 0 → U = 2*v^2 → -Complex.I*u.n^3*v^2/10 = 0) := sorry

variable (hc : Coupled.test = true)
include hc

theorem rates : a = 0 ∧ w.index u.k = 3/4 ∧ w.index u.Y = 1/2 ∧ b = 1/4 ∧
    AtValue w (u.cosMode 3 3/u.k^4) (Complex.I*(u.n^3*(1/72))) := by
  obtain ⟨l,m,hv⟩ := h.coupled.result hc
    (h.coupled.waves (by norm_num) (fun he => by linarith [w.positive h.sign.hk]))
  have he := hv.eq
  rw [Rat.cast_one,Coupled.inner] at he
  have ha : a = 0 := by
    by_contra hn
    have hr : w.index u.k = 1/2 := by linarith [h.pair.ma hn]
    have hl : l = 0 := by by_contra hh; linarith [hv.ml hh]
    have hm : m = 0 := by by_contra hh; linarith [hv.mm hh]
    rw [hr,hl,hm] at he
    push_cast at he
    exact hn (by linear_combination he/36)
  have hl : l = 0 := by by_contra hh; exact h.not_quarter ha (hv.ml hh)
  rw [ha,hl] at he
  have hr : w.index u.k = 1/2 ∨ w.index u.k = 1 ∨ w.index u.k = 3/4 := by
    by_cases hm : m = 0
    swap
    · exact Or.inr (Or.inr (by linarith [hv.mm hm]))
    rw [hm] at he
    have hh : (2*(w.index u.k:ℂ)-1)*(w.index u.k-1)^2 = 0 := by linear_combination -he/96
    rcases mul_eq_zero.mp hh with he'|he'
    · have hf : 2*w.index u.k-1 = 0 := by exact_mod_cast he'
      exact Or.inl (by linarith)
    exact Or.inr (Or.inl (by exact_mod_cast sub_eq_zero.mp (eq_zero_of_pow_eq_zero he')))
  obtain ⟨hr,hy,hb⟩ := h.eqs.inner_second ((div_lt_div_right_of_neg w.pole).mpr h.lt) ha hr rfl
  rw [hr] at he
  push_cast at he
  have hm : m = 1/72 := by linear_combination he/216
  exact ⟨ha,hr,hy,hb,by rw [← hm]; exact hv.three⟩

theorem impossible : False := by
  obtain ⟨ha,hr,hy,hb,hv⟩ := h.rates hc
  obtain ⟨v,U,X,hv,hq,hm,hn⟩ := h.fractional_raw ha hr hy hb hv
  have hz : X = 0 := (mul_eq_zero.mp ((div_eq_zero_iff.mp hm).resolve_right (by norm_num))).resolve_left
    (mul_ne_zero (by norm_num) (pow_ne_zero 2 u.nn))
  have hu := (mul_eq_zero.mp ((div_eq_zero_iff.mp hq).resolve_right (by norm_num))).resolve_left
    (mul_ne_zero (by norm_num) (pow_ne_zero 2 u.nn))
  have hh : U = 2*v^2 := by linear_combination hu-hz
  exact absurd (hn hz hh) (div_ne_zero (mul_ne_zero (mul_ne_zero
    (neg_ne_zero.mpr Complex.I_ne_zero) (pow_ne_zero 3 u.nn)) (pow_ne_zero 2 hv)) (by norm_num))

end Inner

theorem no_inner (hc : Coupled.test = true) (h : Signed w s) (hn : u.Y ≠ 0) (hl : w.o u.Y < 0)
    (hi : w.o u.k < w.o u.Y) : False := by
  obtain ⟨a,b,f,hf⟩ := inner_data h hn hl hi
  obtain rfl := hf.inner_sign rfl
  exact Inner.impossible (show Inner w a b from ⟨h,hn,hl,hi,f,hf⟩) hc

end QS.ClockCurve.Curve.Rates
