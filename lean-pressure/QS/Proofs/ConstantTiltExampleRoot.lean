module

public import QS.Proofs.ConstantTiltExampleRows
public import QS.Lib.HalfSpeedExampleNewton
import Mathlib.Tactic.Linarith

/-! A rational box in the physical variables I₂, n, t. Use the same
integer Newton test as for the half-speed example. Only a single root
with n > 0, t < 0 and |t| < 2n is needed. -/

@[expose] public section

namespace QS.ConstantTiltExample

open Cert QuarticExample HalfSpeedExample Metric

noncomputable section

def center : ℕ → ℤ
  | 0 => -10256851193413033823
  | 1 => 5046414744766366446
  | _ => -1023568804493618171

def box (x : Vec) (i : ℕ) : ℝ := (center i + 10^7 * point x i) / 10^18

def affine (i : ℕ) : Scaled := ⟨10^18, [(center i, 0), (10^7, 256^i)]⟩
def common := (10^18 : ℕ)^14
def shift (p : CPoly) := combine common (parts 0 affine p)

def checkBox (p q r : CPoly) : Prop :=
  divides common (parts 0 affine p) = true ∧ divides common (parts 0 affine q) = true ∧
  divides common (parts 0 affine r) = true ∧ Newton.check (shift p) (shift q) (shift r) = true

def checked : Prop := complete = true ∧ checkBox cTest.num highTest.num lowTest.num

private theorem shift_zero {p : CPoly} (h : divides common (parts 0 affine p) = true)
    {x : Vec} (e : eval (point x) (shift p) = 0) : eval (box x) p = 0 := by
  have ha (i : ℕ) : (affine i).Represents (point x) (box x i) := by
    simp only [Scaled.Represents, affine, eval_cons, mono_zero, mono_unit, mul_one, eval_nil,
      add_zero, box, Nat.cast_pow, Nat.cast_ofNat, Int.cast_pow, Int.cast_ofNat]
    ring
  rw [shift, combine_ok (fun _ hi => by omega) ha h] at e
  exact (mul_eq_zero.mp e).resolve_left (by unfold common; positivity)

theorem root {p q r : CPoly} (h : checkBox p q r) :
    ∃ v : ℕ → ℝ, 0 < v 1 ∧ v 2 < 0 ∧ -v 2 < 2 * v 1 ∧
      eval v p = 0 ∧ eval v q = 0 ∧ eval v r = 0 := by
  obtain ⟨hp, hq, hr, hc⟩ := h
  obtain ⟨x, hx, ep, eq, er⟩ := Newton.root hc
  refine ⟨box x, ?_, ?_, ?_, shift_zero hp ep, shift_zero hq eq, shift_zero hr er⟩
  all_goals
    norm_num [box, center]
    linarith [(abs_le.mp (bound hx 1)).1, (abs_le.mp (bound hx 2)).1,
      (abs_le.mp (bound hx 2)).2]

end
end QS.ConstantTiltExample
