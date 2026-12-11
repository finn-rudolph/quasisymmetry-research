module

public import QS.Proofs.GermPoleJetCheck
public import QS.Proofs.GermCellOrbit
public import QS.Data.GermPoleTwistZ
public import QS.Data.GermPoleTwistC
public import QS.Data.GermPoleTwistD
import Mathlib.Tactic.LinearCombination

/-! Differential substitution in X128's ordinary Euler-jet alphabet. -/
@[expose] public section
namespace QS.GermPole
open ChartCalc GermCell
noncomputable section

def chartSpin (ch : Chart) : Expr := (times 2 (sub (c ch) (d ch))).add (times (1/2) (dl.mul T))
def meanRate (ch : Chart) : Expr :=
  sub (sub (.var 8) (X.pow 2)) (times (1/2) ((dl.mul T).mul (chartSpin ch)))

/-- Eliminate the first ordinary derivative of x when differentiating twisted jets.
The slope residual retains the independent Euler jet of x. -/
def rate (ch : Chart) (i : ℕ) : Expr :=
  if i = 1 then meanRate ch else (times (-1/2) L).mul (velocity i)

def nextTwist (ch : Chart) (b : Bool) (u : Expr) : Expr :=
  let du := u.diff (rate ch)
  let twist := (sigma ch).mul u
  if b then du.add twist else sub du twist

def twist : Chart → Bool → ℕ → Expr
  | ch, false, 0 => c ch | ch, true, 0 => d ch
  | .Z, false, 1 => Data.twistZR1 | .Z, true, 1 => Data.twistZS1
  | .Z, false, 2 => Data.twistZR2 | .Z, true, 2 => Data.twistZS2
  | .Z, false, 3 => Data.twistZR3 | .Z, true, 3 => Data.twistZS3
  | .Z, false, 4 => Data.twistZR4 | .Z, true, 4 => Data.twistZS4
  | .Z, false, 5 => Data.twistZR5 | .Z, true, 5 => Data.twistZS5
  | .C, false, 1 => Data.twistCR1 | .C, true, 1 => Data.twistCS1
  | .C, false, 2 => Data.twistCR2 | .C, true, 2 => Data.twistCS2
  | .C, false, 3 => Data.twistCR3 | .C, true, 3 => Data.twistCS3
  | .C, false, 4 => Data.twistCR4 | .C, true, 4 => Data.twistCS4
  | .C, false, 5 => Data.twistCR5 | .C, true, 5 => Data.twistCS5
  | .D, false, 1 => Data.twistDR1 | .D, true, 1 => Data.twistDS1
  | .D, false, 2 => Data.twistDR2 | .D, true, 2 => Data.twistDS2
  | .D, false, 3 => Data.twistDR3 | .D, true, 3 => Data.twistDS3
  | .D, false, 4 => Data.twistDR4 | .D, true, 4 => Data.twistDS4
  | .D, false, 5 => Data.twistDR5 | .D, true, 5 => Data.twistDS5
  | _, _, _ => .rat 0

def piece (ch : Chart) (i : ℕ) : Expr :=
  if i < 18 then
    match i with
    | 0 => T | 1 => c ch | 2 => d ch | 3 => a
    | j+4 => .var (4*(j+1))
  else if i < 28 then twist ch (jetSide i) (jetLevel i)
  else .rat 0

def slopeResidual (ch : Chart) : Expr := sub ((times (-1/2) L).mul (.var 5)) (meanRate ch)

variable {F : Type*} [Field F] [CharZero F] (s : State F) (hs : s.Solves) (ch : Chart)

include hs

theorem meanRate_value : (meanRate ch).value (s.jets ch) = s.δ s.x := by
  obtain ⟨hc,hd,_,_⟩ := s.base_values hs ch
  simp only [meanRate, chartSpin, sub, Expr.value, times, hc, hd, hs.dx]
  change s.param 1 + -(s.x^2) + -(((1/2 : ℚ) : F) * (s.param 0*s.t *
    (((2 : ℚ) : F) * (s.c + -s.d) + ((1/2 : ℚ) : F) * (s.param 0*s.t)))) = _
  rw [hs.eq_z]
  push_cast
  ring

theorem rate_value (i : ℕ) : (rate ch i).value (s.jets ch) = s.δ (s.jets ch i) := by
  by_cases hi : i = 1
  · subst i
    exact meanRate_value s hs ch
  simp only [rate, hi, if_false, Expr.value, times, s.velocity_value hs, State.δ_apply]
  change ((-1/2 : ℚ) : F)*s.l*_ = _
  push_cast
  ring

theorem slope_zero : (slopeResidual ch).value (s.jets ch) = 0 := by
  simp only [slopeResidual,sub,times,Expr.value,meanRate_value s hs ch]
  change ((-1/2 : ℚ) : F)*s.l*s.theta s.x + -(s.δ s.x) = 0
  rw [State.δ_apply]
  push_cast
  ring

end
end QS.GermPole
