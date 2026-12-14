module

public import QS.Lib.AngularEightFactored
import QS.Lib.AngularEightJets
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.Ring

/-!
# From the input `(C_0, M)` of X155 (16) to the eight rows at the jet (M197)

The kernel re-derives the rows `C_1, …, C_7` from `C_0` and `M` on meridional jets (seven checks
`jetStep i`, one per step, with the truncation `7 - i`), and checks that their values at `θ = 0` are the
rows `rowNum / rowDen` of the determinant (`jetLink`). `step_sound` makes this exact for **any** series
`C_0, M` with these jets (`rows_of_input`); hence `eightRowCheck_fromInput`.
-/

public section

namespace QS.AngularEight

open Polynomial

/-- The integer denominator `d_i` of row `i`. -/
def denZ (i : ℕ) : ℤ := (rowDen.getD i 1 : ℤ)

/-- Step `i → i + 1` of the recursion on jets of order `6 - i`. -/
def jetStep (i : ℕ) : Bool :=
  stepOk jetDelta 8 mJet (cJet i) (scale i) (cJet (i + 1)) (scale (i + 1)) (6 - i)

/-- The rows at `θ = 0` are `rowNum / rowDen`: `s_i · rowNum i j = d_i · (s_i C_i)(0)`, all scales nonzero. -/
def jetLink : Bool :=
  allFin 8 fun i => (scale i != 0) && (denZ i != 0) &&
    allFin 8 fun j => eqI (smulI (scale i) (numFun i j)) (smulI (denZ i) (cJet i j 0))

theorem jetStep_0 : jetStep 0 = true := by decide +kernel
theorem jetStep_1 : jetStep 1 = true := by decide +kernel
theorem jetStep_2 : jetStep 2 = true := by decide +kernel
theorem jetStep_3 : jetStep 3 = true := by decide +kernel
theorem jetStep_4 : jetStep 4 = true := by decide +kernel
theorem jetStep_5 : jetStep 5 = true := by decide +kernel
theorem jetStep_6 : jetStep 6 = true := by decide +kernel
theorem jetLink_ok : jetLink = true := by decide +kernel

theorem jetStep_of_lt {i : ℕ} (hi : i < 7) : jetStep i = true := by
  interval_cases i
  exacts [jetStep_0, jetStep_1, jetStep_2, jetStep_3, jetStep_4, jetStep_5, jetStep_6]

/-- The jets of every row `C_i`, `i ≤ 7`, through order `7 - i`, for any input with X155's jets. -/
theorem jets_of_input {C0 : Fin 8 → PowerSeries ℚ[X]} {M : Matrix (Fin 8) (Fin 8) (PowerSeries ℚ[X])}
    (h : IsInputJet C0 M) : ∀ i, i ≤ 7 → ∀ (j : Fin 8) (k : ℕ), k ≤ 7 - i →
      ((scale i : ℤ) : ℚ[X]) * PowerSeries.coeff k (rowRec C0 M i j) = evalI X (cJet i j k)
  | 0, _ => h.1
  | i + 1, hi => by
    intro j k hk
    have ih := jets_of_input h i (by omega)
    exact step_sound (K := 6 - i) (X : ℚ[X]) C0 M i jetDelta (scale i) (scale (i + 1)) mJet (cJet i)
      (cJet (i + 1)) (fun l j k hk => h.2 l j k (by omega)) (fun j k hk => ih j k (by omega))
      (jetStep_of_lt (by omega)) j k (by omega)

theorem natCast_mul_C_inv {d : ℕ} (hd : (d : ℚ) ≠ 0) : (C ((d : ℚ)⁻¹) : ℚ[X]) * (d : ℚ[X]) = 1 := by
  rw [← C_eq_natCast, ← C_mul, inv_mul_cancel₀ hd, C_1]

