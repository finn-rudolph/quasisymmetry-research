module

public import QS.Statements.NineRowsGenericFibre
import QS.Lib.RowWeightTables
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Tactic.FinCases

/-! Spatial dilation for the three seeds and their charged derivatives.
All weights here are integral. Homogeneity is checked on the frozen tables
before differentiation, with the constants still treated as letters. -/

public section
namespace QS.NineRowsGenericFibreProof

open TStar TStar.Grading MvPolynomial Finsupp

noncomputable section

private abbrev homogeneous (n : ℤ) (p : Universal) := HasWeightBound dilationWeight ⊥ n p

private def seedWeight (j : Fin 3) : ℤ := ![2,5,7] j

private def wordWeights (T : TermTable) (n : ℤ) : Bool :=
  T.chunks.all fun l => l.all fun t => ((factors t.2).map dilationWeight).sum == n

private theorem homogeneous_table (T : TermTable) (n : ℤ) (hc : wordWeights T n = true) :
    homogeneous n (T.eval letter) := by
  apply T.hasWeightBound_eval _ _ _ _ _ (HasWeightBound.X _ _)
  intro l hl t ht
  change n - _ = 0
  exact sub_eq_zero.mpr (beq_iff_eq.mp (List.all_eq_true.mp (List.all_eq_true.mp hc l hl) t ht)).symm

private theorem field_weights (j : Fin 7) :
    homogeneous (dilationWeight (j.castLE (by decide)) + 1) (universalField (fieldCoord j)) := by
  apply homogeneous_table
  revert j
  decide +kernel

private theorem seed_weights (j : Fin 3) :
    homogeneous (seedWeight j) ((rowTable j.castSucc).eval letter) := by
  apply homogeneous_table
  fin_cases j
  · change wordWeights Data.R0_Xi 2 = true
    simp only [wordWeights, Data.R0_Xi, List.all_cons, List.all_nil, Bool.and_eq_true, and_true]
    repeat' apply And.intro
    all_goals as_aux_lemma => decide +kernel
  · change wordWeights Data.R1_W12 5 = true
    simp only [wordWeights, Data.R1_W12, List.all_cons, List.all_nil, Bool.and_eq_true, and_true]
    repeat' apply And.intro
    all_goals as_aux_lemma => decide +kernel
  · change wordWeights Data.R2_W21 7 = true
    simp only [wordWeights, Data.R2_W21, List.all_cons, List.all_nil, Bool.and_eq_true, and_true]
    repeat' apply And.intro
    all_goals as_aux_lemma => decide +kernel

private theorem derivative_weights {n : ℤ} {f : Universal} (hf : homogeneous n f) :
    homogeneous (n+1) (universalD f) := by
  apply HasWeightBound.mkDerivation _ _ hf
  intro i
  split_ifs with h hi
  · exact field_weights ⟨i, h⟩
  · let j : Fin 3 := ⟨i.val - 7, by omega⟩
    have hj (l : Fin 3) : fieldCoord (l.castLE (by decide)) = position l := by fin_cases l <;> rfl
    have he (l : Fin 3) : dilationWeight (l.castLE (by decide)) =
        -dilationWeight ⟨l.val+7, by omega⟩ := by fin_cases l <;> rfl
    have hindex : (⟨j.val+7, by dsimp [j]; omega⟩ : Fin 24) = i := Fin.ext (by dsimp [j]; omega)
    have hfield := field_weights (j.castLE (by decide))
    rw [hj, show ((j.castLE (show 3 ≤ 7 by decide)).castLE (show 7 ≤ 24 by decide)) =
      j.castLE (by decide) from rfl, he, hindex] at hfield
    have hx := (HasWeightBound.X (R := ℚ) dilationWeight (⊥ : AddSubmonoid ℤ) i).pow 2
    convert hx.neg.mul hfield using 1
    simp only [nsmul_eq_mul, Nat.cast_ofNat]; ring
  · exact HasWeightBound.zero _ _ _

