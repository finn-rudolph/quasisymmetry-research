module

public import QS.Proofs.TransverseCenterConvolution
public import QS.Proofs.TransverseCenterExtra
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! On x = Y = 0 there are three logarithmic coordinates a, v, g
and one additional coordinate u. The pressure row has weight six.
Its earlier and later slots give the two angular alternatives. -/

@[expose] public section

namespace QS.RankTransverse.V.Fast.Angle.Chart

noncomputable section

variable {A : Type} [CommRing A] [Algebra ℂ A]
  (w : Chart A) {D : Derivation ℂ A A} {χ : A →ₐ[ℂ] ℂ}
  {K : Type} [Field K] [Algebra ℂ K]

def deltaU := w.b-2*w.t
def deltaV := w.t-1
def deltaG := w.s+2*(w.a+1)*w.b
def deltaZ := w.deltaU+4*w.deltaV+w.deltaU*w.deltaV+2*(w.deltaV*w.deltaV)

def deltaH :=
  let a := w.a
  let g := w.deltaG
  let u := w.deltaU
  let v := w.deltaV
  4*(a*a*(a*a))-a*(a*a)-a*a*(4*(u*u)+19*(u*v)+19*u+38*(v*v)+76*v)-38*(a*a)
    -a*(11*(u*u)+52*(u*v)+52*u+46*(v*v)+92*v)-24*a-g*g
    +g*(4*(a*u)+15*(a*v)+15*a+5*u-6*v)-6*g
    -u*u*(u*v)-u*(u*u)-2*(u*u*(v*v))-4*(u*u*v)-6*(u*u)
    +2*(u*v*(v*v))+6*(u*(v*v))+4*(u*v)+4*(v*v*(v*v))+16*(v*(v*v))+28*(v*v)+24*v

namespace Trace

variable {w} {p : Trace w D χ K}

structure Circle (p : Trace w D χ K) : Prop where
  star : w.Star χ
  laws : w.Rules D
  third : w.Third D
  x : p.φ w.x = 0
  y : p.φ w.y = 0

namespace Circle

variable (q : p.Circle)

include q

theorem g :
    p.φ w.extraS = 16*p.φ w.deltaG := by
  simp only [extraS,errA,errS,deltaG,map_sub,map_mul,map_add,map_one,map_ofNat,map_pow,q.y]
  ring

theorem z : w.deltaZ = w.b*w.t-2 := by
  unfold deltaZ deltaU deltaV
  ring

theorem da :
    p.φ (D w.a) = p.φ (4*w.a+(w.deltaZ-3*w.a)*w.a) := by
  let _ := charZero_of_injective_algebraMap (algebraMap ℂ (PowerSeries K)).injective
  have a := p.axis q.x q.laws.core.1
  rw [map_mul,map_ofNat,map_sub] at a
  have e := sub_eq_zero.mp ((mul_eq_zero.mp a).resolve_left (by norm_num))
  rw [errA,map_add,D.leibniz,show D 4 = 0 from D.map_natCast 4,
    smul_eq_mul,smul_eq_mul,q.laws.dy] at e
  rw [q.z]
  simp only [speedA,map_sub,map_mul,map_add,map_ofNat,q.y,map_zero] at e ⊢
  apply mul_left_cancel₀ (by norm_num : (4:PowerSeries K) ≠ 0)
  linear_combination e

theorem dg :
    p.φ (D w.deltaG) = p.φ (4*w.deltaG+(2*w.deltaZ-4*w.a)*w.deltaG) := by
  let _ := charZero_of_injective_algebraMap (algebraMap ℂ (PowerSeries K)).injective
  have e := p.extra_rate q.laws q.x q.y
  have j := q.g
  rw [← map_ofNat p.φ 16,← map_mul,← sub_eq_zero,← map_sub] at j
  have l := p.stable _ j
  rw [map_sub,D.leibniz,show D 16 = 0 from D.map_natCast 16,smul_zero,add_zero,
    smul_eq_mul,map_sub,e,q.g] at l
  rw [q.z]
  simp only [speedS,map_sub,map_mul,map_add,map_ofNat,q.y] at l ⊢
  apply mul_left_cancel₀ (by norm_num : (16:PowerSeries K) ≠ 0)
  linear_combination -l

theorem du :
    p.φ (D w.deltaU) =
      p.φ (2*w.deltaU+w.deltaG-6*w.a+w.deltaZ*w.deltaU-3*(w.a*(w.deltaU+2*w.deltaV))) := by
  rw [q.z,deltaU,map_sub,D.leibniz,show D 2 = 0 from D.map_natCast 2,
    smul_zero,add_zero,smul_eq_mul,q.laws.db,q.laws.dt]
  congr 1
  unfold deltaG deltaV
  ring