/-- **The link to the input:** the rows of (16) at `θ = 0` are the rows of `rowMatrix`. -/
theorem rows_of_input {C0 : Fin 8 → PowerSeries ℚ[X]} {M : Matrix (Fin 8) (Fin 8) (PowerSeries ℚ[X])}
    (h : IsInputJet C0 M) (i j : Fin 8) : PowerSeries.constantCoeff (rowRec C0 M i j) = rowMatrix i j := by
  have hj := jets_of_input h i (by omega) j 0 (by omega)
  rw [PowerSeries.coeff_zero_eq_constantCoeff_apply] at hj
  have hi := allFin_spec _ _ jetLink_ok i
  simp only [Bool.and_eq_true, bne_iff_ne, ne_eq] at hi
  obtain ⟨⟨hs, hd⟩, hall⟩ := hi
  have hij := evalI_eq_of_eqI (X : ℚ[X]) _ _ (allFin_spec _ _ hall j)
  rw [evalI_smulI, evalI_smulI, ← hj] at hij
  have hs' : ((scale i : ℤ) : ℚ[X]) ≠ 0 := by exact_mod_cast hs
  have hd' : ((den i : ℕ) : ℚ) ≠ 0 := by
    have : ((den i : ℕ) : ℤ) ≠ 0 := hd
    exact_mod_cast this
  have hE : evalI (X : ℚ[X]) (numEntry i j) =
      ((den i : ℕ) : ℚ[X]) * PowerSeries.constantCoeff (rowRec C0 M i j) := by
    apply mul_left_cancel₀ hs'
    have h1 : numFun i j = numEntry i j := rfl
    have h2 : ((denZ i : ℤ) : ℚ[X]) = ((den i : ℕ) : ℚ[X]) := by simp [denZ, den]
    rw [← h1, hij, h2]
    ring
  rw [rowMatrix, Matrix.of_apply, hE, ← mul_assoc, natCast_mul_C_inv hd', one_mul]

/-- The angular polynomial of any input with X155's jets is the determinant of `rowMatrix`. -/
theorem angularPoly_eq {C0 : Fin 8 → PowerSeries ℚ[X]} {M : Matrix (Fin 8) (Fin 8) (PowerSeries ℚ[X])}
    (h : IsInputJet C0 M) : angularPoly C0 M = rowMatrix.det := by
  rw [angularPoly]
  congr 1
  ext i j
  rw [Matrix.of_apply, rows_of_input h]

/-- **The single-jet check of X155 from the input of (16).** -/
theorem eightRowCheck_fromInput : EightRowCheckFromInput := by
  intro C0 M h
  rw [angularPoly_eq h]
  exact eightRowCheck

theorem intCast_mul_C_inv {d : ℤ} (hd : (d : ℚ) ≠ 0) (p : ℚ[X]) :
    (d : ℚ[X]) * (C ((d : ℚ)⁻¹) * p) = p := by
  rw [← mul_assoc, ← C_eq_intCast, ← C_mul, mul_inv_cancel₀ hd, C_1, one_mul]

/-- The input predicate is not vacuous: the truncated series themselves satisfy it. -/
theorem isInputJet_exists : ∃ C0 M, IsInputJet C0 M := by
  have h0 := allFin_spec _ _ jetLink_ok 0
  simp only [Bool.and_eq_true, bne_iff_ne, ne_eq] at h0
  have hs : ((scale 0 : ℤ) : ℚ) ≠ 0 := by exact_mod_cast h0.1.1
  have hδ : ((jetDelta : ℤ) : ℚ) ≠ 0 := by
    have := jetStep_0
    simp only [jetStep, stepOk, Bool.and_eq_true, bne_iff_ne, ne_eq] at this
    exact_mod_cast this.1.1
  refine ⟨fun j => PowerSeries.mk fun k => C (((scale 0 : ℤ) : ℚ)⁻¹) * evalI X (cJet 0 j k),
    fun l j => PowerSeries.mk fun k => C (((jetDelta : ℤ) : ℚ)⁻¹) * evalI X (mJet l j k), ?_, ?_⟩
  · intro j k _
    rw [PowerSeries.coeff_mk, intCast_mul_C_inv hs]
  · intro l j k _
    beta_reduce
    rw [PowerSeries.coeff_mk, intCast_mul_C_inv hδ]

end QS.AngularEight
