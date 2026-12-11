module

public import QS.Lib.SpecializedRowWeights
public import QS.Lib.PolynomialLeadingComponent
public import QS.Lib.DualNumberDerivative
public import QS.Lib.TermTableComponent
public import QS.Data.VelocityFieldWords
import Mathlib.Tactic.FinCases

/-! Evaluation of the velocity tops of the first nine rows over any rational algebra. -/

public section
namespace QS.TStar.Grading
open MvPolynomial Finsupp

abbrev velocityLetter := rowLetterWeight 0
abbrev velocityBound := HasWeightBound (R := ℚ) velocityLetter (allowedDepths 0)

@[expose] noncomputable def velocityLayerValue {A : Type*} [CommRing A] [Algebra ℚ A]
    (v : Fin 24 → A) (n : ℤ) (p : Universal) : A := aeval v (weightedHomogeneousComponent velocityLetter n p)

@[expose] def velocityTableValue {A : Type*} [CommRing A] [Algebra ℚ A]
    (v : Fin 24 → A) (n : ℕ) (T : TermTable) : A :=
  algebraMap ℚ A T.scale * ((T.wordsOfWeight velocityWeight n).map fun t =>
    (t.1 : A) * ((factors t.2).map v).prod).sum

private theorem words_velocity_cast (n : ℕ) (T : TermTable) :
    T.wordsOfWeight velocityLetter (n : ℤ) = T.wordsOfWeight velocityWeight n := by
  unfold TermTable.wordsOfWeight
  apply List.filter_congr
  intro t _
  have e : ((factors t.2).map velocityLetter).sum = (((factors t.2).map velocityWeight).sum : ℕ) := by
    rw [Nat.cast_list_sum, List.map_map]; rfl
  apply Bool.eq_iff_iff.mpr
  simp only [beq_iff_eq, e, Nat.cast_inj]

theorem velocityLayerValue_table {A : Type*} [CommRing A] [Algebra ℚ A]
    (v : Fin 24 → A) (n : ℕ) (T : TermTable) :
    velocityLayerValue v n (T.eval letter) = velocityTableValue v n T := by
  unfold velocityLayerValue velocityTableValue
  rw [TermTable.component_eval T velocityLetter velocityLetter letter
    (fun j => isWeightedHomogeneous_X ℚ velocityLetter j), words_velocity_cast]
  simp [map_list_sum, map_list_prod, List.map_map, Function.comp_def, letter]

private noncomputable abbrev vField (i : Fin 24) := universalD (letter i)

@[expose] def velocitySlope {A : Type*} [CommRing A] [Algebra ℚ A] (v : Fin 24 → A) (i : Fin 24) : A :=
  if h : i.val < 7 then velocityTableValue v (velocityWeight i+1) (fieldTable (fieldCoord ⟨i,h⟩))
  else if h' : i.val < 10 then
    -(v i)^2 * velocityTableValue v 1 (fieldTable (position ⟨i.val-7, by omega⟩))
  else 0

private theorem fieldBound (i : Fin 24) : velocityBound (velocityLetter i+1) (vField i) :=
  universalD_weightBound 0 _ _ (HasWeightBound.X _ _ _)

private theorem le_of_bound {n : ℤ} {p : Universal} (hp : velocityBound n p) :
    ∀ m ∈ p.support, weight velocityLetter m ≤ n := fun m hm => sub_nonneg.mp (hp m hm).1

private theorem velocityLayerValue_field {A : Type*} [CommRing A] [Algebra ℚ A]
    (v : Fin 24 → A) (i : Fin 24) : velocityLayerValue v (velocityLetter i+1) (vField i) = velocitySlope v i := by
  rw [show vField i =
    (if h : i.val < 7 then universalField (fieldCoord ⟨i,h⟩)
     else if h' : i.val < 10 then -(letter i)^2 * universalField (position ⟨i.val-7, by omega⟩)
     else 0) from mkDerivation_X _ _ _, velocitySlope]
  split_ifs with h h'
  · exact_mod_cast velocityLayerValue_table v (velocityWeight i+1) (fieldTable (fieldCoord ⟨i,h⟩))
  · let j : Fin 3 := ⟨i.val-7, by omega⟩
    have hall (a : Fin 3) : velocityBound 1 (universalField (position a)) := by
      fin_cases a
      · exact universalField_weightBound 0 0
      · exact universalField_weightBound 1 0
      · exact universalField_weightBound 2 0
    have hi : velocityLetter i = 0 := by
      fin_cases i <;> first | rfl | exact (h (by decide)).elim | exact (of_decide_eq_false rfl h').elim
    have hh := ((isWeightedHomogeneous_X ℚ velocityLetter i).pow 2).neg
    have hx := ((HasWeightBound.X (R := ℚ) velocityLetter (allowedDepths 0) i).pow 2).neg
    rw [hi] at hh hx
    rw [hi, ← velocityLayerValue_table]
    unfold velocityLayerValue
    rw [show (0 : ℤ)+1 = 2 • (0 : ℤ)+1 by decide, component_mul_at_bound _ _ _ _ _ (le_of_bound hx)
      (le_of_bound (hall j)), hh.weightedHomogeneousComponent_same, map_mul, map_neg, map_pow, aeval_X]
    rfl
  · simp [velocityLayerValue]

@[expose] def velocityJet {A : Type*} [CommRing A] [Algebra ℚ A] (v : Fin 24 → A) (i : Fin 24) : DualNumber A :=
  tangentPair (v i) (velocitySlope v i)

theorem velocityLayerValue_D {A : Type*} [CommRing A] [Algebra ℚ A]
    (v : Fin 24 → A) {p : Universal} {n : ℤ} (hp : velocityBound n p) :
    velocityLayerValue v (n+1) (universalD p) = (velocityLayerValue (velocityJet v) n p).snd := by
  have e : universalD = mkDerivation ℚ vField := by
    apply MvPolynomial.derivation_ext
    intro i
    rw [mkDerivation_X]
  unfold velocityLayerValue
  rw [e, component_mkDerivation_at_bound _ _ _ (fun i => le_of_bound (fieldBound i)) _ _ (le_of_bound hp)]
  let F := fun i => weightedHomogeneousComponent velocityLetter (velocityLetter i+1) (vField i)
  have he : (fun i => tangentPair (v i) (aeval v (F i))) = velocityJet v := by
    funext i
    rw [velocityJet, ← velocityLayerValue_field]
    rfl
  have hj := aeval_derivation_jet v F (weightedHomogeneousComponent velocityLetter n p)
  rw [he] at hj
  exact (congrArg TrivSqZeroExt.snd hj).symm

end QS.TStar.Grading
