module

public import QS.Lib.CollisionBandSemantics
import Mathlib.Tactic.FinCases

@[expose] public section
namespace QS.TStar.Grading.CollisionHorner
open RowProgram

def upperCoefficient (b : Fin 4) (j : Fin 6) : RowProgram :=
  .table (UpperSeed.coefficients b j) (seedBound 0 (Fin.natAdd 4 b)-basisBound 0 j)
    (seedBound 1 (Fin.natAdd 4 b)-basisBound 1 j)

noncomputable def upperBandTest (b : Fin 4) (basisForms : Fin 6 → Form) (f : Form) : Bool :=
  let o := quickOps.jet
  let ps := (List.finRange 6).map fun j => o.mul
    ((upperCoefficient b j).trimEvaluate o genericX genericZ genericH) (basisForms j).bands.coeffs
  pairTest (o.sum ps) f.bands.coeffs

private theorem upper_evaluation {A : Type} [CommRing A] [Algebra ℚ A] (b : Fin 4) (x : Fin 24 → A) (z h : A) :
    (seed (Fin.natAdd 4 b)).ringEval x z h = ((List.finRange 6).map (fun j =>
      (upperCoefficient b j).ringEval x z h*(basis j).ringEval x z h)).sum := by
  have eq : seed (Fin.natAdd 4 b) = ((List.finRange 6).map (upperTerm b)).foldr RowProgram.add
      (.zero (seedBound 0 (Fin.natAdd 4 b)) (seedBound 1 (Fin.natAdd 4 b))) := by
    fin_cases b <;> rfl
  rw [eq]
  generalize List.finRange 6 = l
  induction l with
  | nil => rfl
  | cons j l ih =>
    exact congrArg (fun a => (upperCoefficient b j).ringEval x z h*(basis j).ringEval x z h + a) ih

theorem models_upper (b : Fin 4) (fs : Fin 6 → Form)
    (mf : ∀ j,Models (basis j) (fs j)) (cf : ∀ j,coverage (fs j)=true)
    {f : Form} (hf : coverage f=true) (test : upperBandTest b fs f=true) :
    Models (seed (Fin.natAdd 4 b)) f := by
  intro A _ _ x z h he h0
  let R := genericRep x z h he h0
  obtain ⟨hX,hZ,hH⟩ := generic_inputs x z h he h0
  have hr (j : Fin 6) : R.rel (fs j).bands.coeffs ((basis j).ringEval x z h) := by
    rw [← mf j x z h he h0,coverage_value (cf j) x z h he h0]
    exact (fs j).bands.represented (Bool.and_eq_true_iff.mp (cf j)).1 x z h he h0
  have hm (j : Fin 6) (_ : j ∈ List.finRange 6) :=
    R.mul (trimEvaluate_rep (upperCoefficient b j) R hX hZ hH h0) (hr j)
  have check := pairTest_sound x z h he h0 (R.sum (List.finRange 6) _ _ hm)
    (f.bands.represented (Bool.and_eq_true_iff.mp hf).1 x z h he h0) test
  rw [coverage_value hf x z h he h0,← check,upper_evaluation]

end QS.TStar.Grading.CollisionHorner
