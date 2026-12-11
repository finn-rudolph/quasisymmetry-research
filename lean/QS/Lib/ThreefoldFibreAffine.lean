module

public import QS.Lib.ThreefoldFibreSurface
import QS.Lib.DerivationTrdeg
import QS.Proofs.SurfaceParameters
import QS.Proofs.PlaceInduced
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

/-! The two independent position functions t and cd fix the possible
velocity lines. If cd is algebraic over t, a quadratic relation for the
velocities suffices: the degree-two coefficient vanishes at an a-chart pole. -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading
noncomputable section
variable {I : Ideal ChartRing} [I.IsPrime]

@[expose] def affineSpace {B E : Type} [Field B] [Field E] [Algebra B E]
    (L : IntermediateField B E) (a : E) : Submodule B E where
  carrier := {y | ∃ m s : L, y = (m : E)*a+s}
  zero_mem' := ⟨0,0,by change 0 = 0*a+0; ring⟩
  add_mem' := by
    rintro x y ⟨m,s,rfl⟩ ⟨n,t,rfl⟩
    exact ⟨m+n,s+t,by change _ = ((m:E)+n)*a+((s:E)+t); ring⟩
  smul_mem' := by
    rintro c x ⟨m,s,rfl⟩
    refine ⟨algebraMap B L c*m,algebraMap B L c*s,?_⟩
    rw [Algebra.smul_def]
    change algebraMap B E c*((m:E)*a+s) = (algebraMap B E c*m)*a+algebraMap B E c*s
    ring

theorem independent_affine_velocities (k : Constants ℂ) (hs : IsDStable k I)
    (ht : ¬ ConstMod I (coord .t)) (hb : Algebra.trdeg ℂ (positionField I) = 2)
    (hp : Transcendental (TimeField I) (positionParam I 1*positionParam I 2))
    (hsum : IsAlgebraic (positionField I) (planeVelocity I 1+planeVelocity I 2-
      (InfinityPlace.slope k I : FunctionField I)*planeVelocity I 0)) :
    ∃ U V u₀ v₀ : FibreConstants I,
      planeVelocity I 1 = (U : FunctionField I)*planeVelocity I 0 + u₀ ∧
      planeVelocity I 2 = (V : FunctionField I)*planeVelocity I 0 + v₀ := by
  let B := positionField I
  let E := FunctionField I
  let L := FibreConstants I
  let a := planeVelocity I 0
  let w := planeVelocity I
  let p := positionParam I
  let M := affineSpace L a
  have base (b : B) : (b : E) ∈ M :=
    ⟨0,algebraMap B L b,by change (b : E) = 0*a+b; ring⟩
  have sm (b : B) {z : E} (hz : z ∈ M) : (b : E)*z ∈ M := M.smul_mem b hz
  have ha : a ∈ M := ⟨1,0,by change a = 1*a+0; ring⟩
  let s₀ : L := ⟨_,mem_algebraicClosure_iff.mpr hsum⟩
  have hS : w 1+w 2 ∈ M := ⟨algebraMap B L (InfinityPlace.slope k I),s₀,by
    change w 1+w 2 = (InfinityPlace.slope k I : E)*a + (w 1+w 2 - (InfinityPlace.slope k I : E)*a); ring⟩
  letI : CharZero B := Algebra.charZero_of_charZero ℂ _
  obtain ⟨δ,hδ,_⟩ := QS.PlaceInduced.proof k I inferInstance hs E
  obtain ⟨eq0,eq1,eq2,eqp⟩ := position_equations k δ (fun f => by simpa [E,toExt] using hδ f)
  let τ₀ := timeOffset k I
  let σ := positionOffset k I
  have dT : δ (p 0 : E) ∈ M := by
    rw [eq0]
    apply sm (p 0)
    exact M.sub_mem (base τ₀) (by rw [two_mul]; exact M.add_mem ha ha)
  have dP : δ ((p 1*p 2 : B) : E) ∈ M := by
    change δ (positionImage I 1*positionImage I 2) ∈ M
    rw [eqp]
    exact sm (p 1*p 2) hS
  have hi := independent_pair_of_transcendental (p 1*p 2) (p 0) (time_transcendental ht) hp
  have hbase := hi.isTranscendenceBasis_of_trdeg_le_of_finite (by rw [hb,Cardinal.mk_fin]; norm_num)
  have gen (x : B) : δ (x : E) ∈ M := by
    apply Submodule.span_le.mpr _ (QS.derivation_mem_span_of_transcendenceBasis _ hbase (δ.compAlgebraMap B) x)
    rintro _ ⟨i,rfl⟩
    fin_cases i
    · exact dP
    · exact dT
  have ne (i : Fin 3) : (p i : E) ≠ 0 := positionImage_ne_zero I i
  have hu : w 1 ∈ M := by
    have H := M.sub_mem (sm (p 1)⁻¹ (gen (p 1))) (base σ)
    change (p 1 : E)⁻¹*δ (p 1 : E) - (σ : E) ∈ M at H
    rw [eq1,← mul_assoc,inv_mul_cancel₀ (ne 1),one_mul,add_sub_cancel_right] at H
    exact H
  have hv : w 2 ∈ M := by
    have H := M.add_mem (sm (p 2)⁻¹ (gen (p 2))) (base σ)
    change (p 2 : E)⁻¹*δ (p 2 : E) + (σ : E) ∈ M at H
    rw [eq2,← mul_assoc,inv_mul_cancel₀ (ne 2),one_mul,sub_add_cancel] at H
    exact H
  obtain ⟨U,u₀,eu⟩ := hu
  obtain ⟨V,v₀,ev⟩ := hv
  exact ⟨U,V,u₀,v₀,eu,ev⟩

end
end QS.ThreefoldFibreProof
