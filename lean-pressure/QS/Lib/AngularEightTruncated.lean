module

public import QS.Lib.AngularEightInput
public import QS.Lib.AngularEightMinors
public import QS.Lib.AngularEightWeights
public import QS.Data.AngularEightLead
import QS.Lib.AngularEightFactors
import Mathlib.Algebra.Polynomial.Coeff
import Mathlib.Algebra.Polynomial.Degree.Lemmas
import Mathlib.Algebra.Polynomial.Degree.Operations
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Tactic.NormNum

/-!
# The eight-row determinant at one jet, truncated route (M197)

The top coefficient of `𝒟(D)` without the full determinant. With row weights `r = (1,0,0,0,0,1,1,2)` and
column weights `c = (4,3,3,3,0,0,2,1)` (sum 21; an optimal dual of the tropical determinant of the entry
degrees, `swarm/M197/gen/tropical.py`), a kernel check of the entry lengths gives
`deg C_i[j] ≤ r_i + c_j`. The general lemmas `natDegree_det_le_of_weights` and `coeff_det_of_weights`
then give `deg 𝒟 ≤ 21` and `coeff 21 𝒟 = det L`, where `L i j = coeff_{r_i + c_j} C_i[j]` is a constant
matrix with 34 nonzero entries. `det L` is checked by the memo table with position hints (`tableOkH`) on constants.
With the factors of `AngularEightFactors` this proves degree 21 and `coeff 21 = a^43 · fast · slow`
without `det_rowMatrix`. The rigid factor `D^2 (D^2 + 1)^2` is not reached this way; it needs the
low coefficients.

The weights are specific to this jet: degree propagation from `(C_0, M)` alone bounds `deg 𝒟` only by
23 (flux `x = 0`, `A = 0`) or 37, so the bound 21 is not structural (M197 result).
-/

@[expose] public section

namespace QS.AngularEight

open Polynomial

/-- Row weights (natural indices). -/
def rL (i : ℕ) : ℕ := [1, 0, 0, 0, 0, 1, 1, 2].getD i 0

/-- Column weights (natural indices). -/
def cL (j : ℕ) : ℕ := [4, 3, 3, 3, 0, 0, 2, 1].getD j 0

/-- Every entry of `d_i C_i` has at most `r_i + c_j + 1` dense coefficients. -/
def degOk : Bool :=
  allFin 8 fun i => allFin 8 fun j => Nat.ble (numFun i j).length (rL i + cL j + 1)

/-- The weighted leading integer matrix, as constant dense polynomials. -/
def leadFun (i j : ℕ) : IPoly := [(numFun i j).getD (rL i + cL j) 0]

/-- The value of `det L`. -/
def leadDet : IPoly :=
  [1932741289292089690570250352923679232423981771266842917364760375119320191818281558530761718750000000000000000000000000]

/-- Row weights on `Fin 8`. -/
def rW (i : Fin 8) : ℕ := rL i

/-- Column weights on `Fin 8`. -/
def cW (j : Fin 8) : ℕ := cL j

end QS.AngularEight

end

public section

namespace QS.AngularEight

open Polynomial

theorem numEntry_eq (i j : Fin 8) : numEntry i j = numFun i j := rfl

theorem rW_eq (i : Fin 8) : rW i = rL i := rfl

theorem cW_eq (j : Fin 8) : cW j = cL j := rfl

theorem sum_weights : ∑ i, rW i + ∑ j, cW j = 21 := by
  simp only [Fin.sum_univ_eight]
  rfl

/-- **Kernel check 1:** the entry lengths. -/
theorem degOk_eq : degOk = true := by decide +kernel

/-- **Kernel check 2:** the memo table of `L` (sub-minors at the hinted positions), ending with `det L`. -/
theorem tableOk_lead : tableOkH leadFun 8 leadTable leadHints leadDet = true := by decide +kernel

theorem natDegree_evalI_X_le (p : IPoly) (b : ℕ) (h : p.length ≤ b + 1) :
    (evalI (X : ℚ[X]) p).natDegree ≤ b := by
  rw [natDegree_le_iff_coeff_eq_zero]
  intro N hN
  rw [coeff_evalI_X, List.getD_eq_getElem?_getD, List.getElem?_eq_none (by omega)]
  simp

/-- `deg C_i[j] ≤ r_i + c_j` for every entry of the rows. -/
theorem entry_natDegree_le (i j : Fin 8) : (rowMatrix i j).natDegree ≤ rW i + cW j := by
  have h1 := allFin_spec 8 (fun i : Fin 8 => allFin 8 fun j : Fin 8 =>
    Nat.ble (numFun i j).length (rL i + cL j + 1)) degOk_eq i
  have h2 := allFin_spec 8 (fun j : Fin 8 => Nat.ble (numFun i j).length (rL i + cL j + 1)) h1 j
  have hlen : (numEntry i j).length ≤ rW i + cW j + 1 := Nat.le_of_ble_eq_true h2
  simp only [rowMatrix, Matrix.of_apply]
  exact (natDegree_C_mul_le _ _).trans (natDegree_evalI_X_le _ _ hlen)

