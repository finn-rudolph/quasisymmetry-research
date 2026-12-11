module

public import QS.Lib.ThreefoldFibreAffine
public import QS.Lib.ThreefoldFibreQuadratic
import Mathlib.Tactic.Ring

/-! At a pole normalized by a, a second-degree term in u-v is impossible.
Together with the independent-position case this gives the affine normal form. -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading
noncomputable section
variable {I : Ideal ChartRing} [I.IsPrime]

theorem quadratic_coefficient_zero (P : InfinityPlace I) (hA : P.InAChart) (q₂ q₁ q₀ : positionField I)
    (hm : planeVelocity I 1-planeVelocity I 2 = (q₂ : FunctionField I)*(planeVelocity I 0)^2+
      q₁*planeVelocity I 0+q₀) : q₂ = 0 := by
  obtain ⟨h,x,hh,hx,h0⟩ := hA
  have h1 : (h : Closure I)*velocity I 0 = 1 := (hx 0).symm.trans (congrArg Subtype.val h0)
  have H := congrArg (incl I) hm
  simp only [map_sub,map_add,map_mul,map_pow] at H
  let f := P.baseMap
  have H' : h*(x 1-x 2) = f q₂+f q₁*h+f q₀*h^2 := by
    apply Subtype.ext
    change (h : Closure I)*((x 1 : Closure I)-x 2) =
      incl I (q₂ : FunctionField I)+incl I (q₁ : FunctionField I)*(h : Closure I)+incl I (q₀ : FunctionField I)*(h : Closure I)^2
    rw [hx,hx,← mul_sub]
    change (h : Closure I)*((h : Closure I)*(incl I (planeVelocity I 1)-incl I (planeVelocity I 2))) = _
    rw [H]
    calc
      _ = incl I (q₂ : FunctionField I)*((h : Closure I)*velocity I 0)^2+
            incl I (q₁ : FunctionField I)*((h : Closure I)*velocity I 0)*(h : Closure I)+
            incl I (q₀ : FunctionField I)*(h : Closure I)^2 := by unfold velocity; ring
      _ = _ := by rw [h1]; ring
  have eq := congrArg P.residue H'
  simp only [map_add,map_mul,map_pow,hh,zero_mul,mul_zero,zero_pow (by decide : 2 ≠ 0),add_zero] at eq
  exact (map_eq_zero P.residueBase).mp eq.symm

theorem affine_velocities (k : Constants ℂ) (hk : k.dl*k.hF ≠ 0)
    (hs : IsDStable k I) (ht : ¬ ConstMod I (coord .t))
    (hb : Algebra.trdeg ℂ (positionField I) = 2) (hA : ∀ P : InfinityPlace I, P.InAChart)
    (ha : Transcendental (FibreConstants I) (planeVelocity I 0))
    (hsum : IsAlgebraic (positionField I) (planeVelocity I 1 + planeVelocity I 2 -
      (InfinityPlace.slope k I : FunctionField I)*planeVelocity I 0)) :
    ∃ U V u₀ v₀ : FibreConstants I,
      planeVelocity I 1 = (U : FunctionField I)*planeVelocity I 0 + u₀ ∧
      planeVelocity I 2 = (V : FunctionField I)*planeVelocity I 0 + v₀ := by
  by_cases hp : IsAlgebraic (TimeField I) (positionParam I 1*positionParam I 2)
  · let B := positionField I
    let L := FibreConstants I
    let E := FunctionField I
    let a := planeVelocity I 0
    let u := planeVelocity I 1
    let v := planeVelocity I 2
    let Y := InfinityPlace.slope k I
    obtain ⟨q₂,q₁,q₀,hm⟩ := quadratic_difference k (left_ne_zero_of_mul hk) hs ht hb hp
    obtain ⟨W,hW,hN⟩ := exists_pole (incl I) _ ha
    let P : InfinityPlace I := ⟨W,fun b => hW (algebraMap B L b),0,hN⟩
    rw [quadratic_coefficient_zero P (hA P) q₂ q₁ q₀ hm] at hm
    change u-v = 0*a^2+(q₁ : E)*a+q₀ at hm
    rw [zero_mul,zero_add] at hm
    let s : L := ⟨u+v-(Y : E)*a,mem_algebraicClosure_iff.mpr hsum⟩
    let f := algebraMap B L
    letI : CharZero E := Algebra.charZero_of_charZero ℂ _
    refine ⟨(f Y+f q₁)/2,(f Y-f q₁)/2,(s+f q₀)/2,(s-f q₀)/2,?_,?_⟩
    · change u = ((Y : E)+q₁)/2*a+((u+v-(Y : E)*a)+q₀)/2
      linear_combination hm/2
    · change v = ((Y : E)-q₁)/2*a+((u+v-(Y : E)*a)-q₀)/2
      linear_combination -hm/2
  · exact independent_affine_velocities k hs ht hb hp hsum

end
end QS.ThreefoldFibreProof
