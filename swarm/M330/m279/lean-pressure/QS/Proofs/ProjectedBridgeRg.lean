module

public import QS.Data.ProjectedBridgeInputs
import Mathlib.Tactic.IntervalCases

/-! M279 prototype. Route (a) for the concrete leaves `Rg` (X312's regular full-speed pivot values, branch
U = V = 0, c₀₃ = 0; `QS/Data/ProjectedBridgeInputs`): under the pivot identities `Pivots` they represent 19's
constants (`Rg_ok`), so the step-4 and step-5 terminals of the substituted recursion represent 19's
(`terminal4Rg_ok`, `terminal5Rg_ok`). These are the tables that the probes P4 and P5 force (cluster request
`bench`: 52 s / 8.8 GiB and 442 s / 62 GiB).

Open: `Pivots` from 19's lower rows (X312's `complete3`, `complete4`), the branch 4V = ω(1 - 2AI²), and the
kernel read-off of F, D, H, L₈₃ from the terminals. -/

@[expose] public section

namespace QS.Quartic.Ellipse.Bridge

open QS.Cert Tables PressureInput PressureQuartic

variable {d : PressureData} {J : Set ℝ} {A w l₀ : ℝ}

theorem Rg_b (hp : Pivots d A w J) (i j : ℕ) (h1 : 2 ≤ i + j) (h2 : i + j ≤ 5) (k : ℕ) :
    Rep (vars d A w) J k (Pressure.scalar (d.profiles.b i j)) (Rg.b i j) := by
  have hi : i ≤ 5 := by omega
  have hj : j ≤ 5 := by omega
  interval_cases i <;> interval_cases j <;> (try omega)
  · exact rep_axial fun l hl => hp.b02 l hl
  · exact rep_axial fun l _ => by rw [hp.c03]; simp only [val, eval_nil, mul_zero]
  · exact rep_axial fun l hl => hp.e04 l hl
  · exact rep_c fun l _ => b_value (a := 1) d A w 0 5 (by omega) l
  · exact rep_axial fun l hl => hp.b11 l hl
  · exact rep_axial fun l hl => hp.c12 l hl
  · exact rep_axial fun l hl => hp.e13 l hl
  · exact rep_c fun l _ => b_value (a := 1) d A w 1 4 (by omega) l
  · exact rep_axial fun l hl => hp.b20 l hl
  · exact rep_axial fun l hl => hp.c21 l hl
  · exact rep_axial fun l hl => hp.e22 l hl
  · exact rep_c fun l _ => b_value (a := 1) d A w 2 3 (by omega) l
  · exact rep_axial fun l hl => hp.c30 l hl
  · exact rep_axial fun l hl => hp.e31 l hl
  · exact rep_c fun l _ => b_value (a := 1) d A w 3 2 (by omega) l
  · exact rep_axial fun l hl => hp.e40 l hl
  · exact rep_c fun l _ => b_value (a := 1) d A w 4 1 (by omega) l
  · exact rep_c fun l _ => b_value (a := 1) d A w 5 0 (by omega) l

/-- **X312's pivot values represent 19's constants**, given the pivot identities. -/
theorem Rg_ok (h : ConicInput d J (↑(1 : ℕ)) A w l₀) (hp : Pivots d A w J) :
    RInsOk (vars d A w) J d Rg where
  b := Rg_b hp
  n _ := rep_c (data_ok h).P.n
  j₂ _ := rep_axial fun l hl => hp.j₂ l hl
  j₄ _ := rep_c (data_ok h).P.j₄
  I₂ _ := rep_c (data_ok h).P.I₂
  I₄ _ := rep_axial fun l hl => hp.I₄ l hl
  pp _ := rep_axial fun l hl => hp.pp l hl
  pp2 _ := rep_axial fun l hl => hp.pp2 l hl
  c4 _ := rep_axial fun l hl => hp.c4 l hl
  pre _ := rep_axial fun l hl => hp.pre l hl

/-- The step-4 terminal of 19's recursion on the pivot-substituted input (probe P4). -/
theorem terminal4Rg_ok (h : ConicInput d J (↑(1 : ℕ)) A w l₀) (hp : Pivots d A w J) :
    Rep (vars d A w) J 4 (Pressure.terminal d (Pressure.shape d 4) 4)
      (terminalO 4 (inputR Rg 4) (fourR Rg) 4) :=
  terminal4R_ok h (Rg_ok h hp)

/-- The step-5 terminal of 19's recursion on the pivot-substituted input (probe P5). -/
theorem terminal5Rg_ok (h : ConicInput d J (↑(1 : ℕ)) A w l₀) (hp : Pivots d A w J) :
    Rep (vars d A w) J 5 (Pressure.terminal d (Pressure.shape d 5) 5)
      (terminalO 5 (fifthR Rg) (fiveR Rg) 5) :=
  terminal5R_ok h (Rg_ok h hp)

end QS.Quartic.Ellipse.Bridge
