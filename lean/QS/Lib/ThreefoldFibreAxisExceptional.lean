module

public import QS.Lib.ThreefoldFibreAxisCurve
import QS.Proofs.SurfaceParameters
import Mathlib.RingTheory.AlgebraicIndependent.TranscendenceBasis
import QS.Proofs.PlaceInduced
import QS.Proofs.Places
import Mathlib.Algebra.CharP.Algebra
import Mathlib.Tactic.LinearCombination

/-! At the exceptional exponent, an acceleration algebraic over the positions
would be algebraic over time. Comparing its acceleration field in the free
position then makes time constant. This avoids commuting two extended
partial derivations on the relative algebraic closure. -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading
open scoped IntermediateField
noncomputable section

private theorem two_constant_products {L : Type} [Field L] [Algebra ℂ L] (t n : L)
    (ht : Transcendental ℂ t) (hn : n ≠ 0) (u v : ℂ)
    (hu : algebraMap ℂ L u = t*n) (hv : algebraMap ℂ L v = t*n^2) : False := by
  have h : algebraMap ℂ L (u^2/v) = t := by
    rw [map_div₀,map_pow,hu,hv]
    field_simp [ht.ne_zero,hn]
  exact ht (h ▸ isAlgebraic_algebraMap (u^2/v))

