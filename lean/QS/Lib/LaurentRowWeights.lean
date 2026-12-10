module

public import QS.Lib.RowWeightBounds
import QS.Lib.UniversalRowSpecialization
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Tactic.FinCases

/-! Cancellation of opposite position exponents preserves each of the three row weights. -/

public section
namespace QS.TStar.Grading
open Finsupp MvPolynomial

private noncomputable def normalExponent (m : Mon) : Mon :=
  Finsupp.equivFunOnFinite.symm fun i : Fin 24 =>
    if h : i.val < 3 then m i - m ⟨i.val + 7, by omega⟩
    else if h' : 7 ≤ i.val ∧ i.val < 10 then m i - m ⟨i.val-7, by omega⟩ else m i

private theorem sum_letters (f : Fin 24 → ℤ) :
    (∑ i, f i) =
      (∑ j : Fin 3, (f ((j.castAdd 4).castAdd 17) + f (Fin.natAdd 7 (j.castAdd 14)))) +
      (∑ j : Fin 4, f ((Fin.natAdd 3 j).castAdd 17)) +
      ∑ j : Fin 14, f (Fin.natAdd 7 (Fin.natAdd 3 j)) := by
  rw [Fin.sum_univ_add (a := 7) (b := 17), Fin.sum_univ_add (a := 3) (b := 4),
    Fin.sum_univ_add (a := 3) (b := 14), Finset.sum_add_distrib]
  ac_rfl

private theorem cancel_weights (x y : ℕ) (a : ℤ) :
    (x-y) • a + (y-x) • (-a) = x • a + y • (-a) := by
  simp only [nsmul_eq_mul, mul_neg, ← sub_eq_add_neg, ← sub_mul]
  congr 1
  omega

private theorem normalExponent_weight (mode : Fin 3) (m : Mon) :
    (normalExponent m).weight (rowLetterWeight mode) = m.weight (rowLetterWeight mode) := by
  rw [weight_eq_sum, weight_eq_sum, sum_letters, sum_letters (fun i => m i • rowLetterWeight mode i)]
  congr 1
  congr 1
  apply Finset.sum_congr rfl
  intro j _
  fin_cases j <;> fin_cases mode
  all_goals first
    | exact cancel_weights _ _ 1
    | change _ • (0 : ℤ) + _ • (0 : ℤ) = _ • (0 : ℤ) + _ • (0 : ℤ); simp

theorem laurentNormal_weightBound (mode : Fin 3) (p : Universal) (n : ℤ)
    (h : HasWeightBound (rowLetterWeight mode) (allowedDepths mode) n p) :
    HasWeightBound (rowLetterWeight mode) (allowedDepths mode) n (laurentNormal p) := by
  apply HasWeightBound.sum
  intro m hm
  apply HasWeightBound.monomial
  change n - (normalExponent m).weight (rowLetterWeight mode) ∈ _
  rw [normalExponent_weight]
  exact h m hm

/-- Extracting a weighted layer before or after cancellation gives the same value on the torus. -/
theorem aeval_component_normal {A : Type*} [CommRing A] [Algebra ℚ A] (v : Fin 24 → A)
    (hv : ∀ j : Fin 3, v ((j.castAdd 4).castAdd 17) * v (Fin.natAdd 7 (j.castAdd 14)) = 1)
    (mode : Fin 3) (n : ℤ) (p : Universal) :
    aeval v (weightedHomogeneousComponent (rowLetterWeight mode) n (laurentNormal p)) =
      aeval v (weightedHomogeneousComponent (rowLetterWeight mode) n p) := by
  classical
  conv_rhs => rw [p.as_sum]
  simp only [laurentNormal, map_sum]
  apply Finset.sum_congr rfl
  intro m hm
  change aeval v (weightedHomogeneousComponent _ _ (monomial (normalExponent m) _)) = _
  have hform (a : Mon) : (monomial a (p.coeff m)).IsWeightedHomogeneous (rowLetterWeight mode)
      (weight (rowLetterWeight mode) a) := isWeightedHomogeneous_monomial _ _ _ rfl
  rw [weightedHomogeneousComponent_of_mem (hform (normalExponent m)),
    weightedHomogeneousComponent_of_mem (hform m), normalExponent_weight]
  split_ifs
  · have h := aeval_laurentNormal v hv (monomial m (p.coeff m))
    simpa [laurentNormal, support_monomial, MvPolynomial.mem_support_iff.mp hm, normalExponent] using h
  · rfl

theorem universalRow_weightBound (i : Fin 24) (mode : Fin 3) :
    HasWeightBound (rowLetterWeight mode) (allowedDepths mode)
      (seedBound mode (seedIndex i) + (i.val % 3 : ℕ)) (universalRow i) :=
  laurentNormal_weightBound _ _ _ (charged_iterate_weightBound _ _ _ _
    (universalSeed_weightBound (seedIndex i) mode) _)

end QS.TStar.Grading
