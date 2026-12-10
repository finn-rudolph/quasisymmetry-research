module

public import QS.Lib.LaurentRowWeights
public import QS.Lib.PolynomialLeadingComponent
public import QS.Lib.DualNumberDerivative
public import QS.Lib.TermTableComponent
import Mathlib.Tactic.FinCases

/-! Evaluate a nominal row layer before expanding its derivatives. -/

public section
namespace QS.TStar.Grading
open MvPolynomial Finsupp

abbrev rowWeight := rowLetterWeight 1
abbrev stateBound := HasWeightBound (R := ℚ) rowWeight (allowedDepths 1)

theorem le_of_stateBound {n : ℤ} {p : Universal} (h : stateBound n p) :
    ∀ m ∈ p.support, weight rowWeight m ≤ n :=
  fun m hm => sub_nonneg.mp (h m hm).1

@[expose] noncomputable def rowLayerValue {A : Type*} [CommRing A] [Algebra ℚ A]
    (v : Fin 24 → A) (n : ℤ) (p : Universal) : A :=
  aeval v (weightedHomogeneousComponent rowWeight n p)

@[expose] def tableLayerValue {A : Type*} [CommRing A] [Algebra ℚ A]
    (v : Fin 24 → A) (n : ℤ) (T : TermTable) : A :=
  algebraMap ℚ A T.scale * ((T.wordsOfWeight rowWeight n).map fun t =>
    (t.1 : A) * ((factors t.2).map v).prod).sum

@[expose] def chunkLayerValue {A : Type*} [CommRing A] [Algebra ℚ A]
    (v : Fin 24 → A) (n : ℤ) (l : List (ℤ × ℕ)) : A :=
  ((l.filter fun t => ((factors t.2).map rowWeight).sum == n).map fun t =>
    (t.1 : A) * ((factors t.2).map v).prod).sum

theorem tableLayerValue_chunks {A : Type*} [CommRing A] [Algebra ℚ A]
    (v : Fin 24 → A) (n : ℤ) (T : TermTable) :
    tableLayerValue v n T = algebraMap ℚ A T.scale * (T.chunks.map (chunkLayerValue v n)).sum := by
  simp [tableLayerValue, TermTable.wordsOfWeight, List.filter_flatten, List.map_flatten, List.sum_flatten,
    List.map_map, Function.comp_def, chunkLayerValue]
  rfl

theorem rowLayerValue_table {A : Type*} [CommRing A] [Algebra ℚ A]
    (v : Fin 24 → A) (n : ℤ) (T : TermTable) :
    rowLayerValue v n (T.eval letter) = tableLayerValue v n T := by
  unfold rowLayerValue tableLayerValue
  rw [TermTable.component_eval T rowWeight rowWeight letter (fun j => isWeightedHomogeneous_X ℚ rowWeight j)]
  simp [AlgHom.commutes, map_list_sum, map_list_prod, List.map_map, Function.comp_def, letter]

theorem rowLayerValue_mul {A : Type*} [CommRing A] [Algebra ℚ A]
    (v : Fin 24 → A) {p q : Universal} {n k : ℤ} (hp : stateBound n p) (hq : stateBound k q) :
    rowLayerValue v (n+k) (p*q) = rowLayerValue v n p * rowLayerValue v k q := by
  simp only [rowLayerValue, component_mul_at_bound _ _ _ _ _ (le_of_stateBound hp) (le_of_stateBound hq), map_mul]

noncomputable abbrev rawLetterField (i : Fin 24) : Universal := universalD (letter i)

theorem rawLetterField_eq (i : Fin 24) : rawLetterField i =
    (if h : i.val < 7 then universalField (fieldCoord ⟨i,h⟩)
     else if h' : i.val < 10 then -(letter i)^2 * universalField (position ⟨i.val-7, by omega⟩)
     else 0) := mkDerivation_X _ _ _

theorem rawLetterField_bound (i : Fin 24) : stateBound (rowWeight i + 1) (rawLetterField i) :=
  universalD_weightBound 1 _ _ (HasWeightBound.X _ _ _)

@[expose] def letterFieldValue {A : Type*} [CommRing A] [Algebra ℚ A] (v : Fin 24 → A) (i : Fin 24) : A :=
  if h : i.val < 7 then tableLayerValue v (rowWeight i+1) (fieldTable (fieldCoord ⟨i,h⟩))
  else if h' : i.val < 10 then
    -(v i)^2 * tableLayerValue v 2 (fieldTable (position ⟨i.val-7, by omega⟩))
  else 0

theorem rowLayerValue_letterField {A : Type*} [CommRing A] [Algebra ℚ A] (v : Fin 24 → A) (i : Fin 24) :
    rowLayerValue v (rowWeight i+1) (rawLetterField i) = letterFieldValue v i := by
  rw [rawLetterField_eq, letterFieldValue]
  split_ifs with h h'
  · exact rowLayerValue_table _ _ _
  · let j : Fin 3 := ⟨i.val-7, by omega⟩
    have hall (a : Fin 3) : stateBound 2 (universalField (position a)) := by
      fin_cases a <;> first | exact universalField_weightBound 0 1 | exact universalField_weightBound 1 1 | exact universalField_weightBound 2 1
    have hf := hall j
    have hi : rowWeight i = -1 := by
      fin_cases i <;> first | rfl | exact (h (by decide)).elim | exact (of_decide_eq_false rfl h').elim
    have hx := (HasWeightBound.X (R := ℚ) rowWeight (allowedDepths 1) i).pow 2
    rw [hi] at hx
    rw [hi, show (-1 : ℤ)+1 = 2 • (-1 : ℤ)+2 by decide, rowLayerValue_mul v hx.neg hf, ← rowLayerValue_table]
    congr 1
    have hh := (isWeightedHomogeneous_X ℚ rowWeight i).pow 2
    rw [hi] at hh
    simp only [rowLayerValue, letter, hh.neg.weightedHomogeneousComponent_same,
      hh.weightedHomogeneousComponent_same, map_pow, map_neg, aeval_X]
  · simp [rowLayerValue]

@[expose] def fieldJet {A : Type*} [CommRing A] [Algebra ℚ A] (v : Fin 24 → A) (i : Fin 24) : DualNumber A :=
  tangentPair (v i) (letterFieldValue v i)

theorem rowLayerValue_D {A : Type*} [CommRing A] [Algebra ℚ A]
    (v : Fin 24 → A) {p : Universal} {n : ℤ} (hp : stateBound n p) :
    rowLayerValue v (n+1) (universalD p) = (rowLayerValue (fieldJet v) n p).snd := by
  have e : universalD = mkDerivation ℚ rawLetterField := by
    apply MvPolynomial.derivation_ext
    intro i
    rw [mkDerivation_X]
  unfold rowLayerValue
  rw [e, component_mkDerivation_at_bound _ _ _ (fun i => le_of_stateBound (rawLetterField_bound i)) _ _ (le_of_stateBound hp)]
  let F := fun i => weightedHomogeneousComponent rowWeight (rowWeight i+1) (rawLetterField i)
  have he : (fun i => tangentPair (v i) (aeval v (F i))) = fieldJet v := by
    funext i
    rw [fieldJet, ← rowLayerValue_letterField]
    rfl
  have hj := aeval_derivation_jet v F (weightedHomogeneousComponent rowWeight n p)
  rw [he] at hj
  exact (congrArg TrivSqZeroExt.snd hj).symm

end QS.TStar.Grading
