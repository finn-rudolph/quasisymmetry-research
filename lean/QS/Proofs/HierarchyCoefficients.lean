module

public import QS.Statements.Hierarchy
public import QS.Proofs.LevelCoefficients
public import QS.Proofs.HierarchyResidualSeries
public import QS.Proofs.HierarchyQuadraticValue
import QS.Proofs.HierarchyStoredValues
import QS.Proofs.HierarchyPackedW11
import QS.Proofs.HierarchyPackedH03
import QS.Proofs.HierarchyPackedH12
import QS.Proofs.HierarchyPackedW12
import QS.Proofs.HierarchyPackedH04
import QS.Proofs.HierarchyPackedH13
import QS.Proofs.HierarchyPackedH22
import QS.Proofs.HierarchyRowConjugation
import Mathlib.Tactic.FinCases

/-! The residual coefficient identities of M145 (13), after the pure W coefficient vanishes
on the open interval. The quadratic identity for the pure H coefficient is M145 (15).
The whole-interval hypothesis allows arclength derivatives of the eliminated multipole. -/

public section

namespace QS.Hierarchy

open scoped ComplexConjugate

variable {N : Set E3} {B : E3 → E3} {σ e₁ e₂ : ℝ → E3} {h w : ℝ × ℝ → ℝ} {a b : ℝ}
    (hv : IsVacuumArc N B σ (Set.Ioo a b)) (hf : IsBishopFrameOn σ e₁ e₂ (Set.Ioo a b))
    (hp : IsFormalProfile h w) (hK : ∀ s ∈ Set.Ioo a b, complexCurvature σ e₁ e₂ s ≠ 0)

include hv hf hp hK

/-- Identification of the two transverse residuals from the local field equations.
The symbolic elimination and the comparison with the frozen C3 are separate kernel proofs. -/
theorem quadratic_field_coefficients (l : IsLevel 2 B σ e₁ e₂ h w (Set.Ioo a b))
    (hs1 : ∀ s ∈ Set.Ioo a b, fibreCoeff (residualW B w) σ e₁ e₂ s 0 1 = 0) (s : ℝ) (hs : s ∈ Set.Ioo a b)
    {U : Set BishopTube.Sheet} (hU : IsOpen U) (hsU : (s,0) ∈ U) {χ : E3 → ℝ}
    (eqs : BishopTube.Equations B σ e₁ e₂ U χ) :
    let x := axisJets B σ e₁ e₂ (profileConstants h w) s
    fibreCoeff (residualH B h) σ e₁ e₂ s 1 1 = Quadratic.h11.value x - Quadratic.profile11.value x ∧
    fibreCoeff (residualH B h) σ e₁ e₂ s 0 2 = Quadratic.h02.value x - Quadratic.profile02.value x := by
  have d := physicalTaylorAxis hv hf hp hK l hs1 hU eqs
  obtain ⟨f11,f02,h11,h02⟩ := d.quadratic_fields (s := s) ⟨hs,hsU⟩
  obtain ⟨p11,p02⟩ := Quadratic.residual_H hv hf hp l hs f11 f02
  exact ⟨p11.trans (congrArg (· - _) h11),p02.trans (congrArg (· - _) h02)⟩

theorem quadratic_residual (l : IsLevel 2 B σ e₁ e₂ h w (Set.Ioo a b))
    (hs1 : ∀ s ∈ Set.Ioo a b, fibreCoeff (residualW B w) σ e₁ e₂ s 0 1 = 0) (s : ℝ) (hs : s ∈ Set.Ioo a b) :
    let K := complexCurvature σ e₁ e₂ s
    let C := rowAt JetRows.C3 JetRows.C3_den B σ e₁ e₂ h w s
    K * conj K * fibreCoeff (residualH B h) σ e₁ e₂ s 1 1 = C ∧
      2 * conj K ^ 2 * fibreCoeff (residualH B h) σ e₁ e₂ s 0 2 = C := by
  obtain ⟨U,hU,hsU,χ,eqs⟩ := BishopTube.exists_equations hv hf isOpen_Ioo hs
  obtain ⟨e11,e02⟩ := quadratic_field_coefficients hv hf hp hK l hs1 s hs hU hsU eqs
  let x := axisJets B σ e₁ e₂ (profileConstants h w) s
  obtain ⟨h11,h02⟩ := Quadratic.scaled_values x rfl rfl (hK s hs) ((map_ne_zero _).mpr (hK s hs))
  dsimp only
  rw [e11,e02,pow_two,← mul_assoc]
  exact ⟨h11,h02⟩

