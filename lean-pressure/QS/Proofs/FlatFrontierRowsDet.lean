module

public import QS.Proofs.FlatFrontierRows
public import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
public import Mathlib.LinearAlgebra.Matrix.Notation
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FinCases

/-! Lane M310, B4.5 sub-companion R: the slow factor and the determinants of E1b Steps 2–4
(M288 `rows_identities.md` §4, "Slow factor" and "E1b Steps 2–3"), as `ring` identities in the
setting of `FlatFrontierRows`.

* `Δ = β J - γ² B`; the null vector `(d̂, û, ŝ) = (A γ H, -A β H, Δ)`, `ŷ = ê = 0`, is in `ker M₁`
  (`null_ker`), and on it the weight-five part is `L = (T J + p_u J - m A H) ŝ + (T H + p_u H) ŵ`
  (`L_null`); the 306-term identity of X186's rows.py (`slow`).
* E1b Step 2: `det(φ₁, φ₂) = Δ`. Step 3: `r M_f = (B r_u, 0, 0, r_d)`, `r M_f² = (0, r N₂, 0)`,
  `det N₂ = -B Δ`, `q(r) = J r_d² - B β r_u²`. Step 4: the rows `r M_f^i`, `1 ≤ i ≤ 4`, have
  determinant `B q(r) q(r N₂)`. At layer K (K5): `q(r) = β ((1 + η) r_d² + ρ⁻² r_u²)`. -/

public section

noncomputable section

namespace QS.FlatRows

open Matrix

variable {R : Type} [CommRing R]

namespace Data

variable (g : Data R)

/-- `Δ = β J - γ² B`. -/
def Δ : R := g.β * g.J - g.ga ^ 2 * g.B

/-- The null vector is in `ker M₁`: the `y` and `e` rows of `M₁` vanish on
`(d̂, û, ŝ) = (A γ H, -A β H, Δ)`; the other rows of `M₁` vanish since `ŷ = ê = 0`. -/
theorem null_ker :
    g.β * (g.A * g.ga * g.H) + g.ga * (-(g.A * g.β * g.H)) = 0 ∧
      g.ga * g.B * (g.A * g.ga * g.H) + g.J * (-(g.A * g.β * g.H)) + g.A * g.H * g.Δ = 0 := by
  constructor
  · ring
  · simp only [Δ]; ring

/-- E1b Step 2: `det(φ₁, φ₂) = Δ` for `φ₁ = (β, γ)`, `φ₂ = (γ B, J)`. -/
theorem det_forms : !![g.β, g.ga; g.ga * g.B, g.J].det = g.Δ := by
  rw [det_fin_two_of]; simp only [Δ]; ring

/-- The block `M_f` of `M₁` on `(y, d, u, e)`, row `x` the `M₁` row of `x`:
`y ↦ β d + γ u`, `d ↦ e`, `u ↦ B y`, `e ↦ γ B d + J u`. It acts on row vectors. -/
def Mf : Matrix (Fin 4) (Fin 4) R :=
  !![0, g.β, g.ga, 0;
     0, 0, 0, 1;
     g.B, 0, 0, 0;
     0, g.ga * g.B, g.J, 0]

/-- `N₂`, the block of `M_f²` on `(d, u)`. -/
def N2 : Matrix (Fin 2) (Fin 2) R := !![g.ga * g.B, g.J; g.B * g.β, g.ga * g.B]

/-- `q(r) = det(r, r N₂)` for `r = (r_d, r_u)`. -/
def q (r : Fin 2 → R) : R := !![r 0, r 1; vecMul r g.N2 0, vecMul r g.N2 1].det

/-- E1b Step 3: `r M_f = (B r_u, 0, 0, r_d)`. -/
theorem vecMul_Mf (rd ru : R) : vecMul ![0, rd, ru, 0] g.Mf = ![g.B * ru, 0, 0, rd] := by
  ext i
  fin_cases i <;> simp [vecMul, dotProduct, Fin.sum_univ_four, Mf, mul_comm]

