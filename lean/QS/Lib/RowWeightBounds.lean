module

public import QS.Lib.RowWeightTables
import Mathlib.Tactic.FinCases

public section
namespace QS.TStar.Grading

open MvPolynomial Finsupp

theorem universalD_weightBound (mode : Fin 3) (n : ℤ) (p : Universal)
    (hp : HasWeightBound (rowLetterWeight mode) (allowedDepths mode) n p) :
    HasWeightBound (rowLetterWeight mode) (allowedDepths mode) (n+1) (universalD p) := by
  apply HasWeightBound.mkDerivation _ _ hp
  intro i
  split_ifs with h h'
  · exact universalField_weightBound ⟨i, h⟩ mode
  · let j : Fin 3 := ⟨i.val-7, by omega⟩
    have hf := universalField_weightBound (j.castLE (by decide)) mode
    have e (a : Fin 3) : fieldCoord (a.castLE (by decide)) = position a := by fin_cases a <;> rfl
    rw [e] at hf
    have hx := (HasWeightBound.X (R := ℚ) (rowLetterWeight mode) (allowedDepths mode) i).pow 2
    have he : 2 • rowLetterWeight mode i +
        (rowLetterWeight mode (j.castLE (by decide)) + 1) = rowLetterWeight mode i + 1 := by
      fin_cases mode <;> fin_cases i <;> first | rfl | exact False.elim (h (by decide)) | exact False.elim (of_decide_eq_false rfl h')
    rw [← he]
    exact hx.neg.mul hf
  · exact HasWeightBound.zero _ _ _

theorem universalSeed_weightBound (b : Fin 8) (mode : Fin 3) :
    HasWeightBound (rowLetterWeight mode) (allowedDepths mode) (seedBound mode b) (universalSeed b) := by
  unfold universalSeed
  split_ifs with hb
  · exact lowerSeed_weightBound ⟨b, hb⟩ mode
  · let r := fun j : Fin 4 => (rowTable j).eval letter
    let basis := ![r 0, r 1, r 2, r 3, universalD (r 1), universalD (r 2)]
    have h (j : Fin 6) : HasWeightBound (rowLetterWeight mode) (allowedDepths mode)
        (basisBound mode j) (basis j) := by
      fin_cases j
      · exact lowerSeed_weightBound 0 mode
      · exact lowerSeed_weightBound 1 mode
      · exact lowerSeed_weightBound 2 mode
      · exact lowerSeed_weightBound 3 mode
      · exact universalD_weightBound _ _ _ (lowerSeed_weightBound 1 mode)
      · exact universalD_weightBound _ _ _ (lowerSeed_weightBound 2 mode)
    let q : Fin 4 := ⟨b.val-4, by omega⟩
    have eqb : Fin.natAdd 4 q = b := Fin.ext (by dsimp [q]; omega)
    apply HasWeightBound.sum
    intro j _
    have ht := (upperMultiplier_weightBound q j mode).mul (h j)
    rw [eqb, sub_add_cancel] at ht
    exact ht

private theorem connection_weightBound (mode : Fin 3) (m : ℤ) :
    HasWeightBound (rowLetterWeight mode) (allowedDepths mode) 1
      ((m : Universal) * (letter 3 - 2 * letter 1)) := by
  have hz (c : ℤ) : HasWeightBound (rowLetterWeight mode) (allowedDepths mode) 0 (c : Universal) := by
    simpa using HasWeightBound.C (rowLetterWeight mode) (allowedDepths mode) (c : ℚ)
  have h3 := HasWeightBound.X (R := ℚ) (rowLetterWeight mode) (allowedDepths mode) (3 : Fin 24)
  have h1 := HasWeightBound.X (R := ℚ) (rowLetterWeight mode) (allowedDepths mode) (1 : Fin 24)
  have e : rowLetterWeight mode 3 = 1 := by fin_cases mode <;> rfl
  rw [e] at h3
  have hc : 1 - rowLetterWeight mode 1 ∈ allowedDepths mode := by
    change 0 ≤ _ ∧ (mode = 1 → _ ≠ 1)
    fin_cases mode <;> decide
  have h2 : HasWeightBound (rowLetterWeight mode) (allowedDepths mode) 0 (2 : Universal) := hz 2
  simpa [sub_eq_add_neg] using (hz m).mul (h3.add (by simpa using (h2.mul (h1.mono hc)).neg))

theorem charged_iterate_weightBound (mode : Fin 3) (m d : ℤ) (p : Universal)
    (hp : HasWeightBound (rowLetterWeight mode) (allowedDepths mode) d p) (n : ℕ) :
    HasWeightBound (rowLetterWeight mode) (allowedDepths mode) (d+n)
      ((fun f : Universal => universalD f + (m : Universal)*(letter 3-2*letter 1)*f)^[n] p) := by
  induction n with
  | zero => simpa using hp
  | succ n ih =>
    rw [Function.iterate_succ_apply']
    have hc := (connection_weightBound mode m).mul ih
    rw [add_comm 1] at hc
    simpa [Nat.cast_succ, add_assoc] using (universalD_weightBound _ _ _ ih).add hc

end QS.TStar.Grading
