module

public import QS.Lib.IndependentClockExclusionLossCollect
import Mathlib.Tactic.Ring

/-! The selected sources on the actual rows. Retain the integer
multipliers and jn factors outside each expression, so the identities
make sense without division in arbitrary coefficient rings. -/

@[expose] public section

namespace QS.ClockExclusion.Site.Fibre

open Cert RowLift PressurePlace PressurePlace.Face Harmonic

noncomputable section

variable {u : Site} (f : u.Fibre) {K : Type*} [CommRing K] (φ : u.Loc →+* K)

def contribution (d : ℤ) (p : CPoly) := row (φ (param u)) (φ ∘ f.slot) d p

/-- X165 second (2) with the opposite mode as well. After division by
−12 n² the growing source in M is exactly
2 n H²(1−X)(1+U) − 8 H³T − 2 I₂ H⁴ + 7 n H⁶, times A t⁻². -/
theorem second_source {A B : ℂ} (p : u.Polar f.r 2 A B) :
    let y := f.dataAt φ
    let a := φ (baseMap u A)*φ f.back^2
    let b := φ (baseMap u B)*φ f.tick^2
    let h := φ (param u)
    let ν := y 2
    f.contribution φ 2 (onlySecond jet_Q2_0) = 0 ∧
    f.contribution φ 3 (onlySecond jet_C_0) = 12*ν^2*h^3*(a-b) ∧
    f.contribution φ 2 (onlySecond jet_M_0) = -12*ν^2*(
      2*ν*h^2*((1-y 4)*(1+y 5)*a + (1+y 4)*(y 5-1)*b) +
      (-8*h^3*y 12-2*y 35*h^4+7*ν*h^6)*(a-b)) := by
  obtain ⟨ha,hb⟩ := f.second_pair φ p
  dsimp only
  unfold contribution
  refine ⟨by rw [second_q]; rfl,?_,?_⟩
  · rw [second_c,f.read_part φ c_three]
    simp only [Edge.prod,Edge.sum,Formula.val,val_power,Harmonic.n,Harmonic.diff,ha,hb,
      show (3:ℤ).toNat = 3 by decide]
    push_cast
    ring
  rw [second_m _ _ _ m_exhaustive,f.read_part φ m_second,f.read_part φ m_three,
    f.read_part φ m_four,f.read_part φ m_six]
  simp only [mSecond,down,up,Harmonic.X,Harmonic.U,Harmonic.T,Harmonic.n,Harmonic.diff,
    Edge.prod,Edge.sum,Formula.val,val_power,ha,hb,show (2:ℤ).toNat = 2 by decide,
    show (3:ℤ).toNat = 3 by decide,show (4:ℤ).toNat = 4 by decide,show (6:ℤ).toNat = 6 by decide]
  push_cast
  ring

/-- Leading first-pair terms. Only the tilt can vary in the growing
coefficient to first order around X = 1. -/
theorem first_leading {A B : ℂ} (p : u.Polar f.r 1 A B) :
    let y := f.dataAt φ
    let a := φ (baseMap u A)*φ f.back
    let b := φ (baseMap u B)*φ f.tick
    let r := (y 4-1)*a+(y 4+1)*b
    let h := φ (param u)
    f.contribution φ 2 (part first 2 1 jet_M_0) = 6*y 2^3*r*mFactor.val y*h ∧
    f.contribution φ 4 (part first 4 1 jet_N_0) = 24*y 0*y 2^4*r*nFactor.val y*h := by
  have he : pair.val (f.dataAt φ) =
      (f.dataAt φ 4-1)*(φ (baseMap u A)*φ f.back) +
      (f.dataAt φ 4+1)*(φ (baseMap u B)*φ f.tick) := by
    obtain ⟨ha,hb⟩ := f.first_pair φ p
    simp only [pair,down,up,Harmonic.X,Edge.sum,Edge.prod,Formula.val,ha,hb,
      Int.cast_neg,Int.cast_one,sub_eq_add_neg]
  dsimp only
  unfold contribution
  rw [f.read_part φ m_first,f.read_part φ n_first]
  simp only [mFirst,nFirst,Edge.prod,Formula.val,he,val_power,Harmonic.j,Harmonic.n,
    Int.cast_ofNat,show (1:ℤ).toNat = 1 by decide,pow_one]
  constructor <;> ring

end
end QS.ClockExclusion.Site.Fibre
