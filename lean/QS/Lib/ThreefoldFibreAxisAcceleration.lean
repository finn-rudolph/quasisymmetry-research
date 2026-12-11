module

public import QS.Lib.ThreefoldFibreAxisCurve
import QS.Proofs.PlaceInduced
import QS.Proofs.Places
import Mathlib.Tactic.LinearCombination

/-! The two axis charts have a common acceleration normal form. The polar
velocity occurs linearly with coefficient 2y(1+λ), the nonpolar velocity
is affine in a, and the quadratic coefficient of its acceleration is
4λ²+2λ+4θλ. -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading
noncomputable section
variable {I : Ideal ChartRing} [I.IsPrime]

abbrev axisSign {R : Type*} [Ring R] (mirror : Bool) : R := if mirror then 1 else -1

structure AxisModel (I : Ideal ChartRing) [I.IsPrime] (k : Constants ℂ) (side : Bool)
    (δ : Derivation ℂ (FunctionField I) (FunctionField I)) where
  θ : Derivation ℂ (ParameterCurve (positionParam I 0)) (ParameterCurve (positionParam I 0))
  θt : θ (curveTime (positionParam I 0)) = curveTime (positionParam I 0)
  n : ParameterCurve (positionParam I 0)
  hn : (n : positionField I) = positionParam I (axisIndex side)
  l : ParameterCurve (positionParam I 0)
  hl : θ n = l*n
  u₀ : positionField I
  r₁ : positionField I
  r₀ : positionField I
  velocity_eq : planeVelocity I (axisIndex side) =
    ((-2*(l : positionField I) : positionField I) : FunctionField I)*planeVelocity I 0+u₀
  acceleration_eq : δ (planeVelocity I (axisIndex side))+(planeVelocity I (axisIndex side))^2 =
    ((2*positionParam I (freeIndex side)*(1+(l : positionField I)) : positionField I) : FunctionField I)*
      planeVelocity I (freeIndex side) +
    (((4*l^2+2*l+4*θ l : ParameterCurve (positionParam I 0)) : positionField I) : FunctionField I)*(planeVelocity I 0)^2+
      (r₁ : FunctionField I)*planeVelocity I 0+r₀

@[expose] def axisAcceleration {R : Type*} [CommRing R] (n y l l₁ sg σ τ₀ dl_t acc₀ a : R) : R :=
  let τ := τ₀-2*a
  l₁*τ^2+l*(2*n*l*τ+2*y*(sg*σ)-2*(acc₀-a^2)-dl_t*τ)+sg*dl_t*τ+2*y*(sg*σ)-2*n*l*τ+(l*τ+sg*σ)^2

private theorem axisAcceleration_map {R S : Type*} [CommRing R] [CommRing S] (f : R →+* S)
    (n y l l₁ sg σ τ₀ dl_t acc₀ a : R) :
    f (axisAcceleration n y l l₁ sg σ τ₀ dl_t acc₀ a) =
      axisAcceleration (f n) (f y) (f l) (f l₁) (f sg) (f σ) (f τ₀) (f dl_t) (f acc₀) (f a) := by
  simp only [axisAcceleration,map_add,map_sub,map_mul,map_pow,map_ofNat]

private theorem axisAcceleration_quadratic {R : Type*} [Field R] [CharZero R]
    (n y l l₁ sg σ τ₀ dl_t acc₀ a : R) :
    let g := axisAcceleration n y l l₁ sg σ τ₀ dl_t acc₀
    g a = (4*l^2+2*l+4*l₁)*a^2+((g 1-g (-1))/2)*a+g 0 := by
  dsimp only [axisAcceleration]
  ring

private theorem axisAcceleration_identity {E : Type*} [Field E] [Algebra ℂ E] [CharZero E]
    (δ : Derivation ℂ E E) (n y l l₁ sg σ τ₀ dl_t acc₀ a u v : E)
    (hsg : δ sg = 0) (hu : u = l*(τ₀-2*a)+sg*σ)
    (hl : δ l = l₁*(τ₀-2*a)) (ha : δ a = acc₀-a^2)
    (hτ : δ τ₀ = 2*n*l*(τ₀-2*a)+2*y*(v+sg*σ)-dl_t*(τ₀-2*a))
    (hσ : sg*δ σ = sg*dl_t*(τ₀-2*a)+2*y*(v+sg*σ)-2*n*l*(τ₀-2*a)) :
    δ u+u^2 = 2*y*(1+l)*v+axisAcceleration n y l l₁ sg σ τ₀ dl_t acc₀ a := by
  rw [hu,map_add,Derivation.leibniz,Derivation.leibniz,smul_eq_mul,smul_eq_mul,smul_eq_mul,smul_eq_mul,
    map_sub,Derivation.leibniz,smul_eq_mul,smul_eq_mul,hsg,hl,hτ,ha,show δ 2 = 0 from δ.map_natCast 2]
  unfold axisAcceleration
  linear_combination hσ

