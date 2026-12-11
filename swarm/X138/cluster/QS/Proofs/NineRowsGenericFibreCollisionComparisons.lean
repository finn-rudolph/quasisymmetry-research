module

public import QS.Proofs.NineRowsGenericFibreCoefficientsK135
public import QS.Proofs.NineRowsGenericFibreCoefficientsG135
public import QS.Proofs.NineRowsGenericFibreCoefficientsG123
public import QS.Proofs.NineRowsGenericFibreDividedK135
public import QS.Proofs.NineRowsGenericFibreDividedG135
public import QS.Proofs.NineRowsGenericFibreDividedG123
public import QS.Proofs.NineRowsGenericFibreFiniteLift
import Mathlib.Tactic.FinCases

public section
namespace QS.NineRowsGenericFibreProof
noncomputable section

def usesCollisionRow (c : CollisionCase) (i : Fin 9) : Prop :=
  i ∈ ([0,1,2,3,6] : List (Fin 9)) ∨ (c≠.k135 ∧ i ∈ ([4,7] : List (Fin 9)))

theorem collision_comparisons (c : CollisionCase) (i : Fin 9) (hi : usesCollisionRow c i) :
    rowCoefficientCheck c i=true ∧ quadraticCheck c i=true := by
  cases c <;> fin_cases i
  · exact ⟨coefficients_k135_0,divided_k135_0⟩
  · exact ⟨coefficients_k135_1,divided_k135_1⟩
  · exact ⟨coefficients_k135_2,divided_k135_2⟩
  · exact ⟨coefficients_k135_3,divided_k135_3⟩
  · simp [usesCollisionRow] at hi
  · simp [usesCollisionRow] at hi
  · exact ⟨coefficients_k135_6,divided_k135_6⟩
  · simp [usesCollisionRow] at hi
  · simp [usesCollisionRow] at hi
  · exact ⟨coefficients_g135_0,divided_g135_0⟩
  · exact ⟨coefficients_g135_1,divided_g135_1⟩
  · exact ⟨coefficients_g135_2,divided_g135_2⟩
  · exact ⟨coefficients_g135_3,divided_g135_3⟩
  · exact ⟨coefficients_g135_4,divided_g135_4⟩
  · simp [usesCollisionRow] at hi
  · exact ⟨coefficients_g135_6,divided_g135_6⟩
  · exact ⟨coefficients_g135_7,divided_g135_7⟩
  · simp [usesCollisionRow] at hi
  · exact ⟨coefficients_g123_0,divided_g123_0⟩
  · exact ⟨coefficients_g123_1,divided_g123_1⟩
  · exact ⟨coefficients_g123_2,divided_g123_2⟩
  · exact ⟨coefficients_g123_3,divided_g123_3⟩
  · exact ⟨coefficients_g123_4,divided_g123_4⟩
  · simp [usesCollisionRow] at hi
  · exact ⟨coefficients_g123_6,divided_g123_6⟩
  · exact ⟨coefficients_g123_7,divided_g123_7⟩
  · simp [usesCollisionRow] at hi

theorem collision_rows_from_comparisons (c : CollisionCase) : collisionRowsChecked c := by
  constructor
  · intro j
    apply collision_comparisons
    left
    fin_cases j <;> decide
  · intro j hj
    apply collision_comparisons
    cases c <;> fin_cases j <;> first
      | exact Or.inl (by decide)
      | exact Or.inr ⟨by decide,by decide⟩
      | simp [neededResidual] at hj

end
end QS.NineRowsGenericFibreProof