/-- `det L` from the table. -/
theorem det_lead : (Matrix.of fun i j : Fin 8 => evalI (0 : ℚ) (leadFun i j)).det =
    1932741289292089690570250352923679232423981771266842917364760375119320191818281558530761718750000000000000000000000000 := by
  rw [det_eq_of_tableOkH (0 : ℚ) leadFun leadTable leadHints leadDet tableOk_lead, leadDet]
  simp only [evalI_cons, evalI_nil, mul_zero, add_zero]
  norm_num

/-! The general lemmas are stated over `R[X]` with `[CommRing R]`, so their `ℚ[X]` carries the semiring
`CommSemiring.toSemiring (CommRing.toCommSemiring Rat.commRing)`, while `rowMatrix` is elaborated with
`Rat.semiring`. Applied directly at `Fin 8`, unifying the two made the elaborator (max recursion) and the
kernel (deep recursion) unfold `Matrix.det` over the `8!` permutations. The specialisations below
are stated over `ℚ[X]` at a generic size `Fin m`, where `det` cannot be unfolded and the
instances are matched instead. Then they apply at `Fin 8` syntactically. -/

theorem natDegree_det_le_of_weights_rat {m : ℕ} (A : Matrix (Fin m) (Fin m) ℚ[X]) (r c : Fin m → ℕ)
    (h : ∀ i j, (A i j).natDegree ≤ r i + c j) {N : ℕ} (hN : ∑ i, r i + ∑ j, c j = N) :
    A.det.natDegree ≤ N :=
  hN ▸ natDegree_det_le_of_weights A r c h

theorem coeff_det_of_weights_rat {m : ℕ} (A : Matrix (Fin m) (Fin m) ℚ[X]) (r c : Fin m → ℕ)
    (h : ∀ i j, (A i j).natDegree ≤ r i + c j) {N : ℕ} (hN : ∑ i, r i + ∑ j, c j = N) :
    A.det.coeff N = (Matrix.of fun i j => (A i j).coeff (r i + c j)).det :=
  hN ▸ coeff_det_of_weights A r c h

/-- **Weighted degree bound:** `deg 𝒟 ≤ 21`. -/
theorem natDegree_le_truncated : rowMatrix.det.natDegree ≤ 21 :=
  natDegree_det_le_of_weights_rat rowMatrix rW cW entry_natDegree_le sum_weights

/-- **The truncated route:** `coeff 21 𝒟 = det L / ∏ d_i`, without the full determinant. -/
theorem lead_entry (i j : Fin 8) : (rowMatrix i j).coeff (rW i + cW j) =
    (den i : ℚ)⁻¹ * evalI (0 : ℚ) (leadFun i j) := by
  simp only [Matrix.of_apply, rowMatrix, coeff_C_mul, coeff_evalI_X, leadFun, evalI_cons, evalI_nil,
    mul_zero, add_zero, numEntry_eq, rW_eq, cW_eq]

theorem coeff_det_weights :
    rowMatrix.det.coeff 21 = (Matrix.of fun i j => (rowMatrix i j).coeff (rW i + cW j)).det :=
  coeff_det_of_weights_rat rowMatrix rW cW entry_natDegree_le sum_weights

theorem lead_matrix_eq : (Matrix.of fun i j => (rowMatrix i j).coeff (rW i + cW j)) =
    Matrix.of fun i j => (den i : ℚ)⁻¹ * (Matrix.of fun i j : Fin 8 => evalI (0 : ℚ) (leadFun i j)) i j := by
  ext i j
  rw [Matrix.of_apply, Matrix.of_apply, Matrix.of_apply, lead_entry]

theorem coeff_weights_eq_det_lead :
    rowMatrix.det.coeff 21 = (∏ i : Fin 8, (den i : ℚ)⁻¹) *
      (Matrix.of fun i j : Fin 8 => evalI (0 : ℚ) (leadFun i j)).det := by
  rw [coeff_det_weights, lead_matrix_eq, Matrix.det_mul_column]

theorem coeff_top_truncated : rowMatrix.det.coeff 21 = predictedTop := by
  rw [coeff_weights_eq_det_lead, det_lead, prod_den, predictedTop]
  norm_num

/-- **Truncated route against the factored side:** degree 21 and `coeff 21 𝒟 = a^43 · fast · slow`. -/
theorem topCheck_truncated : rowMatrix.det.natDegree = 21 ∧
    rowMatrix.det.coeff 21 = jetScale ^ 43 * fastFactor * slowFactor := by
  refine ⟨natDegree_eq_of_le_of_coeff_ne_zero natDegree_le_truncated ?_, ?_⟩
  · rw [coeff_top_truncated, predictedTop]
    norm_num
  · rw [coeff_top_truncated, predictedTop_eq_factored]

end QS.AngularEight
