module

public import QS.Lib.ThreefoldFibreLineTrace
public import QS.Lib.ThreefoldFibreLine
import QS.Proofs.PlaceInduced
import QS.Proofs.Places
import Mathlib.Tactic.LinearCombination

/-! Extract the two genuine derivations of the relative constant field
from the constant and linear coefficients of the ambient vector field. -/

@[expose] public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading TStar.RegularChartPoint
noncomputable section

structure LineMotion {L : Type} [Field L] [Algebra ℂ L] (r : LineTrace L) (s : Bool) where
  ξ : Derivation ℂ L L
  ζ : Derivation ℂ L L
  ξt : ξ r.t = -2*r.t
  ζt : ζ r.t = r.t*r.τ
  ξc : ξ r.c = r.c*r.u₁ s
  ζc : ζ r.c = r.c*(r.u+r.σ)
  ξd : ξ r.d = r.d*r.v₁ s
  ζd : ζ r.d = r.d*(r.v-r.σ)
  ξH : ξ r.H = r.linearRate s
  ζH : ζ r.H = r.constantRate

private theorem motion_of_rates {L E : Type} [Field L] [Field E] [Algebra ℂ L] [Algebra L E]
    [Algebra ℂ E] [IsScalarTower ℂ L E] (r : LineTrace L) (s : Bool) (a : E) (ha : Transcendental L a)
    (δ : Derivation ℂ E E) (f : L →+* E) (hf : f=algebraMap L E)
    (ht : δ (f r.t)=f (-2*r.t)*a+f (r.t*r.τ))
    (hc : δ (f r.c)=f (r.c*r.u₁ s)*a+f (r.c*(r.u+r.σ)))
    (hd : δ (f r.d)=f (r.d*r.v₁ s)*a+f (r.d*(r.v-r.σ)))
    (hH : δ (f r.H)=f (r.linearRate s)*a+f r.constantRate) : Nonempty (LineMotion r s) := by
  subst f
  obtain ⟨z,j,h⟩ := line_projections a ha
  let ξ := j.compDer (δ.compAlgebraMap L)
  let ζ := z.compDer (δ.compAlgebraMap L)
  have both (v b c : L) (H : δ (algebraMap L E v)=algebraMap L E b*a+algebraMap L E c) :
      ξ v=b ∧ ζ v=c := by
    change j (δ (algebraMap L E v))=b ∧ z (δ (algebraMap L E v))=c
    rw [H]; exact (h ..).symm
  exact ⟨⟨ξ,ζ,(both _ _ _ ht).1,(both _ _ _ ht).2,(both _ _ _ hc).1,(both _ _ _ hc).2,
    (both _ _ _ hd).1,(both _ _ _ hd).2,(both _ _ _ hH).1,(both _ _ _ hH).2⟩⟩

variable {I : Ideal ChartRing} [I.IsPrime]

def lineData (k : Constants ℂ) (u v : FibreConstants I) : LineTrace (FibreConstants I) :=
  let p (j : Fin 3) := algebraMap (positionField I) (FibreConstants I) (positionParam I j)
  let f := algebraMap ℂ (FibreConstants I)
  ⟨p 0,p 1,p 2,f k.dl,f k.hF,f k.hFF,f (profileG k/12),f k.omG,u,v⟩

private theorem slope_eq_ratio {B : Type} [Field B] [CharZero B] (t c d G : B) :
    4*(G/(16*t*c*d))/3 = G/12/(t*(c*d)) := by
  simp only [div_eq_mul_inv,mul_inv_rev]
  ring

theorem line_slope (k : Constants ℂ) (u v : FibreConstants I) :
    (lineData k u v).Y = algebraMap (positionField I) (FibreConstants I) (InfinityPlace.slope k I) := by
  let L := FibreConstants I
  let f := algebraMap (positionField I) L
  letI : CharZero L := Algebra.charZero_of_charZero ℂ L
  simp only [InfinityPlace.slope,faceG,map_div₀,map_mul,map_ofNat]
  apply Eq.symm
  rw [slope_eq_ratio]
  change f (algebraMap ℂ (positionField I) (profileG k))/12/_ = algebraMap ℂ L (profileG k/12)/_
  rw [map_div₀,map_ofNat]; rfl

