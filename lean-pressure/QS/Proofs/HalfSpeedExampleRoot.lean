module

public import QS.Proofs.QuarticRigidityHalfTests
import QS.Lib.HalfSpeedExampleSubstitution
import QS.Lib.HalfSpeedExampleNewton
import Mathlib.Tactic.Linarith

/-! Existence only, so no root count or rational univariate representation
is needed. Center a box of radius 10⁻¹⁰ at a rational approximation to
X31's (A, ω, I₂), where I₂ = (A + r)ω. All bounds below use the original
integer polynomials testQ3, testQ4 and testC42 from the half-speed pivots. -/

namespace QS.HalfSpeedExample

open Cert QuarticExample Quartic.RawHalf Metric

noncomputable section

private def center : ℕ → ℤ
  | 0 => 110477756687161180
  | 1 => 15037553765256478
  | _ => 23590710914347063

private def box (x : Vec) (i : ℕ) : ℝ := (center i + 10^7 * point x i) / 10^17

private def affine (i : ℕ) : Scaled := ⟨10^17, [(center i, 0), (10^7, 256^i)]⟩

private def D := (10^17 : ℕ)^17

private def shift (p : CPoly) := combine D (parts 0 affine p)

private theorem shift_ok {p : CPoly} (h : divides D (parts 0 affine p) = true) (x : Vec) :
    eval (point x) (shift p) = D * eval (box x) p := by
  apply combine_ok (fun _ hi => by omega) _ h
  intro i
  simp only [Scaled.Represents, affine, eval_cons, mono_zero, mono_unit, mul_one, eval_nil,
    add_zero, box, Nat.cast_pow, Nat.cast_ofNat, Int.cast_pow, Int.cast_ofNat]
  ring

-- Evaluate the affine shifts, three cofactors per row and all cube bounds.
set_option maxHeartbeats 3200000 in
private theorem checked :
    divides D (parts 0 affine testQ3) = true ∧ divides D (parts 0 affine testQ4) = true ∧
    divides D (parts 0 affine testC42) = true ∧
    Newton.check (shift testQ3) (shift testQ4) (shift testC42) = true := by decide +kernel

/-- A common physical zero of the three scalar conditions. -/
public theorem root : ∃ v : ℕ → ℝ, 1 < v 0 ∧ 0 < v 1 ∧
    eval v testQ3 = 0 ∧ eval v testC42 = 0 ∧ eval v testQ4 = 0 := by
  obtain ⟨h3, h4, hc, h⟩ := checked
  obtain ⟨x, hx, e3, e4, ec⟩ := Newton.root h
  rw [shift_ok h3] at e3
  rw [shift_ok h4] at e4
  rw [shift_ok hc] at ec
  have hd : (D : ℝ) ≠ 0 := by unfold D; positivity
  refine ⟨box x, ?_, ?_, (mul_eq_zero.mp e3).resolve_left hd,
    (mul_eq_zero.mp ec).resolve_left hd, (mul_eq_zero.mp e4).resolve_left hd⟩
  · norm_num [box, center]
    linarith [(abs_le.mp (bound hx 0)).1]
  · norm_num [box, center]
    linarith [(abs_le.mp (bound hx 1)).1]

end
end QS.HalfSpeedExample
