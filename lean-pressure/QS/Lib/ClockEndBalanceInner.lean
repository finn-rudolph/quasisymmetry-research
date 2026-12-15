module

public import QS.Lib.ClockEndBalanceEdge
import Mathlib.Tactic.Linarith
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

/-- X152 C §5. The first scaled cosine may match, but no
degree-three input matches at the same time. -/
theorem first_raw (hr : w.index u.k = 1/2) (ha : a ≠ 0) :
    -3*u.n^3*a/10 = 0 := sorry

/-- X152 C §5 with limiting spin ratio zero. -/
theorem edge_raw (ha : a = 0) :
    Edge (w.index u.k) 1 (4*u.n^3*(2*w.index u.k-1)*(w.index u.k-1)^2/5) := sorry

/-- X152 I §2. At power 2/3, U and X are the k correction and first
cosine amplitude in the phase parameter. The nonzero leading spin
amplitude v is arbitrary. -/
theorem fractional_raw (ha : a = 0) (hr : w.index u.k = 3/4) (hy : w.index u.Y = 1/2)
    (hb : b = 1/4) :
    ∃ v U X : ℂ, v ≠ 0 ∧ -5*u.n^2*(U+X-2*v^2)/4 = 0 ∧ -35*u.n^2*X/16 = 0 ∧
      (X = 0 → U = 2*v^2 → -Complex.I*u.n^3*v^2/10 = 0) := sorry

theorem rates : a = 0 ∧ w.index u.k = 3/4 ∧ w.index u.Y = 1/2 ∧ b = 1/4 := by
  have ha : a = 0 := by
    by_contra he
    have hh := h.first_raw (by linarith [h.pair.ma he]) he
    exact absurd hh (div_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num)
      (pow_ne_zero 3 u.nn)) he) (by norm_num))
  refine ⟨ha,h.eqs.inner_second ((div_lt_div_right_of_neg w.pole).mpr h.lt) ha ?_ rfl⟩
  rcases (h.edge_raw ha).reduce (Or.inl rfl) with he|he
  · have hp := (div_eq_zero_iff.mp he).resolve_right (by norm_num)
    rcases mul_eq_zero.mp hp with he|he
    · have hv := (mul_eq_zero.mp he).resolve_left (mul_ne_zero (by norm_num) (pow_ne_zero 3 u.nn))
      have hh : 2*w.index u.k-1 = 0 := by exact_mod_cast hv
      exact Or.inl (by linarith)
    · have hv := sub_eq_zero.mp (eq_zero_of_pow_eq_zero he)
      exact Or.inr (Or.inl (by exact_mod_cast hv))
  exact Or.inr (Or.inr (by simpa only [mul_one] using he))

theorem impossible : False := by
  obtain ⟨ha,hr,hy,hb⟩ := h.rates
  obtain ⟨v,U,X,hv,hq,hm,hn⟩ := h.fractional_raw ha hr hy hb
  have hz : X = 0 := (mul_eq_zero.mp ((div_eq_zero_iff.mp hm).resolve_right (by norm_num))).resolve_left
    (mul_ne_zero (by norm_num) (pow_ne_zero 2 u.nn))
  have hu := (mul_eq_zero.mp ((div_eq_zero_iff.mp hq).resolve_right (by norm_num))).resolve_left
    (mul_ne_zero (by norm_num) (pow_ne_zero 2 u.nn))
  have hh : U = 2*v^2 := by linear_combination hu-hz
  exact absurd (hn hz hh) (div_ne_zero (mul_ne_zero (mul_ne_zero
    (neg_ne_zero.mpr Complex.I_ne_zero) (pow_ne_zero 3 u.nn)) (pow_ne_zero 2 hv)) (by norm_num))

end Inner

theorem no_inner (h : Signed w s) (hn : u.Y ≠ 0) (hl : w.o u.Y < 0)
    (hi : w.o u.k < w.o u.Y) : False := by
  obtain ⟨a,b,f,hf⟩ := inner_data h hn hl hi
  obtain rfl := hf.inner_sign rfl
  exact Inner.impossible (show Inner w a b from ⟨h,hn,hl,hi,f,hf⟩)

end QS.ClockCurve.Curve.Rates