private theorem exceptional_curve_equation {L : Type} [Field L] [Algebra ℂ L]
    (t n y : L) (ht : Transcendental ℂ t) (hn : n ≠ 0)
    (hy : y ∉ ParameterCurve t) (k₀ dl hF : ℂ) (hδ : dl ≠ 0)
    (hk : algebraMap ℂ L k₀ = t*n^2) (N A : ParameterCurve t) (hN : (N:L)=n)
    (θ : Derivation ℂ (ParameterCurve t) (ParameterCurve t)) (hθ : θ (curveTime t)=curveTime t)
    (mirror : Bool)
    (hacc : ((θ A : ParameterCurve t):L)*(2*(n+y-(A:L))-algebraMap ℂ L dl*t) =
      algebraMap ℂ L hF-(A:L)^2-2*algebraMap ℂ L dl*t*(if mirror then y else n)) : False := by
  let F := ParameterCurve t
  let T : F := curveTime t
  let D : F := algebraMap ℂ F dl
  let H : F := algebraMap ℂ F hF
  let ι := F.val.toRingHom
  letI : CharZero L := Algebra.charZero_of_charZero ℂ _
  letI : CharZero F := Algebra.charZero_of_charZero ℂ _
  have htθ : θ T ≠ 0 := hθ ▸ (fun e => ht.ne_zero (congrArg Subtype.val e))
  have DD : ι D = algebraMap ℂ L dl := rfl
  have HH : ι H = algebraMap ℂ L hF := rfl
  have TT : ι T = t := rfl
  have noLinear (b c : F) (e : ι b*y = ι c) : b = 0 := by
    by_contra hb
    have hv : ι (c/b) = y := by
      rw [map_div₀,← e,mul_div_cancel_left₀ _ ((map_ne_zero ι).mpr hb)]
    exact hy (hv ▸ (c/b).property)
  have calc0 (q : ℂ) (sg : ℤ) (hsg : sg = 1 ∨ sg = -1)
      (H' : 2*algebraMap ℂ L dl*t*n = (sg:L)*(algebraMap ℂ L hF-algebraMap ℂ L q^2)) : False := by
    apply two_constant_products t n ht hn ((sg:ℂ)*(hF-q^2)/(2*dl)) k₀ _ hk
    rw [map_div₀,map_mul,map_intCast,map_sub,map_pow,map_mul,map_ofNat]
    apply (div_eq_iff (mul_ne_zero (by norm_num) ((map_ne_zero _).mpr hδ))).mpr
    linear_combination -H'
  cases mirror
  · simp only [Bool.false_eq_true,if_false] at hacc
    have h := noLinear (2*θ A) (H-A^2-2*D*T*N-θ A*(2*(N-A)-D*T)) (by
      simp only [map_mul,map_sub,map_add,map_pow,map_ofNat,HH,DD,TT]
      change 2*ι (θ A)*y = algebraMap ℂ L hF-(ι A)^2-2*algebraMap ℂ L dl*t*ι N-ι (θ A)*(2*(ι N-ι A)-algebraMap ℂ L dl*t)
      rw [show ι N = n from hN]
      change ι (θ A)*(2*(n+y-ι A)-algebraMap ℂ L dl*t) = algebraMap ℂ L hF-(ι A)^2-2*algebraMap ℂ L dl*t*_ at hacc
      linear_combination hacc)
    have hz : θ A = 0 := (mul_eq_zero.mp h).resolve_left (by norm_num)
    obtain ⟨q,hq⟩ := euler_constants θ (parameter_curve_dimension t) htθ hz
    have hq' : algebraMap ℂ L q = (A:L) := congrArg Subtype.val hq
    rw [hz,show ((0:F):L)=0 from rfl,zero_mul,← hq'] at hacc
    exact calc0 q 1 (Or.inl rfl) (by push_cast; linear_combination hacc)
  · simp only [ite_true] at hacc
    have h := noLinear (2*(θ A+D*T)) (H-A^2-θ A*(2*(N-A)-D*T)) (by
      simp only [map_mul,map_sub,map_add,map_pow,map_ofNat,HH,DD,TT]
      change 2*(ι (θ A)+algebraMap ℂ L dl*t)*y = algebraMap ℂ L hF-(ι A)^2-ι (θ A)*(2*(ι N-ι A)-algebraMap ℂ L dl*t)
      rw [show ι N=n from hN]
      change ι (θ A)*(2*(n+y-ι A)-algebraMap ℂ L dl*t) = algebraMap ℂ L hF-(ι A)^2-2*algebraMap ℂ L dl*t*_ at hacc
      linear_combination hacc)
    have hz : θ A+D*T = 0 := (mul_eq_zero.mp h).resolve_left (by norm_num)
    have hzero : θ (A+D*T) = 0 := by
      rw [map_add,Derivation.leibniz,smul_eq_mul,smul_eq_mul,hθ,show θ D=0 from θ.map_algebraMap dl,mul_zero,add_zero]
      exact hz
    obtain ⟨q,hq⟩ := euler_constants θ (parameter_curve_dimension t) htθ hzero
    have hq' : algebraMap ℂ L q = (A:L)+algebraMap ℂ L dl*t := congrArg Subtype.val hq
    have hA : (A:L) = algebraMap ℂ L q-algebraMap ℂ L dl*t := by rw [hq']; ring
    have hA' : ((θ A:F):L) = -(algebraMap ℂ L dl*t) :=
      congrArg Subtype.val (eq_neg_of_add_eq_zero_left hz)
    rw [hA',hA] at hacc
    exact calc0 q (-1) (Or.inr rfl) (by push_cast; linear_combination -hacc)

variable {I : Ideal ChartRing} [I.IsPrime]

-- The algebraic time curve is taken inside the relative algebraic closure of the positions.
set_option maxHeartbeats 1300000 in
theorem exceptional_axis_transcendental (k : Constants ℂ) (hk : k.dl ≠ 0) (hs : IsDStable k I)
    (ht : ¬ ConstMod I (coord .t)) (hb : Algebra.trdeg ℂ (positionField I) = 2)
    (P : InfinityPlace I) (mirror : Bool) (hP : if mirror then ConicCentre P 1 0 else ConicCentre P 0 1)
    (he : positionImage I 0*(positionImage I (axisIndex mirror))^2 ∈ (⊥ : IntermediateField ℂ (FunctionField I))) :
    Transcendental (positionField I) (planeVelocity I 0) := by
  intro halg
  let B := positionField I
  let E := FunctionField I
  let L := FibreConstants I
  let p (j : Fin 3) : L := algebraMap B L (positionParam I j)
  let f := L.val.toRingHom
  letI : IsScalarTower ℂ L E := IsScalarTower.of_algebraMap_eq (fun _ => rfl)
  let a : L := ⟨_,mem_algebraicClosure_iff.mpr halg⟩
  let t := p 0
  let n := p (axisIndex mirror)
  let y := p (freeIndex mirror)
  let τ : L := algebraMap B L (timeOffset k I)-2*a
  let σ : L := algebraMap B L (positionOffset k I)
  let acc : L := algebraMap ℂ L k.hF-a^2-2*algebraMap ℂ L k.dl*t*p 1
  obtain ⟨δ,hδ0,_⟩ := QS.PlaceInduced.proof k I inferInstance hs E
  have hδ (g : ChartRing) : δ (toFF I g) = toFF I (D k g) := by simpa [E,toExt] using hδ0 g
  obtain ⟨dt,dc,dd,_⟩ := position_equations k δ hδ
  have ht' : Transcendental ℂ t := fun h => transcendental_of_nonconstant I _ ht (h.algHom (L.val.restrictScalars ℂ))
  have hd : Algebra.trdeg ℂ L ≤ 2 := by
    rw [← trdeg_add_eq ℂ B (A := L),trdeg_eq_zero (R := B) (A := L),add_zero,hb]
  have hdt : δ (f t) = f (t*τ) := dt
  have hda : δ (f a) = f acc := by
    change δ (toFF I (coord .a)) = _
    rw [hδ,D_coord_a]
    simp only [map_sub,map_mul,map_pow,map_ofNat,toFF_complex]
    rfl
  have out : ¬ ∃ b : L, f b = δ (f y) := by
    rintro ⟨b,hb'⟩
    apply axis_polar_transcendental P mirror hP
    apply mem_algebraicClosure_iff.mp
    have hn (i : Fin 3) : f (p i) ≠ 0 := positionImage_ne_zero I i
    cases mirror
    · change f b = δ (positionImage I 2) at hb'
      rw [dd] at hb'
      have eq : f (b/p 2+σ) = planeVelocity I 2 := by
        rw [map_add,map_div₀,hb']
        change f (p 2)*(planeVelocity I 2-f σ)/f (p 2)+f σ = _
        rw [mul_div_cancel_left₀ _ (hn 2),sub_add_cancel]
      exact eq ▸ (b/p 2+σ).property
    · change f b = δ (positionImage I 1) at hb'
      rw [dc] at hb'
      have eq : f (b/p 1-σ) = planeVelocity I 1 := by
        rw [map_sub,map_div₀,hb']
        change f (p 1)*(planeVelocity I 1+f σ)/f (p 1)-f σ = _
        rw [mul_div_cancel_left₀ _ (hn 1),add_sub_cancel_right]
      exact eq ▸ (b/p 1-σ).property
  let F := ParameterCurve t
  have hA := algebraic_axis_acceleration δ t a y ht' hd ⟨t*τ,hdt.symm⟩ ⟨acc,hda.symm⟩ out
  let A : F := ⟨a,mem_algebraicClosure_iff.mpr hA⟩
  obtain ⟨θ,hθ⟩ := curve_euler t ht'
  have restrict (x : F) : δ (f (x:L)) = f (τ*(θ x:L)) := by
    rw [map_mul]
    exact on_parameter_curve t ht' δ θ hθ (f τ) (hdt.trans ((map_mul f ..).trans (mul_comm ..))) x
  have hy : y ∉ F := fun h => out ⟨_,(restrict (⟨y,h⟩ : F)).symm⟩
  obtain ⟨k₀,hk₀⟩ := IntermediateField.mem_bot.mp he
  have hh : algebraMap ℂ L k₀ = t*n^2 := f.injective hk₀
  have hN : n ∈ F := by
    apply mem_algebraicClosure_iff.mpr
    apply IsAlgebraic.of_pow (n := 2) (by decide)
    let b : ℂ⟮t⟯ := algebraMap ℂ _ k₀ / IntermediateField.AdjoinSimple.gen ℂ t
    have eq : (b:L) = n^2 := by
      change algebraMap ℂ L k₀/t = n^2
      rw [hh,mul_div_cancel_left₀ _ ht'.ne_zero]
    exact eq ▸ isAlgebraic_algebraMap b
  let N : F := ⟨n,hN⟩
  have H := restrict A
  change δ (f a) = _ at H
  rw [hda] at H
  have hfinal : τ*(θ A:L) = acc := (f.injective H).symm
  have hτ : τ = 2*(n+y-a)-algebraMap ℂ L k.dl*t := by
    cases mirror <;> change 2*(p 1+p 2)-algebraMap ℂ L k.dl*t-2*a = _ <;> simp only [n,y,axisIndex,freeIndex,Bool.false_eq_true,ite_false,ite_true] <;> ring
  have h1 : p 1 = if mirror then y else n := by cases mirror <;> rfl
  have hn' : n ≠ 0 := fun e => positionImage_ne_zero I (axisIndex mirror) (congrArg Subtype.val e)
  apply exceptional_curve_equation t n y ht' hn' hy k₀ k.dl k.hF hk hh N A rfl θ hθ mirror
  calc
    ((θ A:F):L)*(2*(n+y-(A:L))-algebraMap ℂ L k.dl*t) = τ*(θ A:L) := (congrArg (fun z : L => (θ A:L)*z) hτ.symm).trans (mul_comm ..)
    _ = acc := hfinal
    _ = _ := congrArg (fun j : L => algebraMap ℂ L k.hF-a^2-2*algebraMap ℂ L k.dl*t*j) h1

end
end QS.ThreefoldFibreProof
