module

public import QS.Lib.ThreefoldFibreLine
import Mathlib.RingTheory.Valuation.Integral
import Mathlib.RingTheory.Algebraic.Integral

/-! Algebraic functions over the position field lie in every valuation
ring over it. At an a-chart pole this makes a a transcendental parameter. -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading
noncomputable section
variable {I : Ideal ChartRing} [I.IsPrime]

theorem algebraic_mem_valuation {B E : Type*} [Field B] [Field E] [Algebra B E]
    (W : ValuationSubring E) (hW : ∀ b : B, algebraMap B E b ∈ W)
    {y : E} (hy : IsAlgebraic B y) : y ∈ W := by
  let f := (algebraMap B E).codRestrict W.toSubring hW
  letI : Algebra B W := f.toAlgebra
  letI : IsScalarTower B W E := IsScalarTower.of_algebraMap_eq (fun _ => rfl)
  have hv : W.valuation.Integers W :=
    ⟨Subtype.val_injective,fun x => (W.valuation_le_one_iff _).mpr x.property,
      fun x h => ⟨⟨x,W.mem_of_valuation_le_one _ h⟩,rfl⟩⟩
  exact W.mem_of_valuation_le_one _ (hv.isIntegral_iff_v_le_one.mp hy.isIntegral.tower_top)

theorem transcendental_at_a_chart (P : InfinityPlace I) (H : P.InAChart) :
    Transcendental (FibreConstants I) (planeVelocity I 0) := by
  intro ha
  let B := positionField I
  have ha' : IsAlgebraic B (planeVelocity I 0) := ha.restrictScalars B
  have ha'' : IsAlgebraic B (velocity I 0) :=
    (ha'.isIntegral.map (IsScalarTower.toAlgHom B (FunctionField I) (Closure I))).isAlgebraic
  obtain ⟨h,x,hh,hx,h0⟩ := H
  let a : P.ring := ⟨velocity I 0,algebraic_mem_valuation P.ring P.base ha''⟩
  have hm : h*a = 1 := Subtype.ext ((hx 0).symm.trans (congrArg Subtype.val h0))
  have hz := congrArg P.residue hm
  rw [map_mul,hh,zero_mul,map_one] at hz
  exact zero_ne_one hz

end
end QS.ThreefoldFibreProof
