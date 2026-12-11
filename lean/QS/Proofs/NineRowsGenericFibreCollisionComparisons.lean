module

public import QS.Proofs.NineRowsGenericFibreCoefficientsK135
public import QS.Proofs.NineRowsGenericFibreCoefficientsG135
public import QS.Proofs.NineRowsGenericFibreCoefficientsG123
public import QS.Proofs.NineRowsGenericFibreDividedK135
public import QS.Proofs.NineRowsGenericFibreDividedG135
public import QS.Proofs.NineRowsGenericFibreDividedG123
import Mathlib.Tactic.FinCases

public section
namespace QS.NineRowsGenericFibreProof
noncomputable section

def usesCollisionRow (c : CollisionCase) (i : Fin 9) : Prop :=
  i ∈ ([0,1,2,3,6] : List (Fin 9)) ∨ (c≠.k135 ∧ i ∈ ([4,7] : List (Fin 9)))

theorem collision_comparisons (c : CollisionCase) (i : Fin 9) (hi : usesCollisionRow c i) :
    rowCoefficientCheck c i=true ∧ quadraticCheck c i=true := by
  cases c <;> fin_cases i <;> first | (exfalso; exact (by decide) hi) | constructor <;> first
    | exact coefficients_k135_0
    | exact divided_k135_0
    | exact coefficients_k135_1
    | exact divided_k135_1
    | exact coefficients_k135_2
    | exact divided_k135_2
    | exact coefficients_k135_3
    | exact divided_k135_3
    | exact coefficients_k135_6
    | exact divided_k135_6
    | exact coefficients_g135_0
    | exact divided_g135_0
    | exact coefficients_g135_1
    | exact divided_g135_1
    | exact coefficients_g135_2
    | exact divided_g135_2
    | exact coefficients_g135_3
    | exact divided_g135_3
    | exact coefficients_g135_4
    | exact divided_g135_4
    | exact coefficients_g135_6
    | exact divided_g135_6
    | exact coefficients_g135_7
    | exact divided_g135_7
    | exact coefficients_g123_0
    | exact divided_g123_0
    | exact coefficients_g123_1
    | exact divided_g123_1
    | exact coefficients_g123_2
    | exact divided_g123_2
    | exact coefficients_g123_3
    | exact divided_g123_3
    | exact coefficients_g123_4
    | exact divided_g123_4
    | exact coefficients_g123_6
    | exact divided_g123_6
    | exact coefficients_g123_7
    | exact divided_g123_7

end
end QS.NineRowsGenericFibreProof
