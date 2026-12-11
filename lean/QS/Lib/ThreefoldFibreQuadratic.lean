module

public import QS.Lib.ThreefoldFibreTraceCoefficient
import QS.Proofs.PlaceInduced
import QS.Proofs.Places
import Mathlib.Tactic.LinearCombination

/-! M148 Lemma 2 over the relative algebraic time curve. The cleared
velocity trace defines u-v as a quadratic polynomial in a over the
position field whenever cd is algebraic over time. -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading TStar.RegularChartPoint IntermediateField
noncomputable section

private theorem vanishing_trace {E : Type} [Field E] [Algebra ℂ E] [CharZero E]
    (r : TraceData E) (δ : Derivation ℂ E E) (a u v : E)
    (hδ : δ r.dl = 0) (ht : δ r.t = r.t*r.speed a) (hc : δ r.c = r.c*(u+r.offset))
    (hd : δ r.d = r.d*(v-r.offset)) (ha : δ a = r.acceleration a)
    (hl : δ r.lam = r.speed a*r.lam₁) (hs : u+v = r.lam*r.speed a)
    (H : velocityRow r.t r.c r.d (a+r.dl/2*r.t) (-(r.dl/2)) (u+r.offset) (v-r.offset)
      (δ (u+v)) r.hF r.hFF r.omF r.omG = 0) : r.equation a (u-v) = 0 := by
  have hτ : δ (r.speed a) = 2*r.c*(u+r.offset)+2*r.d*(v-r.offset)-2*r.acceleration a-r.dl*r.t*r.speed a := by
    change δ (2*(r.c+r.d-a)-r.dl*r.t) = _
    rw [map_sub,δ.leibniz,δ.leibniz,show δ 2 = 0 from δ.map_natCast 2,smul_eq_mul,smul_eq_mul,smul_eq_mul,smul_eq_mul,
      map_sub,map_add,hδ,ht,hc,hd,ha]
    ring
  have hsum : δ (u+v) = r.lam*(2*r.c*(u+r.offset)+2*r.d*(v-r.offset)-2*r.acceleration a-r.dl*r.t*r.speed a)
      +r.lam₁*r.speed a^2 := by
    rw [hs,δ.leibniz,smul_eq_mul,smul_eq_mul,hτ,hl]
    ring
  rw [hsum] at H
  dsimp only [TraceData.equation]
  rw [← hs]
  rw [show (u+v+(u-v))/2 = u by ring,show (u+v-(u-v))/2 = v by ring]
  exact H

variable {I : Ideal ChartRing} [I.IsPrime]

