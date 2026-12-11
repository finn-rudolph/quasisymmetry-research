module

public import QS.Proofs.NineRowsGenericFibreC2Inputs
import QS.Proofs.NZeroC2LiftsAccept
import QS.Proofs.CertSumSound
import Mathlib.Tactic.FinCases

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open TStar.Grading Cert Cert.Place Cert.Data.NZeroC2Lifts MvPolynomial
noncomputable section

theorem boundary_value {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (i : Fin 9) :
    boundaryScale i ≠ 0 ∧ aeval ![x 0,x 1,x 2,x 3,x 4] (boundaryForm i) =
      algebraMap ℚ A (boundaryScale i) * Cert.eval x (packedBoundary i) := by
  let t := ordinaryRep x
  rw [eval_boundaryForm]
  apply proportional_value x _ (boundaryChecks i)
  exact t.nine (t.unitAlphabet (ordinaryRep_var x 0) (ordinaryRep_var x 1) (ordinaryRep_var x 2)
    (ordinaryRep_var x 3) (ordinaryRep_var x 4)) i

private theorem lift_check (l : Fin 5) :
    checkSum ((liftTerms l).map fun t => (t.1,packedBoundary t.2)) = true := by
  obtain ⟨h0,h1,h2,h3,h4⟩ := NZeroC2LiftsAccept.proof
  fin_cases l
  · exact h0
  · exact h1
  · exact h2
  · exact h3
  · exact h4

/-- Apply the syzygy coefficients to rows in the common position-unit normalization. -/
def liftNumerator {A : Type} [CommRing A] [Algebra ℚ A] (l : Fin 5) (x : ℕ → A) (f : Fin 9 → A) : A :=
  ((liftTerms l).map fun t => Cert.eval x t.1 * (algebraMap ℚ A (boundaryScale t.2)⁻¹ * f t.2)).sum

theorem liftNumerator_boundary {A : Type} [CommRing A] [Algebra ℚ A] (x : ℕ → A) (l : Fin 5) :
    liftNumerator l x (fun i => aeval ![x 0,x 1,x 2,x 3,x 4] (boundaryForm i)) = 0 := by
  have h := CertSumSound.proof _ (lift_check l) A x
  simp only [List.map_map,Function.comp_def] at h
  unfold liftNumerator
  convert h using 2
  apply List.map_congr_left
  intro t _
  obtain ⟨hn,he⟩ := boundary_value x t.2
  dsimp only
  rw [he,← mul_assoc (algebraMap ℚ A (boundaryScale t.2)⁻¹),← map_mul,inv_mul_cancel₀ hn,map_one,one_mul]

end
end QS.NineRowsGenericFibreProof
