module

public import QS.Lib.ThreefoldFibreTrace
import QS.Lib.AdjoinTrdeg
import Mathlib.Algebra.Polynomial.Coeff
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FinCases

/-! The coefficient of u-v in the cleared trace cannot vanish on a
position surface over the (t,cd)-curve. Its middle coefficient as a
polynomial in the free position is a nonzero multiple of δt²cd. -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading IntermediateField Polynomial
open scoped IntermediateField
noncomputable section
variable {I : Ideal ChartRing} [I.IsPrime]

theorem free_position_transcendental
    (hd : Algebra.trdeg ℂ (positionField I) = 2)
    (hp : IsAlgebraic (TimeField I) (positionParam I 1 * positionParam I 2)) :
    Transcendental (ParameterCurve (positionParam I 0)) (positionParam I 1) := by
  intro hc
  let B := positionField I
  let T := TimeField I
  let F := ParameterCurve (positionParam I 0)
  let p := positionParam I
  have h1 : IsAlgebraic T (p 1) := hc.restrictScalars T
  have h2 : IsAlgebraic T (p 2) := by
    have H : p 1*p 2/p 1 ∈ F := F.div_mem (mem_algebraicClosure_iff.mpr hp) (mem_algebraicClosure_iff.mpr h1)
    rw [mul_div_cancel_left₀ _ (position_nonzero 1)] at H
    exact mem_algebraicClosure_iff.mp H
  have hgen : adjoin ℂ (Set.range p) = ⊤ := QS.adjoin_generators_top (positionImage I)
  have H : ⊤ ≤ F.restrictScalars ℂ := by
    rw [← hgen]
    apply adjoin_le_iff.mpr
    rintro _ ⟨i,rfl⟩
    fin_cases i
    · exact F.algebraMap_mem (AdjoinSimple.gen ℂ (p 0))
    · exact mem_algebraicClosure_iff.mpr h1
    · exact mem_algebraicClosure_iff.mpr h2
  letI : Algebra.IsAlgebraic T B := (algebraicClosure.eq_top_iff T B).mp
    ((restrictScalars_eq_top_iff (K := ℂ)).mp (top_unique H))
  have hsum := trdeg_add_eq ℂ T (A := B)
  rw [trdeg_eq_zero (R := T) (A := B),add_zero,hd] at hsum
  have hle := QS.trdeg_adjoin_range_le (K := ℂ) (fun _ : Unit => p 0)
  rw [Set.range_const,Cardinal.mk_unit] at hle
  exact (by norm_num : ¬ (2 : Cardinal) ≤ 1) (hsum ▸ hle)

theorem free_trace_coefficient {F B : Type} [Field F] [CharZero F] [Field B] [CharZero B]
    [Algebra F B] (c d : B) (p t dl lam : F) (ht : t ≠ 0) (hδ : dl ≠ 0) (hp : p ≠ 0)
    (hcd : c*d = algebraMap F B p) (hf : Transcendental F c) :
    (c-d)/2 + c*d*algebraMap F B t*(-2*algebraMap F B dl*algebraMap F B t -
      8*algebraMap F B lam*(c-d)) ≠ 0 := by
  intro eq
  let A := 1/2-8*p*t*lam
  let K := 2*p*t^2*dl
  let q : F[X] := C A*X^2-C K*X-C (A*p)
  have hn : q ≠ 0 := by
    intro h
    have hz := congrArg (fun r : F[X] => r.coeff 1) h
    simp only [q,coeff_sub,coeff_C_mul_X_pow,coeff_C_mul_X,coeff_C,coeff_zero,ite_true,
      show (1:ℕ) ≠ 2 by decide,show (1:ℕ) ≠ 0 by decide,if_false,sub_zero,zero_sub,neg_eq_zero] at hz
    exact (mul_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num) hp) (pow_ne_zero _ ht)) hδ) hz
  refine hf ⟨q,hn,?_⟩
  simp only [q,A,K,map_sub,map_add,map_mul,map_ofNat,map_one,map_div₀,map_pow,aeval_C,aeval_X]
  rw [← hcd]
  linear_combination c*eq

end
end QS.ThreefoldFibreProof
