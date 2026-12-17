module

public import QS.Lib.ClockZeroPlaceOppositeRows
public import QS.Lib.ClockDiskInputCurve
import QS.Lib.CertSum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.IntervalCases

/-!
# Unrestricted C₄₂ in the exceptional chart

Only at exponent one is this equation needed. The two scaled seventh
jets fit into the slots freed by shifting the oscillator indices up by
twenty. The new slots 22 to 24 receive the extra disk parameters.
-/

@[expose] public section

namespace QS.ClockCurve.Curve.ZeroPlace

open LaurentSeries TaylorField ActiveClock UnitPlace Code PressurePlace PressurePlace.Face Cert RowLift

noncomputable section

namespace Code.Small.Disk

variable {u : Curve} {v : Place} {j : ℂ} {y : ℕ → ℂ}

def extra {F : Type*} (z : ℕ → F) (a b c d e : F) (i : ℕ) :=
  if i = 20 then a else if i = 21 then b else if i = 22 then c else if i = 23 then d
  else if i = 24 then e else z i

def p7 (u : Curve) := (derivative ℂ)^[7] u.p * u.k^15
def q7 (u : Curve) (j : ℂ) := (derivative ℂ)^[7] (PhaseTest.q u j) * u.k^10

def data (u : Curve) (j : ℂ) := extra (ZeroPlace.shifted u j (-1)) (p7 u) (q7 u j)
  (u.diskVars 39) (u.diskVars 40) (u.diskVars 41)

theorem frame (w : Local u v)
    (f : Frame u v (PhaseTest.data u j) y u.x u.p (PhaseTest.q u j))
    {a b : ℂ} (ha : At v (p7 u) a) (hb : At v (q7 u j) b) :
    ∃ c d e, Frame u v (data u j) (extra y a b c d e)
      (u.shift (-j)) u.p (PhaseTest.q u j) := by
  obtain ⟨d,hd⟩ := ((center w.toChart).mode (l := 3) (m := 1) (by decide)
    (by unfold TransportPairs.slot; decide)).2
  obtain ⟨e,he⟩ := ((center w.toChart).mode (l := 3) (m := 3) (by decide)
    (by unfold TransportPairs.slot; decide)).2
  have g := shift_frame (e := -1) f
  refine ⟨↑(u.d.profiles.b 4 0),d,e,g.k,g.ki,?_,?_,f.ep,f.eq,?_,?_⟩
  · intro i hi
    by_cases h : 20 ≤ i ∧ i ≤ 24
    · obtain ⟨hl,hu⟩ := h
      interval_cases i
      · exact ha
      · exact hb
      · exact At.fixed _ _
      · exact hd
      exact he
    simp only [data,extra,ite_eq_right (by omega : i ≠ 20),ite_eq_right (by omega : i ≠ 21),
      ite_eq_right (by omega : i ≠ 22),ite_eq_right (by omega : i ≠ 23),
      ite_eq_right (by omega : i ≠ 24)]
    exact g.fixed _ hi
  · change u.shift ((-1:ℤ)*j) = u.shift (-j)
    rw [Int.cast_neg,Int.cast_one,neg_one_mul]
  · intro i hi; have hp := f.pf i hi; interval_cases i <;> exact hp
  intro i hi; have hq := f.qf i hi; interval_cases i <;> exact hq