private theorem charged_homogeneous (m : ℤ) (n : ℤ) (f : Universal) (hf : homogeneous n f)
    (r : ℕ) : homogeneous (n+r)
      ((fun p : Universal => universalD p + (m : Universal)*(letter 3 - 2*letter 1)*p)^[r] f) := by
  have hz (c : ℤ) : homogeneous 0 (c : Universal) := by
    simpa using HasWeightBound.C dilationWeight (⊥ : AddSubmonoid ℤ) (c : ℚ)
  have hA : homogeneous 1 (letter 3) := HasWeightBound.X dilationWeight ⊥ 3
  have hC : homogeneous 1 (letter 1) := HasWeightBound.X dilationWeight ⊥ 1
  have htwo : homogeneous 0 (2 : Universal) := hz 2
  have hconn : homogeneous 1 ((m : Universal)*(letter 3 - 2*letter 1)) := by
    simpa only [sub_eq_add_neg,zero_add] using (hz m).mul (hA.add (by simpa using (htwo.mul hC).neg))
  induction r with
  | zero => simpa using hf
  | succ r ih =>
    rw [Function.iterate_succ_apply']
    have hmul := hconn.mul ih
    rw [add_comm 1] at hmul
    simpa only [Nat.cast_succ, ← add_assoc] using (derivative_weights ih).add hmul

private def cancelExp (m : Mon) : Mon := Finsupp.equivFunOnFinite.symm fun i : Fin 24 =>
  if h : i.val < 3 then m i - m ⟨i.val+7, by omega⟩
  else if h : 7 ≤ i.val ∧ i.val < 10 then m i - m ⟨i.val-7, by omega⟩ else m i

private theorem sum_split (f : Fin 24 → ℤ) :
    (∑ i, f i) =
      (∑ j : Fin 3, (f ((j.castAdd 4).castAdd 17) + f (Fin.natAdd 7 (j.castAdd 14)))) +
      (∑ j : Fin 4, f ((Fin.natAdd 3 j).castAdd 17)) +
      ∑ j : Fin 14, f (Fin.natAdd 7 (Fin.natAdd 3 j)) := by
  rw [Fin.sum_univ_add (a := 7) (b := 17), Fin.sum_univ_add (a := 3) (b := 4),
    Fin.sum_univ_add (a := 3) (b := 14), Finset.sum_add_distrib]
  ac_rfl

private theorem cancel_weight (x y : ℕ) (a : ℤ) :
    (x-y) • a + (y-x) • (-a) = x • a + y • (-a) := by
  simp only [nsmul_eq_mul, mul_neg, ← sub_eq_add_neg, ← sub_mul]
  congr 1
  omega

private theorem normal_weight (m : Mon) :
    (cancelExp m).weight dilationWeight = m.weight dilationWeight := by
  rw [weight_eq_sum, weight_eq_sum, sum_split, sum_split (fun i => m i • dilationWeight i)]
  congr 1
  congr 1
  apply Finset.sum_congr rfl
  intro j _
  fin_cases j
  · exact cancel_weight _ _ (-2)
  · exact cancel_weight _ _ 1
  · exact cancel_weight _ _ 1

/-- Every supported monomial of a charged row has the prescribed dilation
weight, including after the Laurent cancellation in the frozen definition. -/
theorem nine_dilation_weight (i : Fin 9) (m : Mon) (hm : m ∈ (universalRow (nineIndex i)).support) :
    m.weight dilationWeight = (![2,5,7] : Fin 3 → ℤ) ⟨i.val/3, by omega⟩ + (i.val%3 : ℕ) := by
  let b : Fin 3 := ⟨i.val/3, by omega⟩
  let n := seedWeight b + (i.val%3 : ℕ)
  have H : homogeneous n (universalRow (nineIndex i)) := by
    unfold universalRow
    apply HasWeightBound.sum
    intro d hd
    apply HasWeightBound.monomial
    change n - (cancelExp d).weight dilationWeight = 0
    rw [normal_weight]
    have hb : (seedIndex (nineIndex i)).val < 4 := by dsimp [seedIndex, nineIndex]; omega
    unfold universalSeed at hd
    rw [dite_eq_left hb] at hd
    exact charged_homogeneous _ _ _ (seed_weights b) (i.val % 3) d hd
  exact (sub_eq_zero.mp (show n - m.weight dilationWeight = 0 from H m hm)).symm

end
end QS.NineRowsGenericFibreProof