theorem dv :
    p.φ (D w.deltaV) = p.φ (4*w.deltaV+(w.deltaZ+w.deltaU+2*w.deltaV)*w.deltaV) := by
  rw [q.z,deltaV,map_sub,D.map_one_eq_zero,sub_zero,q.laws.dt]
  congr 1
  unfold deltaU
  ring

-- Compare the translated quartic with the three pressure factors on the plane.
set_option maxHeartbeats 650000 in
theorem h :
    p.φ w.pressure = 64*p.φ w.deltaH := by
  simp only [pressure,factorA,factorQ,factorS,errA,errS,errQ,deltaH,deltaU,deltaV,deltaG,
    map_sub,map_mul,map_add,map_neg,map_ofNat,map_pow,map_one,q.y]
  ring

theorem dh :
    p.φ (D w.deltaH) = p.φ (12*w.deltaH+(4*w.deltaZ-6*w.a)*w.deltaH) := by
  let _ := charZero_of_injective_algebraMap (algebraMap ℂ (PowerSeries K)).injective
  have e := p.axis q.x q.third
  rw [map_sub,map_mul,sub_eq_zero,q.h] at e
  have j := q.h
  rw [← map_ofNat p.φ 64,← map_mul,← sub_eq_zero,← map_sub] at j
  have l := p.stable _ j
  rw [map_sub,D.leibniz,show D 64 = 0 from D.map_natCast 64,smul_zero,add_zero,
    smul_eq_mul,map_sub,e] at l
  rw [q.z]
  simp only [speedP,rate,map_sub,map_mul,map_add,map_ofNat] at l ⊢
  apply mul_left_cancel₀ (by norm_num : (64:PowerSeries K) ≠ 0)
  linear_combination -l

theorem init :
    p.series w.a 1 = 0 ∧ p.series w.deltaV 1 = 0 ∧ p.series w.deltaG 1 = 0 ∧
    2*p.series w.deltaU 1 = -p.slots.b ∧ p.series w.deltaV 2 = p.slots.v ∧
    p.series w.deltaG 2 = 4*p.slots.v-p.series w.deltaU 1^2-4*p.slots.a := by
  let _ := charZero_of_injective_algebraMap (algebraMap ℂ K).injective
  have z (i : ℕ) : p.coeff i w.y = 0 := by rw [coeff,q.y,map_zero]
  have e := p.star_before q.laws q.star q.x
  have a := e.a 2 (by decide)
  rw [errA,p.add,p.scale,z] at a
  have b := p.b_low q.laws q.star q.x 2 (by decide) (by decide)
  rw [z] at b
  have t := p.t_low q.laws q.star 2 (by decide)
  rw [p.sub,p.unit (by decide)] at t
  have u : 2*p.series w.deltaU 1 = -p.slots.b := by
    change 2*p.coeff 2 (w.b-2*w.t) = -p.coeff 2 w.s
    rw [p.sub,p.scale]
    linear_combination b/2-4*t
  have j (n : ℕ) (hn : n ≤ 4) :
      16*p.coeff n w.deltaG = p.coeff n w.errS+16*p.coeff n w.errA := by
    have d := congrArg (PowerSeries.coeff n) q.g
    rw [← map_ofNat p.φ 16,← map_mul] at d
    change p.coeff n w.extraS = p.coeff n (16*w.deltaG) at d
    rw [extraS,p.add,p.scale] at d
    by_cases h : n ≤ 4
    · rw [p.product _ _ (fun i l => e.a i (l.trans_le h)),map_mul,map_ofNat,q.star.b,
        map_mul,map_ofNat,map_ofNat] at d
      linear_combination -d
    omega
  have m := j 2 (by decide)
  rw [e.s 2 (by decide),e.a 2 (by decide)] at m
  have v := p.star_errors q.laws q.x q.third q.star
  rw [p.conic_four q.laws q.star q.x,QS.ParticularAlg.Fast.Branch.Signed.Slots.discr,
    show p.slots.y = 0 from z 2,← neg_eq_iff_eq_neg.mpr u] at v
  have r : p.coeff 4 w.errA = 4*p.slots.a := by rw [errA,p.add,p.scale,z,add_zero]; rfl
  have k := j 4 (by decide)
  rw [r] at v k
  refine ⟨?_,?_,?_,u,?_,?_⟩
  · change p.coeff 2 w.a = 0
    linear_combination a/4
  · exact p.t_low q.laws q.star 2 (by decide)
  · change p.coeff 2 w.deltaG = 0
    linear_combination m/16
  · change p.coeff 4 (w.t-1) = p.coeff 4 w.t
    rw [p.sub,p.unit (by decide),sub_zero]
  · change p.coeff 4 w.deltaG = _
    linear_combination (v+k)/16

end Circle

end Trace
end
end QS.RankTransverse.V.Fast.Angle.Chart
