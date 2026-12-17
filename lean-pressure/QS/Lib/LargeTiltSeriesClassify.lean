module

public import QS.Lib.LargeTiltSeriesModels
public import QS.Lib.LargeTiltSeriesElim
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-!
The pressure consequences force the free slots of one of the model arcs.
Only the factorization of X²+1 over ℂ is needed to choose the signs.
The arc coefficients themselves can belong to any extension field.
-/

public section

namespace QS.LargeTilt.Series

open Cert ActiveClock PowerSeries
open ActiveClock.Packed

variable {K : Type} [Field K] [CharZero K] {r : Table}

namespace Elim

variable (x : ℕ → K) (t : Tests r) (rows : ∀ i ≤ 22, eval x (r i).2 = 0)

include t rows

theorem odd_slots : x 1 * x 3 = 0 ∧ x 2 * x 3 = 0 := by
  exact ⟨apply_test x rows (by simp) (by simp) ((Packed.var x 1).mul (Packed.var x 3)) t.oddB,
    apply_test x rows (by simp) (by simp) ((Packed.var x 2).mul (Packed.var x 3)) t.oddW⟩

/-- After imposing the pole product, only the isotropic direction survives.
The mixed identity handles all A,B at once, without division by A or B. -/
theorem isotropic (prod : x 5 * x 4 * (x 0 ^ 2 + x 1 ^ 2) = 0) :
    x 0 ^ 2 + x 1 ^ 2 = 0 := by
  by_cases hy : x 4 = 0
  · have H := apply_test x rows (s := [4]) (by simp [hy]) (iso := false) (by simp)
      (power_value x (norm_value x) 6) t.face
    exact eq_zero_of_pow_eq_zero H
  by_contra hg
  have hc := (mul_eq_zero.mp ((mul_eq_zero.mp prod).resolve_right hg)).resolve_right hy
  by_cases hj : x 3 = 0
  · have H := apply_test x rows (s := [3,5]) (by simp [hj,hc]) (iso := false) (by simp)
      (power_value x (norm_value x) 8) t.mixed
    exact pow_ne_zero 8 hg H
  have h := odd_slots x t rows
  have hb := (mul_eq_zero.mp h.1).resolve_right hj
  have hw := (mul_eq_zero.mp h.2).resolve_right hj
  have H := apply_test x rows (s := [1,2,5]) (by simp [hb,hw,hc]) (iso := false) (by simp)
    (power_value x (Packed.var x 0) 10) t.odd
  exact hg (by rw [eq_zero_of_pow_eq_zero H, hb]; ring)

theorem horizontal_slots (hg : x 0 ^ 2 + x 1 ^ 2 = 0) (ha : x 0 ≠ 0) :
    x 4 = 0 ∧ x 2 + 6*x 0*x 1 = 0 ∧ x 3 = 0 := by
  have hb : x 1 ≠ 0 := by
    intro he
    rw [he, zero_pow (by decide : 2 ≠ 0), add_zero] at hg
    exact pow_ne_zero _ ha hg
  have hj := (mul_eq_zero.mp (odd_slots x t rows).1).resolve_left hb
  have H := apply_test x rows (s := [3]) (by simp [hj]) (iso := true) (fun _ => hg)
    ((power_value x (Packed.var x 0) 7).mul (Packed.var x 4).square) t.iso
  have hy := eq_zero_of_pow_eq_zero ((mul_eq_zero.mp H).resolve_left (pow_ne_zero _ ha))
  have hs : Gives x (const 6) 6 := by simpa only [Int.cast_ofNat] using Packed.num x 6
  have L := apply_test x rows (s := [4]) (by simp [hy]) (iso := true) (fun _ => hg)
    ((power_value x (Packed.var x 0) 5).mul
      ((Packed.var x 2).add ((hs.mul (Packed.var x 0)).mul (Packed.var x 1)))) t.horiz
  exact ⟨hy,(mul_eq_zero.mp L).resolve_left (pow_ne_zero _ ha),hj⟩

theorem vertical_slots (hg : x 0 ^ 2 + x 1 ^ 2 = 0) (ha : x 0 = 0) :
    x 1 = 0 ∧ 144*x 2 ^ 2 + (x 6*x 4)^2 = 0 ∧ x 3 = 0 := by
  rw [ha, zero_pow (by decide : 2 ≠ 0), zero_add] at hg
  have hb := eq_zero_of_pow_eq_zero hg
  have hz : ∀ i ∈ [0,1], x i = 0 := by simp [ha,hb]
  have hs : Gives x (const 144) 144 := by simpa only [Int.cast_ofNat] using Packed.num x 144
  have H := apply_test x rows hz (iso := false) (by simp)
    ((hs.mul (Packed.var x 2).square).add ((Packed.var x 6).mul (Packed.var x 4)).square) t.vert
  have L := apply_test x rows hz (iso := false) (by simp) (Packed.var x 3).square t.vertJ
  exact ⟨hb,H,eq_zero_of_pow_eq_zero L⟩

end Elim

end QS.LargeTilt.Series
