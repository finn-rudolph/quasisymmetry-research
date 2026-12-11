module

public import QS.Proofs.LogPoleFieldExpressions
public import QS.Lib.ValuationCutoff
import Mathlib.Tactic

/-! Numerical interpretation of the two monomial cutoffs. T and W are the
actual orders of the two scales in an integer-valued (possibly rescaled) place. -/

@[expose] public section
namespace QS.TStar.LogPole.Symbolic
open ValuationCutoff Cert

def prices (T W n s : ℤ) : ℕ → ℤ
  | 0 => T | 1 => W | 2 | 3 => n+s | 4 => 2*n+s | 5 => 3*n+s | _ => 0

def count (m : ℕ) := digit m 2 + digit m 3 + digit m 4 + digit m 5

theorem cost_six (T W n s : ℤ) (m : ℕ) :
    cost 6 (prices T W n s) m =
    T * digit m 0 + W * digit m 1 + n * degree m + s * count m := by
  simp only [cost,prices,degree,count,Nat.cast_add,Nat.cast_mul,Nat.cast_ofNat,← digit_succ]
  ring

variable {F : Type} [Field F] (v : AddValuation F (WithTop ℤ)) (y : ℕ → F)

theorem row_drop_bound (T W n : ℤ) (tpos : 0 < T) (n0 : 0 ≤ n)
    (d r : ℕ) (wpos : (r : ℤ)*n < W)
    (hy : ∀ i, 0 ≤ v (y i)) (hp : ∀ i < 6, (prices T W n 0 i : WithTop ℤ) ≤ v (y i))
    (m : ℕ) (hm : rowDrop d r m) :
    (↑((d:ℤ)*T + (r:ℤ)*n) : WithTop ℤ) < v (mono y m) := by
  apply lt_of_lt_of_le _ (mono_bound v 6 y hy _ hp m)
  apply WithTop.coe_lt_coe.mpr
  rw [cost_six,zero_mul,add_zero]
  simp only [rowDrop,Bool.and_eq_true,Bool.or_eq_true,decide_eq_true_eq] at hm
  obtain ⟨dt,h | ⟨ht,hw⟩⟩ := hm
  · have hd : (d:ℤ)*T ≤ (digit m 0 : ℤ)*T := by gcongr
    have hw : W ≤ W * digit m 1 := by
      have : 0 ≤ W := by nlinarith [show 0 ≤ (r:ℤ)*n by positivity]
      simpa using mul_le_mul_of_nonneg_left (show (1:ℤ) ≤ digit m 1 by exact_mod_cast h) this
    nlinarith [mul_nonneg n0 (Int.natCast_nonneg (degree m))]
  · have hd : (d:ℤ)*T < (digit m 0 : ℤ)*T := by gcongr
    have hr : (r:ℤ)*n ≤ (degree m : ℤ)*n := by gcongr
    have w0 : 0 ≤ W := (show 0 ≤ (r:ℤ)*n by positivity).trans wpos.le
    nlinarith [mul_nonneg w0 (Int.natCast_nonneg (digit m 1))]

theorem z_drop_bound (T W n : ℤ) (tpos : 0 < T) (wpos : 0 < W) (n0 : 0 ≤ n)
    (wle : W ≤ 2*T + 4*n)
    (hy : ∀ i, 0 ≤ v (y i)) (hp : ∀ i < 6, (prices T W n 1 i : WithTop ℤ) ≤ v (y i))
    (m : ℕ) (hm : zDrop m) :
    (↑(2*T+W) : WithTop ℤ) < v (mono y m) := by
  apply lt_of_lt_of_le _ (mono_bound v 6 y hy _ hp m)
  apply WithTop.coe_lt_coe.mpr
  rw [cost_six,one_mul]
  have pos (h : 0 < degree m) : 0 < count m := by
    simp only [degree,count] at *; omega
  simp only [zDrop,Bool.and_eq_true,Bool.or_eq_true,decide_eq_true_eq] at hm
  have nd := mul_nonneg n0 (Int.natCast_nonneg (degree m))
  rcases hm with ⟨⟨ht,hw⟩,extra⟩ | ⟨ht,hd⟩
  · have ht' : T*2 ≤ T*digit m 0 := by gcongr; exact_mod_cast ht
    have hw' : W*1 ≤ W*digit m 1 := by gcongr; exact_mod_cast hw
    rcases extra with (a | b) | c
    · have : T*2 < T*digit m 0 := by gcongr; exact_mod_cast a
      linarith
    · have : W*1 < W*digit m 1 := by gcongr; exact_mod_cast b
      linarith
    · have : (0:ℤ) < count m := by exact_mod_cast pos c
      linarith
  · have ht' : T*4 ≤ T*digit m 0 := by gcongr; exact_mod_cast ht
    have hd' : n*4 ≤ n*degree m := by gcongr; exact_mod_cast hd
    have : (0:ℤ) < count m := by exact_mod_cast pos (show 0 < degree m by omega)
    nlinarith [mul_nonneg wpos.le (Int.natCast_nonneg (digit m 1))]

end QS.TStar.LogPole.Symbolic