omit hv hf hp hK in
/-- The remaining coefficient comparisons in M145 (13), stated in the local Taylor
equations after the physical field and both profile compositions have been eliminated. -/
theorem ResidualSeries.cubic_rows {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ}
    (d : A.Satisfies x I 3) {s : ℝ} (hs : s ∈ I) :
    A.W 1 1 s = jetValue JetRows.W11 JetRows.W11_den (x s) ∧
    A.H 0 3 s = jetValue JetRows.H03 JetRows.H03_den (x s) ∧
    A.H 1 2 s = jetValue JetRows.H12 JetRows.H12_den (x s) := by
  have m := Stored.correct3 d
  exact ⟨Packed.row_spec d m hs Stored.verifyW11, Packed.row_spec d m hs Stored.verifyH03,
    Packed.row_spec d m hs Stored.verifyH12⟩

theorem cubic_residual_half (l : IsLevel 3 B σ e₁ e₂ h w (Set.Ioo a b))
    (hs2 : ∀ s ∈ Set.Ioo a b, fibreCoeff (residualW B w) σ e₁ e₂ s 0 2 = 0) (s : ℝ) (hs : s ∈ Set.Ioo a b) :
    fibreCoeff (residualW B w) σ e₁ e₂ s 1 1 = rowAt JetRows.W11 JetRows.W11_den B σ e₁ e₂ h w s ∧
    fibreCoeff (residualH B h) σ e₁ e₂ s 0 3 = rowAt JetRows.H03 JetRows.H03_den B σ e₁ e₂ h w s ∧
    fibreCoeff (residualH B h) σ e₁ e₂ s 1 2 = rowAt JetRows.H12 JetRows.H12_den B σ e₁ e₂ h w s := by
  obtain ⟨I,A,hsI,d,eH,eW⟩ := exists_residual_series hv hf hp hK (by decide) l hs2 hs
  obtain ⟨e0,e1,e2⟩ := ResidualSeries.cubic_rows d hsI
  exact ⟨(eW 1 1).symm.trans e0,
    (eH 0 3).symm.trans e1,
    (eH 1 2).symm.trans e2⟩

theorem cubic_residual (l : IsLevel 3 B σ e₁ e₂ h w (Set.Ioo a b))
    (hs2 : ∀ s ∈ Set.Ioo a b, fibreCoeff (residualW B w) σ e₁ e₂ s 0 2 = 0) (s : ℝ) (hs : s ∈ Set.Ioo a b) :
    let atRow := fun p d => rowAt p d B σ e₁ e₂ h w s
    fibreCoeff (residualW B w) σ e₁ e₂ s 1 1 = atRow JetRows.W11 JetRows.W11_den ∧
    ∀ i : Fin 4, fibreCoeff (residualH B h) σ e₁ e₂ s i (3 - i.val) =
      atRow (![JetRows.H03, JetRows.H12, JetRows.H21, JetRows.H30] i)
        (![JetRows.H03_den, JetRows.H12_den, JetRows.H21_den, JetRows.H30_den] i) := by
  obtain ⟨hw,h03,h12⟩ := cubic_residual_half hv hf hp hK l hs2 s hs
  refine ⟨hw,?_⟩
  intro i
  fin_cases i
  · exact h03
  · exact h12
  · exact (conj_fibreCoeff ..).symm.trans ((congrArg conj h12).trans (conj_h12 ..))
  · exact (conj_fibreCoeff ..).symm.trans ((congrArg conj h03).trans (conj_h03 ..))