/-- E1b Step 3: `r M_f² = (0, r N₂, 0)`. -/
theorem vecMul_Mf_sq (rd ru : R) :
    vecMul (vecMul ![0, rd, ru, 0] g.Mf) g.Mf =
      ![0, vecMul ![rd, ru] g.N2 0, vecMul ![rd, ru] g.N2 1, 0] := by
  rw [vecMul_Mf]
  ext i
  fin_cases i <;> simp [vecMul, dotProduct, Fin.sum_univ_four, Fin.sum_univ_two, Mf, N2] <;> ring

/-- E1b Step 3: `det N₂ = -B Δ`. -/
theorem det_N2 : g.N2.det = -g.B * g.Δ := by
  rw [N2, det_fin_two_of]; simp only [Δ]; ring

/-- E1b Step 3: `q(r) = J r_d² - B β r_u²`. -/
theorem q_eq (r : Fin 2 → R) : g.q r = g.J * r 0 ^ 2 - g.B * g.β * r 1 ^ 2 := by
  simp [q, det_fin_two_of, vecMul, dotProduct, Fin.sum_univ_two, N2]
  ring

/-- E1b Step 4: the matrix with rows `r M_f^i`, `1 ≤ i ≤ 4`, for `r = (0, r_d, r_u, 0)`. -/
def orbitRows (rd ru : R) : Matrix (Fin 4) (Fin 4) R :=
  let v₁ := vecMul ![0, rd, ru, 0] g.Mf
  let v₂ := vecMul v₁ g.Mf
  let v₃ := vecMul v₂ g.Mf
  Matrix.of ![v₁, v₂, v₃, vecMul v₃ g.Mf]

/-- E1b Step 4: `det(r M_f^i)_{1 ≤ i ≤ 4} = B q(r) q(r N₂)`. -/
theorem det_orbitRows (rd ru : R) :
    (g.orbitRows rd ru).det = g.B * g.q ![rd, ru] * g.q (vecMul ![rd, ru] g.N2) := by
  rw [q_eq, q_eq]
  simp [orbitRows, Mf, N2, vecMul, dotProduct, det_succ_row_zero, Fin.sum_univ_succ,
    Fin.succAbove]
  ring

end Data

namespace Frame

variable {g : Data R} (p : Frame g)

/-- The weight-five part on the null vector: `L = Δ (T J + p_u J - m A H)` (M288 §4, "Slow
factor"; `L_f = 4 m A H Δ` there). -/
theorem L_null : p.Ld * (g.A * g.ga * g.H) + p.Lu * (-(g.A * g.β * g.H)) + p.Ls * g.Δ =
    g.Δ * (p.T g.J + g.pu * g.J - g.m * g.A * g.H) := by
  rw [p.L_d, p.L_u, p.c_s]
  simp only [Data.Δ]
  ring

/-- The slow factor: `J Δ c_w - H L(null) = Δ (J T H - H T J + A m H²)` with `c_w = T H + p_u H`,
the 306-term identity of X186's rows.py. With `ŝ = -(H/J) ŵ` this is
`L = J (T(H/J) + A m (H/J)²) ŵ`, E1b Step 11. -/
theorem slow : g.J * g.Δ * (p.T g.H + g.pu * g.H) -
      g.H * (p.Ld * (g.A * g.ga * g.H) + p.Lu * (-(g.A * g.β * g.H)) + p.Ls * g.Δ) =
    g.Δ * (g.J * p.T g.H - g.H * p.T g.J + g.A * g.m * g.H ^ 2) := by
  rw [p.L_null]
  ring

end Frame

namespace Concrete

variable (K : Concrete R)

/-- E1b Step 3 at layer K (K5): `q(r) = β ((1 + η) r_d² + ρ⁻² r_u²)`. -/
theorem q_concrete (r : Fin 2 → R) :
    K.data.q r = K.data.β * ((1 + K.η) * r 0 ^ 2 + K.ρi ^ 2 * r 1 ^ 2) := by
  rw [Data.q_eq, K.K5_q]

end Concrete

end QS.FlatRows

end
