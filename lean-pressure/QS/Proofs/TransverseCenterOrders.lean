module

public import QS.Proofs.TransverseCenterRecurrence
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! Inspect the quartic pressure at the nonresonant slots four,
seven and eight. All earlier coefficients are computed by the
field recurrence. No coefficient at the weight-six resonance is
assumed to vanish. -/

@[expose] public section

namespace QS.RankTransverse.V.Fast.Angle.Chart.Trace.Circle

noncomputable section

variable {A : Type} [CommRing A] [Algebra ℂ A]
  {w : Chart A} {D : Derivation ℂ A A} {χ : A →ₐ[ℂ] ℂ}
  {K : Type} [Field K] [Algebra ℂ K] {p : Trace w D χ K}
  (q : p.Circle)

include q

-- Substitute the field equations into the complete fourth slot of the pressure quartic.
set_option maxHeartbeats 3200000 in
theorem fourth :
    p.slots.a*(15*p.slots.a+2*p.series w.deltaU 1^2-15*p.slots.v) = 0 := by
  let _ := charZero_of_injective_algebraMap (algebraMap ℂ K).injective
  have e := q.h_low 4 (by decide)
  rw [deltaH] at e
  simp (disch := simp [q.star.a,q.u₀,q.v₀,q.g₀]) only
    [p.series_add,p.series_sub,p.series_scale,q.prod] at e
  simp (disch := decide) only [q.start,q.z_slot,q.u_slot,q.step,cross,cross_next,
    Finset.sum_range_zero,Nat.reduceSub,Nat.reduceAdd,Nat.cast_ofNat,Nat.cast_one,
    mul_zero,zero_mul,add_zero,zero_add,sub_zero] at e
  linear_combination e/4


-- The pressure differences use all convolutions through slot seven of the translated quartic.
set_option maxHeartbeats 24000000 in
theorem seventh :
    let a := p.slots.a
    let b := p.series w.deltaU 1
    let v := p.slots.v
    (a = 0 → b*(b^2-4*v)*(5*b^4-118*b^2*v+636*v^2) = 0) ∧
    (a = v-2*b^2/15 → b*(983*b^6-156750*b^4*v+1441125*b^2*v^2-2025000*v^3) = 0) := by
  let _ := charZero_of_injective_algebraMap (algebraMap ℂ K).injective
  have e := q.compare 7
  simp (disch := decide) only [cross,cross_next,Finset.sum_range_zero,Nat.reduceSub,
    Nat.reduceAdd,q.h_low,mul_zero,add_zero,zero_add] at e
  rw [deltaH] at e
  simp (disch := simp [q.star.a,q.u₀,q.v₀,q.g₀]) only
    [p.series_add,p.series_sub,p.series_scale,q.prod] at e
  simp (disch := decide) only [q.start,q.z_slot,q.u_slot,q.step,cross,cross_next,
    Finset.sum_range_zero,Nat.reduceSub,Nat.reduceAdd,Nat.cast_ofNat,
    mul_zero,zero_mul,add_zero,zero_add,sub_zero] at e
  ring_nf at e
  dsimp only
  constructor
  · intro j
    rw [j] at e
    linear_combination 60*e
  intro j
  rw [j] at e
  linear_combination 202500*e


-- The pressure differences use all convolutions through slot eight of the translated quartic.
set_option maxHeartbeats 65000000 in
theorem eighth :
    let a := p.slots.a
    let b := p.series w.deltaU 1
    let v := p.slots.v
    (a = 0 → (b^2-4*v)*(15*b^6-406*b^4*v+2172*b^2*v^2+720*v^3) = 0) ∧
    (a = v-2*b^2/15 → b^2*(6998*b^6-977220*b^4*v+8452575*b^2*v^2-9801000*v^3) = 0) := by
  let _ := charZero_of_injective_algebraMap (algebraMap ℂ K).injective
  have e := q.compare 8
  simp (disch := decide) only [cross,cross_next,Finset.sum_range_zero,Nat.reduceSub,
    Nat.reduceAdd,q.h_low,mul_zero,add_zero,zero_add] at e
  rw [deltaH] at e
  simp (disch := simp [q.star.a,q.u₀,q.v₀,q.g₀]) only
    [p.series_add,p.series_sub,p.series_scale,q.prod] at e
  simp (disch := decide) only [q.start,q.z_slot,q.u_slot,q.step,cross,cross_next,
    Finset.sum_range_zero,Nat.reduceSub,Nat.reduceAdd,Nat.cast_ofNat,
    mul_zero,zero_mul,add_zero,zero_add,sub_zero] at e
  ring_nf at e
  dsimp only
  constructor
  · intro j
    rw [j] at e
    linear_combination 60*e
  intro j
  rw [j] at e
  linear_combination 405000*e

end
end QS.RankTransverse.V.Fast.Angle.Chart.Trace.Circle