omit hv hf hp hK in
/-- The remaining coefficient comparisons in M145 (13), stated in the local Taylor
equations after the physical field and both profile compositions have been eliminated. -/
theorem ResidualSeries.quartic_rows {A : ResidualSeries} {x : AxisLetters} {I : Set ℝ}
    (d : A.Satisfies x I 4) {s : ℝ} (hs : s ∈ I) :
    A.W 1 2 s = jetValue JetRows.W12 JetRows.W12_den (x s) ∧
    A.H 0 4 s = jetValue JetRows.H04 JetRows.H04_den (x s) ∧
    A.H 1 3 s = jetValue JetRows.H13 JetRows.H13_den (x s) ∧
    A.H 2 2 s = jetValue JetRows.H22 JetRows.H22_den (x s) := by
  have m := Stored.correct4 d
  exact ⟨Packed.last_spec d m hs Stored.verifyW12, Packed.last_spec d m hs Stored.verifyH04,
    Packed.last_spec d m hs Stored.verifyH13, Packed.last_spec d m hs Stored.verifyH22⟩

theorem quartic_residual_half (l : IsLevel 4 B σ e₁ e₂ h w (Set.Ioo a b))
    (hs3 : ∀ s ∈ Set.Ioo a b, fibreCoeff (residualW B w) σ e₁ e₂ s 0 3 = 0) (s : ℝ) (hs : s ∈ Set.Ioo a b) :
    fibreCoeff (residualW B w) σ e₁ e₂ s 1 2 = rowAt JetRows.W12 JetRows.W12_den B σ e₁ e₂ h w s ∧
    fibreCoeff (residualH B h) σ e₁ e₂ s 0 4 = rowAt JetRows.H04 JetRows.H04_den B σ e₁ e₂ h w s ∧
    fibreCoeff (residualH B h) σ e₁ e₂ s 1 3 = rowAt JetRows.H13 JetRows.H13_den B σ e₁ e₂ h w s ∧
    fibreCoeff (residualH B h) σ e₁ e₂ s 2 2 = rowAt JetRows.H22 JetRows.H22_den B σ e₁ e₂ h w s := by
  obtain ⟨I,A,hsI,d,eH,eW⟩ := exists_residual_series hv hf hp hK (by decide) l hs3 hs
  obtain ⟨e0,e1,e2,e3⟩ := ResidualSeries.quartic_rows d hsI
  exact ⟨(eW 1 2).symm.trans e0,
    (eH 0 4).symm.trans e1,
    (eH 1 3).symm.trans e2,
    (eH 2 2).symm.trans e3⟩

theorem quartic_residual (l : IsLevel 4 B σ e₁ e₂ h w (Set.Ioo a b))
    (hs3 : ∀ s ∈ Set.Ioo a b, fibreCoeff (residualW B w) σ e₁ e₂ s 0 3 = 0) (s : ℝ) (hs : s ∈ Set.Ioo a b) :
    let atRow := fun p d => rowAt p d B σ e₁ e₂ h w s
    fibreCoeff (residualW B w) σ e₁ e₂ s 1 2 = atRow JetRows.W12 JetRows.W12_den ∧
    fibreCoeff (residualW B w) σ e₁ e₂ s 2 1 = atRow JetRows.W21 JetRows.W21_den ∧
    ∀ i : Fin 5, fibreCoeff (residualH B h) σ e₁ e₂ s i (4 - i.val) =
      atRow (![JetRows.H04, JetRows.H13, JetRows.H22, JetRows.H31, JetRows.H40] i)
        (![JetRows.H04_den, JetRows.H13_den, JetRows.H22_den, JetRows.H31_den, JetRows.H40_den] i) := by
  obtain ⟨hw,h04,h13,h22⟩ := quartic_residual_half hv hf hp hK l hs3 s hs
  refine ⟨hw,(conj_fibreCoeff ..).symm.trans ((congrArg conj hw).trans (conj_w12 ..)),?_⟩
  intro i
  fin_cases i
  · exact h04
  · exact h13
  · exact h22
  · exact (conj_fibreCoeff ..).symm.trans ((congrArg conj h13).trans (conj_h13 ..))
  · exact (conj_fibreCoeff ..).symm.trans ((congrArg conj h04).trans (conj_h04 ..))

end QS.Hierarchy