-- Restricting the time derivation and the actual trace uses three nested intermediate fields.
set_option maxHeartbeats 1100000 in
/-- The coefficients lie in the position field itself. No finite extension
or choice of a valuation is needed for the quadratic parametrization. -/
theorem quadratic_normal_form (k : Constants ℂ) (hk : k.dl ≠ 0) (hs : IsDStable k I)
    (ht : ¬ ConstMod I (coord .t)) (hb : Algebra.trdeg ℂ (positionField I) = 2)
    (hp : IsAlgebraic (TimeField I) (positionParam I 1*positionParam I 2)) :
    (∃ s₁ s₀ : positionField I, planeVelocity I 1+planeVelocity I 2 =
      (s₁ : FunctionField I)*planeVelocity I 0+s₀) ∧
    ∃ q₂ q₁ q₀ : positionField I, planeVelocity I 1-planeVelocity I 2 =
      (q₂ : FunctionField I)*(planeVelocity I 0)^2+q₁*planeVelocity I 0+q₀ := by
  let B := positionField I
  let E := FunctionField I
  let p := positionParam I
  let w := planeVelocity I
  let F := ParameterCurve (p 0)
  let t : F := curveTime (p 0)
  let y : F := ⟨p 1*p 2,mem_algebraicClosure_iff.mpr hp⟩
  letI : CharZero B := Algebra.charZero_of_charZero ℂ _
  letI : CharZero E := Algebra.charZero_of_charZero ℂ _
  letI : CharZero F := Algebra.charZero_of_charZero ℂ _
  have htn : t ≠ 0 := fun h => position_nonzero (I := I) 0 (congrArg Subtype.val h)
  have hyn : y ≠ 0 := fun h => mul_ne_zero (position_nonzero 1) (position_nonzero 2) (congrArg Subtype.val h)
  obtain ⟨θ,hθ⟩ := curve_euler (p 0) (time_transcendental ht)
  let l := θ y/y
  let ℓ := algebraMap ℂ F k.dl
  let r : TraceData B := ⟨p 0,p 1,p 2,algebraMap ℂ B k.dl,algebraMap ℂ B k.hF,
    algebraMap ℂ B k.hFF,algebraMap ℂ B k.omF,algebraMap ℂ B k.omG,(l : B),(θ l : B)⟩
  let f := (positionField I).val.toRingHom
  let z := r.map f
  let a := w 0
  let u := w 1
  let v := w 2
  let τ := z.speed a
  have hn : r.coefficient ≠ 0 :=
    free_trace_coefficient (p 1) (p 2) y t ℓ l htn ((map_ne_zero _).mpr hk) hyn rfl
      (free_position_transcendental hb hp)
  obtain ⟨δ,hδ0,_⟩ := QS.PlaceInduced.proof k I inferInstance hs E
  have hδ (g : ChartRing) : δ (toFF I g) = toFF I (D k g) := by simpa [E,toExt] using hδ0 g
  obtain ⟨dt,dc,dd,dp⟩ := position_equations k δ hδ
  have ht' : δ z.t = z.t*τ := by
    change δ (positionImage I 0) = _
    rw [dt]
    change z.t * (2*(z.c+z.d)-z.dl*z.t-2*a) = z.t * (2*(z.c+z.d-a)-z.dl*z.t)
    ring
  have restrict (b : F) : δ (f (b : B)) = τ*f (θ b : B) :=
    on_parameter_curve (p 0) (time_transcendental ht) δ θ hθ τ (ht'.trans (mul_comm _ _)) b
  have hfY : f (y : B) ≠ 0 := (map_ne_zero _).mpr (Subtype.coe_ne_coe.mpr hyn)
  have hsum : u+v = z.lam*τ := by
    have h := restrict y
    change δ (positionImage I 1*positionImage I 2) = _ at h
    rw [dp] at h
    change u+v = f ((θ y : B)/(y : B))*τ
    rw [map_div₀]
    apply (mul_left_cancel₀ hfY)
    change (positionImage I 1*positionImage I 2)*(u+v) = _
    rw [h]
    change τ*f (θ y : B) = f (y : B)*(f (θ y : B)/f (y : B)*τ)
    field_simp
  have hacc : δ a = z.acceleration a := by
    change δ (toFF I (coord .a)) = _
    rw [hδ,D_coord_a]
    simp only [map_sub,map_mul,map_pow,map_ofNat,toFF_complex]
    rfl
  let φ := IsScalarTower.toAlgHom ℂ ChartRing E
  have hr := velocityRow_of_chart (δ := δ) φ hδ
  have HC : δ z.c / z.c = u+z.offset := by
    change δ (positionImage I 1)/positionImage I 1 = _
    rw [dc,mul_div_cancel_left₀ _ (positionImage_ne_zero I 1)]
    rfl
  have HD : δ z.d / z.d = v-z.offset := by
    change δ (positionImage I 2)/positionImage I 2 = _
    rw [dd,mul_div_cancel_left₀ _ (positionImage_ne_zero I 2)]
    rfl
  change velocityRow z.t z.c z.d (φ (xMean k)) (algebraMap ℂ E (-(k.dl/2))) (δ z.c / z.c) (δ z.d / z.d)
    (δ (δ z.c / z.c + δ z.d / z.d)) z.hF z.hFF z.omF z.omG = 0 at hr
  have hx : φ (xMean k) = a+z.dl/2*z.t := by simp only [xMean,map_add,map_mul,AlgHom.commutes,map_div₀,map_ofNat]; rfl
  rw [hx,map_neg,map_div₀,map_ofNat,HC,HD,show u+z.offset+(v-z.offset) = u+v by ring] at hr
  have hzero := vanishing_trace z δ a u v (δ.map_algebraMap k.dl) ht' dc dd hacc (restrict l) hsum hr
  rw [TraceData.linear_difference,TraceData.quadratic_remainder] at hzero
  have he (j : B) : z.equation (f j) 0 = f (r.equation j 0) := by
    rw [TraceData.map_equation,map_zero]
  have hneg : z.equation (-1) 0 = f (r.equation (-1) 0) := by simpa only [map_neg,map_one] using he (-1)
  have hone : z.equation 1 0 = f (r.equation 1 0) := by simpa only [map_one] using he 1
  have hnull : z.equation 0 0 = f (r.equation 0 0) := by simpa only [map_zero] using he 0
  rw [hneg,hone,hnull,← TraceData.map_coefficient] at hzero
  let q₀ := r.equation 0 0
  let q₁ := (r.equation 1 0-r.equation (-1) 0)/2
  let q₂ := (r.equation 1 0+r.equation (-1) 0)/2-q₀
  refine ⟨⟨-2*(l : B),(l : B)*timeOffset k I,?_⟩,?_⟩
  · change u+v = f (-2*(l:B))*a+f ((l:B)*timeOffset k I)
    rw [hsum,map_mul,map_mul,map_neg,map_ofNat]
    change f (l:B)*(2*(z.c+z.d-a)-z.dl*z.t) = -2*f (l:B)*a+f (l:B)*(2*(z.c+z.d)-z.dl*z.t)
    ring
  refine ⟨-q₂/r.coefficient,-q₁/r.coefficient,-q₀/r.coefficient,?_⟩
  change u-v = f (-q₂/r.coefficient)*a^2+f (-q₁/r.coefficient)*a+f (-q₀/r.coefficient)
  simp only [map_div₀,map_neg]
  have hn' := (map_ne_zero f).mpr hn
  generalize f r.coefficient = b at hn' hzero ⊢
  field_simp [hn']
  dsimp only [q₂,q₁,q₀]
  simp only [map_div₀,map_sub,map_add,map_ofNat]
  linear_combination hzero

theorem quadratic_difference (k : Constants ℂ) (hk : k.dl ≠ 0) (hs : IsDStable k I)
    (ht : ¬ ConstMod I (coord .t)) (hb : Algebra.trdeg ℂ (positionField I) = 2)
    (hp : IsAlgebraic (TimeField I) (positionParam I 1*positionParam I 2)) :
    ∃ q₂ q₁ q₀ : positionField I, planeVelocity I 1-planeVelocity I 2 =
      (q₂ : FunctionField I)*(planeVelocity I 0)^2+q₁*planeVelocity I 0+q₀ :=
  (quadratic_normal_form k hk hs ht hb hp).2

end
end QS.ThreefoldFibreProof
