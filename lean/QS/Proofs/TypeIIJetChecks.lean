module

public import QS.Proofs.TypeIIJetAlgebra
import Mathlib.Tactic.FinCases

public section
namespace QS.TStar.TypeIIJets

theorem linear_check : linearIdentity.zeroCheck 0 := by decide +kernel
theorem quadratic_check : quadraticIdentity.zeroCheck 0 := by decide +kernel
theorem pieces_check (i : Fin 4) : pieceCheck i := by fin_cases i <;> decide +kernel

end QS.TStar.TypeIIJets