-- The two position charts use the same time derivation and opposite signs for σ.
set_option maxHeartbeats 1000000 in
theorem axis_model (k : Constants ℂ) (δ : Derivation ℂ (FunctionField I) (FunctionField I))
    (hδ : ∀ g, δ (toFF I g) = toFF I (D k g)) (ht : ¬ ConstMod I (coord .t)) (side : Bool)
    (hn : IsAlgebraic (TimeField I) (positionParam I (axisIndex side))) : Nonempty (AxisModel I k side δ) := by
  let B := positionField I
  let E := FunctionField I
  let F := ParameterCurve (positionParam I 0)
  let f := (positionField I).val.toRingHom
  let p := positionParam I
  let w := planeVelocity I
  let a := w 0
  let n : F := ⟨p (axisIndex side),mem_algebraicClosure_iff.mpr hn⟩
  let y := p (freeIndex side)
  let u := w (axisIndex side)
  let v := w (freeIndex side)
  let sg : B := axisSign side
  let σ := positionOffset k I
  let τ₀ := timeOffset k I
  let τ := f τ₀-2*a
  let b := algebraMap ℂ B k.dl*p 0
  let acc := algebraMap ℂ B k.hF-2*b*p 1
  letI : CharZero B := Algebra.charZero_of_charZero ℂ _
  letI : CharZero E := Algebra.charZero_of_charZero ℂ _
  obtain ⟨θ,hθ⟩ := curve_euler (p 0) (time_transcendental ht)
  have hnn : n ≠ 0 := fun H => position_nonzero (axisIndex side) (congrArg Subtype.val H)
  let l := θ n/n
  have hln : θ n=l*n := (div_mul_cancel₀ _ hnn).symm
  obtain ⟨dt,dc,dd,_⟩ := position_equations k δ hδ
  have restrict (x : F) : δ (f (x:B)) = τ*f (θ x:B) :=
    on_parameter_curve (p 0) (time_transcendental ht) δ θ hθ τ (dt.trans (mul_comm ..)) x
  have hn' : δ (f (n:B)) = f (n:B)*(u-f sg*f σ) := by
    cases side
    · change δ (positionImage I 1) = positionImage I 1*(w 1-f (-1)*f σ)
      rw [map_neg,map_one,neg_one_mul,sub_neg_eq_add]; exact dc
    · change δ (positionImage I 2) = positionImage I 2*(w 2-f 1*f σ)
      rw [map_one,one_mul]; exact dd
  have hy' : δ (f y) = f y*(v+f sg*f σ) := by
    cases side
    · change δ (positionImage I 2) = positionImage I 2*(w 2+f (-1)*f σ)
      rw [map_neg,map_one,neg_one_mul,← sub_eq_add_neg]; exact dd
    · change δ (positionImage I 1) = positionImage I 1*(w 1+f 1*f σ)
      rw [map_one,one_mul]; exact dc
  have hu : u = f (l:B)*τ+f sg*f σ := by
    have H := restrict n
    rw [hn',hln] at H
    change f (n:B)*(u-f sg*f σ) = τ*f ((l:B)*(n:B)) at H
    rw [map_mul] at H
    apply mul_left_cancel₀ (show f (n:B) ≠ 0 from positionImage_ne_zero I (axisIndex side))
    linear_combination H
  have ha : δ a = f acc-a^2 := by
    change δ (toFF I (coord .a)) = _
    rw [hδ,D_coord_a]
    simp only [acc,b,map_sub,map_mul,map_pow,map_ofNat,toFF_complex]
    change algebraMap ℂ E k.hF-a^2-2*algebraMap ℂ E k.dl*f (p 0)*f (p 1) =
      algebraMap ℂ E k.hF-2*(algebraMap ℂ E k.dl*f (p 0))*f (p 1)-a^2
    ring
  have db : δ (f b) = f b*τ := by
    change δ (algebraMap ℂ E k.dl*positionImage I 0) = _
    rw [Derivation.leibniz,smul_eq_mul,smul_eq_mul,δ.map_algebraMap,dt,mul_zero,add_zero]
    change _ = (algebraMap ℂ E k.dl*positionImage I 0)*τ
    exact (mul_assoc ..).symm
  have dN : δ (f (n:B)) = f (n:B)*f (l:B)*τ := by
    rw [hn',hu,add_sub_cancel_right]; ring
  have ds (x z : E) : δ (2*(x+z))=2*(δ x+δ z) := by
    rw [Derivation.leibniz,map_add,smul_eq_mul,smul_eq_mul,show δ 2=0 from δ.map_natCast 2,mul_zero,add_zero]
  have ddiff (x z : E) : δ (2*(x-z))=2*(δ x-δ z) := by
    rw [Derivation.leibniz,map_sub,smul_eq_mul,smul_eq_mul,show δ 2=0 from δ.map_natCast 2,mul_zero,add_zero]
  have hτ : δ (f τ₀) = 2*f (n:B)*f (l:B)*τ+2*f y*(v+f sg*f σ)-f b*τ := by
    change δ (2*(positionImage I 1+positionImage I 2)-f b) = _
    rw [map_sub,ds,db]
    cases side
    ·
      change 2*(δ (f (n:B))+δ (f y))-_ = _
      rw [dN,hy']; ring
    · change 2*(δ (f y)+δ (f (n:B)))-_ = _
      rw [dN,hy']; ring
  have hσ : f sg*δ (f σ) = f sg*f b*τ+2*f y*(v+f sg*f σ)-2*f (n:B)*f (l:B)*τ := by
    change f sg*δ (f b+2*(positionImage I 1-positionImage I 2)) = _
    rw [map_add,ddiff,db]
    cases side
    · change f (-1)*(f b*τ+2*(δ (f (n:B))-δ (f y))) = _
      rw [dN,hy']
      change f (-1)*(f b*τ+2*(_-_)) = f (-1)*f b*τ+2*f y*(v+f (-1)*f σ)-2*f (n:B)*f (l:B)*τ
      rw [show f sg=f (-1) from rfl,map_neg,map_one]; ring
    · change f 1*(f b*τ+2*(δ (f y)-δ (f (n:B)))) = _
      rw [dN,hy']
      change f 1*(f b*τ+2*(_-_)) = f 1*f b*τ+2*f y*(v+f 1*f σ)-2*f (n:B)*f (l:B)*τ
      rw [show f sg=f 1 from rfl,map_one]; ring
  let g := axisAcceleration (n:B) y (l:B) (θ l:B) sg σ τ₀ b acc
  let r₁ := (g 1-g (-1))/2
  have hsg : δ (f sg)=0 := by cases side <;> simp [sg,axisSign,δ.map_one_eq_zero]
  have H := axisAcceleration_identity δ (f (n:B)) (f y) (f (l:B)) (f (θ l:B)) (f sg) (f σ)
    (f τ₀) (f b) (f acc) a u v hsg hu ((restrict l).trans (mul_comm ..)) ha hτ hσ
  rw [axisAcceleration_quadratic] at H
  refine ⟨⟨θ,hθ,n,rfl,l,hln,(l:B)*τ₀+sg*σ,r₁,g 0,?_,?_⟩⟩
  · change u = f (-2*(l:B))*a+f ((l:B)*τ₀+sg*σ)
    rw [hu]
    conv_rhs => simp only [map_add f,map_mul f,map_neg f,map_ofNat f]
    dsimp only [τ]; ring
  · have hg (i : B) : f (g i) = _ := axisAcceleration_map f (n:B) y (l:B) (θ l:B) sg σ τ₀ b acc i
    change δ u+u^2 = f (2*y*(1+(l:B)))*v+f (4*(l:B)^2+2*(l:B)+4*(θ l:B))*a^2+f r₁*a+f (g 0)
    simp only [r₁,map_div₀,map_sub,map_add,map_mul,map_pow,map_one,map_ofNat,hg,map_neg,map_zero]
    linear_combination H

end
end QS.ThreefoldFibreProof