theorem project_val (u : Curve) (hj : j^2 = -1) (i : ℕ) :
    (project i).val (data u j) = u.diskVars i := by
  by_cases hx : i = 4
  · subst i
    change (translate (-1) 4).val (data u j) = u.x
    have h1 : data u j 1 = u.k⁻¹ := jet_k_inv u.hr u.hs
    have h2 : data u j 2 = c u.n := jet_n _ _
    have h4 : data u j 4 = u.shift ((-1:ℤ)*j) := rfl
    have h19 : data u j 19 = c j := rfl
    simp only [translate,ite_true,Formula.val,prod,List.foldr,num,power,Code.sq,Code.X,Code.J,
      Code.n,h19,h4,h2,h1,Int.cast_one]
    rw [shift,map_mul,map_mul,map_intCast,K]
    have hn := u.nk
    field_simp
    ring
  by_cases hl : i < 31
  · have hh := PhaseTest.signed_val u hj i
    interval_cases i <;> first | contradiction | exact hh
  by_cases hp : i = 42
  · subst i
    have h1 : data u j 1 = u.k⁻¹ := jet_k_inv u.hr u.hs
    change (Formula.mul (power (Formula.x 1) 15) (Formula.x 20)).val (data u j) =
      (derivative ℂ)^[7] u.p
    rw [Formula.val,Formula.val,val_power,Formula.val,h1]
    change (u.k⁻¹)^15 * p7 u = _
    rw [p7,inv_pow,mul_left_comm,inv_mul_cancel₀ (pow_ne_zero _ u.nk),mul_one]
  by_cases hq : i = 43
  · subst i
    have h1 : data u j 1 = u.k⁻¹ := jet_k_inv u.hr u.hs
    have h19 : data u j 19 = c j := rfl
    have h20 : data u j 20 = p7 u := rfl
    have h21 : data u j 21 = q7 u j := rfl
    have hj' : c j^2 = -1 := by rw [← map_pow,hj,map_neg,map_one]
    norm_num only [project,show ¬43<31 by decide,show ¬43<35 by decide,
      show ¬43<39 by decide,show ¬43<42 by decide,show 43≠4 by decide,
      show 43≠42 by decide,ite_false,ite_true,Formula.val,Code.neg,num,Code.J,h1,h19,h20,h21,
      val_power,Int.cast_neg,Int.cast_one,p7,q7,PhaseTest.q_jet,inv_pow]
    change _ = (derivative ℂ)^[7] u.Y
    rw [mul_left_comm (u.k^10)⁻¹,inv_mul_cancel₀ (pow_ne_zero _ u.nk),mul_one,
      mul_left_comm (u.k^15)⁻¹,inv_mul_cancel₀ (pow_ne_zero _ u.nk),mul_one]
    linear_combination -((derivative ℂ)^[7] u.Y)*hj'
  by_cases hi : i < 48
  · have h : 31 ≤ i := by omega
    interval_cases i <;> first | contradiction | rfl | simp [project,zeroF,Formula.val,diskVars]
  have hi' : 48 ≤ i := by omega
  obtain ⟨n,rfl⟩ := Nat.exists_eq_add_of_le hi'
  rw [Nat.add_comm 48]
  simp only [project,ite_eq_right (by omega : n+48 ≠ 4),ite_eq_right (by omega : ¬n+48<31),
    ite_eq_right (by omega : ¬n+48<35),ite_eq_right (by omega : ¬n+48<39),
    ite_eq_right (by omega : ¬n+48<42),ite_eq_right (by omega : n+48 ≠ 42),
    ite_eq_right (by omega : n+48 ≠ 43),ite_eq_right (by omega : ¬n+48<48),Formula.val]
  change jetVars u.d u.s (n+48+6-6) = jetVars u.d u.s (n+48)
  rw [Nat.add_sub_cancel]

theorem equation (hh : valid = true) (hj : j^2 = -1)
    (hB : u.B = 0) (hI : u.d.profiles.I₂ = 0) (hz : eval u.diskVars Quartic.row42 = 0) :
    eval (data u j) shifted = 0 := by
  obtain ⟨hp,hs⟩ := Bool.and_eq_true_iff.mp hh
  have hk : data u j 0 * data u j 1 = 1 := by
    change u.k * jetVars u.d u.s 1 = _
    rw [jet_k_inv u.hr u.hs]
    exact mul_inv_cancel₀ u.nk
  have hn : data u j 2 * data u j 3 = 1 := by
    change jetVars u.d u.s 2 * jetVars u.d u.s 3 = _
    rw [jet_n,jet_n_inv]
    exact mul_inv_cancel₀ u.cn
  have hj' : data u j 19 ^ 2 = -1 := by
    change c j ^ 2 = _
    rw [← map_pow,hj,map_neg,map_one]
  have h26 : u.diskVars 26 = 0 := by
    change Pressure.taylorAt (fun _ => u.d.profiles.b 1 1) u.s = _
    rw [ActiveClock.taylor_const,show (u.d.profiles.b 1 1:ℂ) = 0 from hB,map_zero]
  have h35 : u.diskVars 35 = 0 := by
    change Pressure.taylorAt (fun _ => u.d.profiles.I₂) u.s = _
    rw [ActiveClock.taylor_const,hI,Complex.ofReal_zero,map_zero]
  rw [shifted,reduce_ser _ hk hn hj',Formula.eval_poly _ hs,val_substitute _ _ hp,
    funext (project_val u hj),row,eval_cut h26 h35,hz]

end Code.Small.Disk

end

end QS.ClockCurve.Curve.ZeroPlace