private theorem actual_sum_trace (k : Constants ℂ) (δ : Derivation ℂ (FunctionField I) (FunctionField I))
    (hδ : ∀ g, δ (toFF I g) = toFF I (D k g)) :
    let p := positionImage I
    let w := planeVelocity I
    let σ := (positionOffset k I : FunctionField I)
    let f := algebraMap ℂ (FunctionField I)
    velocityRow (p 0) (p 1) (p 2) (w 0+f k.dl/2*p 0) (-(f k.dl/2))
      (w 1+σ) (w 2-σ) (δ (w 1+w 2)) (f k.hF) (f k.hFF) (f k.omF) (f k.omG)=0 := by
  let E := FunctionField I
  let φ := IsScalarTower.toAlgHom ℂ ChartRing E
  obtain ⟨_,dc,dd,_⟩ := position_equations k δ hδ
  have H := velocityRow_of_chart (δ := δ) φ hδ
  have C : δ (positionImage I 1)/positionImage I 1=planeVelocity I 1+(positionOffset k I:E) := by
    rw [dc,mul_div_cancel_left₀ _ (positionImage_ne_zero I 1)]
  have D' : δ (positionImage I 2)/positionImage I 2=planeVelocity I 2-(positionOffset k I:E) := by
    rw [dd,mul_div_cancel_left₀ _ (positionImage_ne_zero I 2)]
  change velocityRow (positionImage I 0) (positionImage I 1) (positionImage I 2) (φ (xMean k))
    (algebraMap ℂ E (-(k.dl/2))) _ _ _ _ _ _ _=0 at H
  have hx : φ (xMean k)=planeVelocity I 0+algebraMap ℂ E k.dl/2*positionImage I 0 := by
    simp only [xMean,map_add,map_mul,AlgHom.commutes,map_div₀,map_ofNat]; rfl
  rw [show φ (coord .c)=positionImage I 1 from rfl,show φ (coord .d)=positionImage I 2 from rfl,hx,map_neg,map_div₀,map_ofNat,C,D',show ∀ x y σ : E, x+σ+(y-σ)=x+y by intros; ring] at H
  exact H

private theorem sum_rate {E : Type} [Field E] [CharZero E] [Algebra ℂ E]
    (r : LineTrace E) (s : Bool) (a u v : E) (δ : Derivation ℂ E E)
    (ht : r.t ≠ 0) (hc : r.c ≠ 0) (hd : r.d ≠ 0) (hκ : δ r.κ=0)
    (dt : δ r.t=r.t*(r.τ-2*a)) (dp : δ r.p=r.p*(u+v)) (da : δ a=r.A-a^2)
    (hu : u=r.u₁ s*a+r.u) (hv : v=r.v₁ s*a+r.v)
    (H : velocityRow r.t r.c r.d (a+r.dl/2*r.t) (-(r.dl/2)) (u+r.σ) (v-r.σ) (δ (u+v))
      r.h r.hff (12*r.κ+4) r.g=0) : δ r.H=r.linearRate s*a+r.constantRate := by
  have S : u+v=r.Y*a+r.H := by rw [hu,hv]; cases s <;> simp [LineTrace.u₁,LineTrace.v₁,LineTrace.H] <;> ring
  have dY : δ r.Y = -r.Y*(r.τ-2*a+(u+v)) := by
    unfold LineTrace.Y
    rw [Derivation.leibniz_div,Derivation.leibniz,hκ,dt,dp]
    simp only [smul_eq_mul]
    have hp : r.p ≠ 0 := mul_ne_zero hc hd
    generalize r.p=P at hp ⊢
    field_simp [hp,ht]; ring
  have dS : δ (u+v) = -r.Y*(r.τ-2*a+(r.Y*a+r.H))*a+r.Y*(r.A-a^2)+δ r.H := by
    rw [S,map_add,Derivation.leibniz,smul_eq_mul,smul_eq_mul,da,dY,S]; ring
  rw [dS,hu,hv] at H
  exact r.rate s a _ ht hc hd H

-- Transport the scalar maps and the two affine velocity identities into the original trace.
set_option maxHeartbeats 1100000 in
theorem line_motion (k : Constants ℂ) (hs : IsDStable k I) (ha : Transcendental (FibreConstants I) (planeVelocity I 0))
    (s : Bool) (u v : FibreConstants I)
    (hu : planeVelocity I 1=(((lineData k u v).u₁ s : FibreConstants I):FunctionField I)*planeVelocity I 0+u)
    (hv : planeVelocity I 2=(((lineData k u v).v₁ s : FibreConstants I):FunctionField I)*planeVelocity I 0+v) :
    Nonempty (LineMotion (lineData k u v) s) := by
  let B := positionField I
  let L := FibreConstants I
  let E := FunctionField I
  let r := lineData k u v
  let f := L.val.toRingHom
  let m := r.map f
  let a := planeVelocity I 0
  letI : IsScalarTower ℂ L E := IsScalarTower.of_algebraMap_eq (fun _ => rfl)
  letI : CharZero E := Algebra.charZero_of_charZero ℂ E
  obtain ⟨δ,hδ₀,_⟩ := QS.PlaceInduced.proof k I inferInstance hs E
  have hδ (g : ChartRing) : δ (toFF I g)=toFF I (D k g) := by simpa [E,toExt] using hδ₀ g
  obtain ⟨dt,dc,dd,dp⟩ := position_equations k δ hδ
  have F (z : ℂ) : f (algebraMap ℂ L z)=algebraMap ℂ E z := rfl
  have κ : m.κ=algebraMap ℂ E (profileG k/12) := rfl
  have om : 12*m.κ+4=algebraMap ℂ E k.omF := by
    rw [κ,profileG,map_div₀,map_sub,map_ofNat,map_ofNat]; ring
  have Y : f r.Y = m.Y := by simp only [LineTrace.Y,LineTrace.p,m,LineTrace.map,map_div₀,map_mul]
  have u1 : f (r.u₁ s)=m.u₁ s := by cases s <;> first | exact Y | exact map_zero _
  have v1 : f (r.v₁ s)=m.v₁ s := by cases s <;> first | exact Y | exact map_zero _
  have U : planeVelocity I 1=m.u₁ s*a+m.u := hu.trans (by rw [← u1]; rfl)
  have V : planeVelocity I 2=m.v₁ s*a+m.v := hv.trans (by rw [← v1]; rfl)
  have σα : f r.σ=m.σ := by simp only [LineTrace.σ,m,LineTrace.map,map_add,map_sub,map_mul,map_ofNat]
  have τα : f r.τ=m.τ := by simp only [LineTrace.τ,m,LineTrace.map,map_sub,map_add,map_mul,map_ofNat]
  have da : δ a=m.A-a^2 := by
    change δ (toFF I (coord .a))=_
    rw [hδ,D_coord_a]
    simp only [map_sub,map_mul,map_pow,map_ofNat,toFF_complex]
    change algebraMap ℂ E k.hF-a^2-2*algebraMap ℂ E k.dl*m.t*m.c =
      algebraMap ℂ E k.hF-2*algebraMap ℂ E k.dl*m.t*m.c-a^2
    ring
  have ds := sum_rate m s a _ _ δ (positionImage_ne_zero I 0) (positionImage_ne_zero I 1) (positionImage_ne_zero I 2)
    (by rw [κ,δ.map_algebraMap]) dt dp da U V (by rw [om]; exact actual_sum_trace k δ hδ)
  apply motion_of_rates r s a ha δ f rfl
  · simp only [map_mul,map_neg,map_ofNat,τα]
    change δ (positionImage I 0)=_
    rw [dt]; change m.t*(m.τ-2*a) = -2*m.t*a+m.t*m.τ; ring
  · simp only [map_mul,map_add,σα,u1]
    change δ (positionImage I 1)=_
    rw [dc,U]; change m.c*(m.u₁ s*a+m.u+m.σ)=m.c*m.u₁ s*a+m.c*(m.u+m.σ); ring
  · simp only [map_mul,map_sub,σα,v1]
    change δ (positionImage I 2)=_
    rw [dd,V]; change m.d*(m.v₁ s*a+m.v-m.σ)=m.d*m.v₁ s*a+m.d*(m.v-m.σ); ring
  · rw [r.map_linearRate,r.map_constantRate,show f r.H=m.H from map_add f ..]
    exact ds

end
end QS.ThreefoldFibreProof
