module

public import QS.Defs.TStarTerms
public import Mathlib.RingTheory.MvPolynomial.WeightedHomogeneous

/-! Extract a homogeneous component by selecting the words of that weight in a sparse table. -/

public section
namespace QS.TStar.TermTable
open MvPolynomial

private theorem word_homogeneous {σ R G : Type*} [CommRing R] [AddCommMonoid G] (w : σ → G) (g : Fin 24 → G)
    (v : Fin 24 → MvPolynomial σ R) (hv : ∀ i, (v i).IsWeightedHomogeneous w (g i))
    (l : List (Fin 24)) :
    (l.map v).prod.IsWeightedHomogeneous w (l.map g).sum := by
  induction l with
  | nil => exact isWeightedHomogeneous_one _ _
  | cons i l ih => exact (hv i).mul ih

/-- Word indices are retained so the extracted component can be evaluated in another ring. -/
@[expose] def wordsOfWeight {G : Type*} [AddCommMonoid G] [DecidableEq G] (T : TermTable) (g : Fin 24 → G) (n : G) : List (ℤ × ℕ) :=
  T.chunks.flatten.filter fun t => ((factors t.2).map g).sum == n

theorem component_eval {σ R G : Type*} [CommRing R] [Algebra ℚ R] [AddCommMonoid G] [DecidableEq G] (T : TermTable)
    (w : σ → G) (g : Fin 24 → G) (v : Fin 24 → MvPolynomial σ R)
    (hv : ∀ i, (v i).IsWeightedHomogeneous w (g i)) (n : G) :
    weightedHomogeneousComponent w n (T.eval v) =
      algebraMap ℚ _ T.scale * ((T.wordsOfWeight g n).map fun t =>
        (t.1 : MvPolynomial σ R) * ((factors t.2).map v).prod).sum := by
  let term := fun t : ℤ × ℕ => (t.1 : MvPolynomial σ R) * ((factors t.2).map v).prod
  have h (t : ℤ × ℕ) : (term t).IsWeightedHomogeneous w (((factors t.2).map g).sum) := by
    simpa [term] using (word_homogeneous w g v hv (factors t.2)).C_mul (t.1 : R)
  have he (l : List (ℤ × ℕ)) : weightedHomogeneousComponent w n (l.map term).sum =
      ((l.filter (fun t => ((factors t.2).map g).sum == n)).map term).sum := by
    induction l with
    | nil => simp
    | cons t l ih =>
      rw [List.map_cons, List.sum_cons, map_add, ih]
      by_cases ht : n = ((factors t.2).map g).sum
      · subst n
        simp [(h t).weightedHomogeneousComponent_same]
      · simp [Ne.symm ht, (h t).weightedHomogeneousComponent_ne _ ht]
  have hn : T.numerator v = (T.chunks.flatten.map term).sum := by
    simp [TermTable.numerator, List.map_flatten, List.sum_flatten, List.map_map, Function.comp_def, term]
  rw [TermTable.eval, MvPolynomial.algebraMap_apply, weightedHomogeneousComponent_C_mul, hn, he]
  rfl

end QS.TStar.TermTable
