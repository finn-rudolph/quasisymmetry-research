module

public import QS.Data.AngularEightData
public import QS.Data.AngularEightJets
public import QS.Lib.AngularEightPoly
public import QS.Lib.AngularEightJets
public import QS.Lib.AngularDetDefs
public import Mathlib.Algebra.Polynomial.Degree.Defs

/-!
# The actual eight-row determinant of X155 at one jet: statement-facing definitions (M197)

Source: `swarm/X155/determinant.md` (16)–(18), §4 and `swarm/X155/check_det.py` (`full_rows`, `predicted`),
graph `776ed0e6`, companion 34. Data: `QS/Data/AngularEightData.lean`, case `('ordinary', 0, 3, 2, -1)` at
flux `x = 0` and meridian `θ = 0`, generated from X155's own script.

`rowMatrix` is the `8 × 8` matrix over `ℚ[D]` whose rows are `C_0, …, C_7` of (16), in check_det's
coordinate convention (`∂_θ` in place of `P`, columns `y d u e s w h r`). Its determinant is X155's
angular polynomial `𝒟(D)` at the jet. The factored side uses the fast block `M_f` of (17) and the row
`L_f` of (18) through M191's definitions (`fastBlock`, `firstRow`, `shiftedKrylov`), and the slow rows of §4.
X155 converts with `a^43` (checks.md): `coeff 21 𝒟 = a^43 · det[L_f M_f^(3..6)] · det(slow)`.
-/

@[expose] public section

namespace QS.AngularEight

open Polynomial QS.AngularDet

/-- Entry `(i, j)` of `d_i · C_i` as a dense integer polynomial in `D`. -/
def numEntry (i j : Fin 8) : IPoly := (rowNum.getD i []).getD j []

/-- The integer rows as a function of natural indices (the evaluator's input; `numEntry` on `Fin 8`). -/
def numFun (i j : ℕ) : IPoly := (rowNum.getD i []).getD j []

/-- The denominator `d_i` of row `i`. -/
def den (i : Fin 8) : ℕ := rowDen.getD i 1

/-- The eight constraint rows `C_0, …, C_7` of X155 (16) at the jet, a matrix over `ℚ[D]`. -/
noncomputable def rowMatrix : Matrix (Fin 8) (Fin 8) ℚ[X] :=
  Matrix.of fun i j => C ((den i : ℚ)⁻¹) * evalI (X : ℚ[X]) (numEntry i j)

/-- The first factor of X155 §2 at the jet: `det [L_f M_f^3; …; L_f M_f^6]`. -/
def fastFactor : ℚ :=
  (shiftedKrylov (fastBlock jetBeta jetAChi jetB jetJ)
    (firstRow jetBeta jetAChi jetB jetJ jetF jetS jetM) 3).det

/-- The second factor of X155 §4 at the jet: the determinant of the four slow rows. -/
def slowFactor : ℚ := slowMatrix.det

/-- **The target at the jet** (check_det's assertions for this case, with X155's normalisation): the angular
polynomial has degree exactly 21, its top coefficient is `a^43 · fast · slow`, and it is divisible by
`D^2 (D^2 + 1)^2` (the rigid motions). -/
def EightRowCheck : Prop :=
  rowMatrix.det.natDegree = 21 ∧
    rowMatrix.det.coeff 21 = jetScale ^ 43 * fastFactor * slowFactor ∧
    X ^ 2 * (X ^ 2 + 1) ^ 2 ∣ rowMatrix.det

/-! ## The input of (16): the first row `C_0` and the matrix `M` as meridional series -/

/-- `θ`-coefficient `k` of entry `j` of `s_i C_i` (generated; rows `i ≥ 1` are a checked witness). -/
def cJet (i j k : ℕ) : IPoly := ((rowJets.getD i []).getD j []).getD k []

/-- `θ`-coefficient `k` of entry `(l, j)` of `δ M` (generated input). -/
def mJet (l j k : ℕ) : IPoly := ((jetMNum.getD l []).getD j []).getD k []

/-- The scale `s_i` of row `i`'s jets. -/
def scale (i : ℕ) : ℤ := rowScale.getD i 1

/-- The input of X155 (16) at the jet: meridional series `C_0` (the first constraint row, (15)) and `M`
(the closed system `∂_θ Z = M Z`, (12)–(14)) over `ℚ[D]`, whose `θ`-coefficients through order 7 (of `C_0`)
and 6 (of `M`) are those of X155's `full_rows` at flux `x = 0`. Nothing is assumed about higher orders. -/
def IsInputJet (C0 : Fin 8 → PowerSeries ℚ[X]) (M : Matrix (Fin 8) (Fin 8) (PowerSeries ℚ[X])) : Prop :=
  (∀ (j : Fin 8) (k : ℕ), k ≤ 7 → ((scale 0 : ℤ) : ℚ[X]) * PowerSeries.coeff k (C0 j) = evalI X (cJet 0 j k)) ∧
    ∀ (l j : Fin 8) (k : ℕ), k ≤ 6 →
      ((jetDelta : ℤ) : ℚ[X]) * PowerSeries.coeff k (M l j) = evalI X (mJet l j k)

/-- The angular polynomial `𝒟(D)` of (16) for the input `C_0, M`: the determinant of the eight rows
`C_0, …, C_7` of the recursion at `θ = 0`. -/
noncomputable def angularPoly (C0 : Fin 8 → PowerSeries ℚ[X]) (M : Matrix (Fin 8) (Fin 8) (PowerSeries ℚ[X])) :
    ℚ[X] :=
  (Matrix.of fun i j : Fin 8 => PowerSeries.constantCoeff (rowRec C0 M i j)).det

/-- **The target from the input**: for every input with X155's jets, the angular polynomial of (16) has
degree 21, top coefficient `a^43 · fast · slow`, and the rigid-motion factor `D^2 (D^2 + 1)^2`. -/
def EightRowCheckFromInput : Prop :=
  ∀ C0 M, IsInputJet C0 M →
    (angularPoly C0 M).natDegree = 21 ∧
      (angularPoly C0 M).coeff 21 = jetScale ^ 43 * fastFactor * slowFactor ∧
      X ^ 2 * (X ^ 2 + 1) ^ 2 ∣ angularPoly C0 M

end QS.AngularEight
