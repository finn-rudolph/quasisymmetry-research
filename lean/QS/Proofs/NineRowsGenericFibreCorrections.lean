module

public import QS.Proofs.NineRowsGenericFibreC2
public import QS.Lib.NineRowsGenericFibreDirections
import QS.Proofs.NZeroC2Corrections135Accept
import QS.Proofs.NZeroC2Corrections123Accept
import QS.Proofs.CertSumSound
import QS.Lib.CertTable
import Mathlib.Tactic.FinCases

/-! Five corrected rows in each of the two special fibres, with the
integer factors of the primitive polynomials kept in the equalities. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert
noncomputable section

def liftHead (l : Fin 5) : ℤ := ![8,40,80,32,16] l

def liftWeight (i : Fin 9) : ℤ := ![8,4,4,2,1,1,2,1,1] i

def atGZero (p : CPoly) : CPoly := p.filter fun t => t.2 < 256^4

def correctionPairs (d : Direction) (l : Fin 5) : List (CPoly × CPoly) :=
  (d.fullAt (9+l.val),[(liftHead l,256^4)]) ::
    ((liftTerms l).map fun t => (d.fullAt t.2,shiftP (-(liftWeight t.2)) 0 (atGZero t.1)))

private theorem correction_checks (d : Direction) (l : Fin 5) : checkSum (correctionPairs d l) = true := by
  obtain ⟨a,b,c,e,f⟩ := NZeroC2Corrections135Accept.proof
  obtain ⟨a',b',c',e',f'⟩ := NZeroC2Corrections123Accept.proof
  cases d <;> fin_cases l
  exacts [a,b,c,e,f,a',b',c',e',f']

theorem state_correction_sum {A : Type} [CommRing A] (d : Direction) (l : Fin 5) (x : ℕ → A) :
    Cert.eval x (d.fullAt (9+l.val)) * ((liftHead l : A)*x 4) +
      ((liftTerms l).map fun t => Cert.eval x (d.fullAt t.2) * ((-(liftWeight t.2 : A))*Cert.eval x (atGZero t.1))).sum = 0 := by
  have h := CertSumSound.proof _ (correction_checks d l) A x
  simpa only [correctionPairs,List.map_cons,List.sum_cons,List.map_map,Function.comp_def,
    eval_cons,eval_nil,add_zero,mono_unit,eval_shiftP x _ 0 _ (fun t _ i => by simp [digit_zero_left,digit_lt]),
    mono_zero,mul_one,Int.cast_neg] using h

theorem corrected_times_h {A : Type} [CommRing A] [Algebra ℚ A] (d : Direction) (l : Fin 5) (x : ℕ → A)
    (hrows : ∀ i : Fin 9, Cert.eval x (d.fullAt i) = 0) : x 4 * Cert.eval x (d.fullAt (9+l.val)) = 0 := by
  have hs := state_correction_sum d l x
  simp only [hrows,zero_mul,List.map_const',List.sum_replicate,nsmul_zero,add_zero] at hs
  have hunit : IsUnit (liftHead l : A) := by
    have hz : (liftHead l : ℚ) ≠ 0 := by fin_cases l <;> decide
    simpa only [map_intCast] using (isUnit_iff_ne_zero.mpr hz).map (algebraMap ℚ A)
  apply hunit.mul_right_eq_zero.mp
  rwa [mul_left_comm,mul_comm (Cert.eval x _)] at hs

end
end QS.NineRowsGenericFibreProof
