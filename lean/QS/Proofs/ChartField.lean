module

public import QS.Proofs.ChartFieldCertificates
public import QS.Proofs.ChartKinematics
import QS.Lib.CertChart
import QS.Proofs.Bridge_example
import Mathlib.Analysis.Calculus.ContDiff.Deriv
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

/-! Apply the three kernel-checked pivot identities to an arbitrary smooth complexified jet. -/

public section

namespace QS.ChartField

open ChartCalc TStar
open scoped ContDiff

private theorem bias_value (x : ℕ → ℂ) : Cert.mono x bias = x 1 * x 2 * x 20 * x 21 := by
  have h : bias < 256 ^ 22 := by decide +kernel
  rw [Cert.mono_eq_prod_of_lt x h]
  norm_num [Finset.prod_range_succ, Cert.digit, bias]

private theorem rawLetters_eq (x : ℕ → ℂ) (h3 : x 3 = (x 1)⁻¹) (h4 : x 4 = (x 2)⁻¹) :
    (fun j => (rawLetters (.var 24) j).value x) = x := by
  funext j
  unfold rawLetters
  split <;> simp_all [Expr.value]

private theorem c3_bound : JetRows.C3.all (fun t => t.2 < 256 ^ 28) = true := by decide +kernel
private theorem w11_bound : JetRows.W11.all (fun t => t.2 < 256 ^ 28) = true := by decide +kernel

private theorem pivot_equations (x : ℕ → ℂ) (h3 : x 3 = (x 1)⁻¹) (h4 : x 4 = (x 2)⁻¹)
    (hi : x 0 ≠ 0) (hK : x 1 ≠ 0) (hKb : x 2 ≠ 0) (hQ : x 20 ≠ 0) (hQb : x 21 ≠ 0)
    (hC : jetValue JetRows.C3 JetRows.C3_den x = 0) (hW : jetValue JetRows.W11 JetRows.W11_den x = 0) :
    (∀ b, (velocity b).value x = (component (.var 24) (if b then .v else .u)).value x) ∧
      (etaVelocity (.var 24)).value x = (component (.var 24) .eta).value x := by
  have hB : Cert.mono x bias ≠ 0 := by rw [bias_value]; exact mul_ne_zero (mul_ne_zero (mul_ne_zero hK hKb) hQ) hQb
  have hc : rawC3.value x = 0 := by
    rw [rawC3, Expr.raw_value _ _ _ _ _ c3_bound, rawLetters_eq x h3 h4]; exact hC
  have hw : (rawW11 (.var 24)).value x = 0 := by
    rw [rawW11, Expr.raw_value _ _ _ _ _ w11_bound, rawLetters_eq x h3 h4]; exact hW
  constructor
  · intro b
    have h := Expr.value_zero_of_check x hB _ (check_velocity b)
    simp only [sub, Expr.value, hc, neg_zero, add_zero, velocityResidual] at h
    have hp : cPivot.value x ≠ 0 := by simp [cPivot, Expr.value, hK, hKb, hQ, hQb]
    exact sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_left hp)
  · have h := Expr.value_zero_of_check x hB _ check_eta
    simp only [sub, Expr.value, hc, mul_zero, neg_zero, add_zero] at h
    have hp : cSlope.value x ≠ 0 := by simp [cSlope, Expr.value, hK, hKb, hQb]
    have h' := (mul_eq_zero.mp h).resolve_left hp
    simp only [etaError, sub, Expr.value, hw, zero_add, neg_eq_zero] at h'
    have hp' : wPivot.value x ≠ 0 := by simp [wPivot, Expr.value, hi, hQ, hQb]
    exact sub_eq_zero.mp ((mul_eq_zero.mp h').resolve_left hp')

variable {K Kb g gb : ℂ} {Q Qb : ℕ → ℂ} {k : Constants ℂ}
    {φ : ChartRing →ₐ[ℂ] ℂ}

private theorem field_value
    (hδ : K * gb - Kb * g = k.dl)
    (hφ : IsChartPoint φ (chartPoint K Kb g (Q 0) (Qb 0) (Q 1) (Qb 1) (Q 2) (Qb 2)))
    (i : Coord) :
    (component (.var 24) i).value (jetVal K Kb g gb Q Qb k) = φ (D k (coord i)) := by
  rw [component, Expr.chart_value, hφ.map_D_coord]
  unfold TermTable.eval
  congr 2
  funext l
  fin_cases l <;>
    norm_num [symbolsExpr, symbols, coordExpr, constants, normalized, sub, delta, Expr.value, jetVal,
      chartPoint, div_eq_mul_inv, mul_comm, mul_left_comm, mul_assoc] <;> first | exact hδ | ring

end QS.ChartField

namespace QS

open ChartField ChartCalc TStar
open scoped ContDiff

/-- On the complexified interval the two raw row hypotheses imply every chart velocity.
No differentiation of a row is needed for the vector field. -/
theorem curveChartPoint_hasDerivAt
    {K Kb g gb Q Qb : ℝ → ℂ} {a b : ℝ} {k : Constants ℂ} {s : ℝ} (hs : s ∈ Set.Ioo a b)
    (hQ : ContDiffOn ℝ ∞ Q (Set.Ioo a b)) (hQb : ContDiffOn ℝ ∞ Qb (Set.Ioo a b))
    (hK' : HasDerivAt K (g s - 2 * Kb s * Q s) s)
    (hKb' : HasDerivAt Kb (gb s - 2 * K s * Qb s) s)
    (hg' : HasDerivAt g (k.hF * K s - 2 * gb s * Q s) s)
    (hδ : K s * gb s - Kb s * g s = k.dl)
    (h1 : K s ≠ 0) (h2 : Kb s ≠ 0) (h3 : Q s ≠ 0) (h4 : Qb s ≠ 0)
    (hC : jetValue JetRows.C3 JetRows.C3_den (curveJets K Kb g gb Q Qb k s) = 0)
    (hW : jetValue JetRows.W11 JetRows.W11_den (curveJets K Kb g gb Q Qb k s) = 0)
    {φ : ChartRing →ₐ[ℂ] ℂ} (hφ : IsChartPoint φ (curveChartPoint K Kb g Q Qb s)) (i : Coord) :
    HasDerivAt (fun r => curveChartPoint K Kb g Q Qb r i) (φ (D k (coord i))) s := by
  have dif {f : ℝ → ℂ} (hf : ContDiffOn ℝ ∞ f (Set.Ioo a b)) : DifferentiableAt ℝ f s :=
    (hf.contDiffAt (isOpen_Ioo.mem_nhds hs)).differentiableAt (by simp)
  have jet {f : ℝ → ℂ} (hf : ContDiffOn ℝ ∞ f (Set.Ioo a b)) :
      ContDiffOn ℝ ∞ (deriv f) (Set.Ioo a b) := hf.deriv_of_isOpen isOpen_Ioo (by simp)
  have jet0 (f : ℝ → ℂ) : iteratedDeriv 0 f s = f s := congrFun iteratedDeriv_zero s
  have jet1 (f : ℝ → ℂ) : iteratedDeriv 1 f s = deriv f s := congrFun iteratedDeriv_one s
  have jet2 (f : ℝ → ℂ) : iteratedDeriv 2 f s = deriv (deriv f) s := by rw [iteratedDeriv_succ, iteratedDeriv_one]
  have jet3 (f : ℝ → ℂ) : iteratedDeriv 3 f s = deriv (deriv (deriv f)) s := by
    rw [iteratedDeriv_succ, iteratedDeriv_succ, iteratedDeriv_one]
  let x := curveJets K Kb g gb Q Qb k s
  have hq0 : x 20 ≠ 0 := by change iteratedDeriv 0 Q s ≠ 0; rwa [jet0]
  have hqb0 : x 21 ≠ 0 := by change iteratedDeriv 0 Qb s ≠ 0; rwa [jet0]
  have ha := ChartField.pivot_equations x rfl rfl Complex.I_ne_zero h1 h2 hq0 hqb0 hC hW
  have hφ' : IsChartPoint φ (chartPoint (K s) (Kb s) (g s) (iteratedDeriv 0 Q s) (iteratedDeriv 0 Qb s)
      (iteratedDeriv 1 Q s) (iteratedDeriv 1 Qb s) (iteratedDeriv 2 Q s) (iteratedDeriv 2 Qb s)) := by
    simpa only [curveChartPoint, jet0, jet1, jet2] using hφ
  have he (j : Coord) : (component (.var 24) j).value x = φ (D k (coord j)) :=
    ChartField.field_value (Q := fun n => iteratedDeriv n Q s) (Qb := fun n => iteratedDeriv n Qb s) hδ hφ' j
  have low := curveChartPoint_hasDerivAt_tcda hφ hK' hKb' hg' (dif hQ) (dif hQb) hδ h1 h2 h3 h4
  cases i with
  | t | c | d | a => apply low <;> simp
  | u =>
    have hu : (velocity false).value x = (component (.var 24) .u).value x := ha.1 false
    rw [← he, ← hu]
    convert (dif (jet hQ)).hasDerivAt.div (dif hQ).hasDerivAt h3 using 1 <;> try rfl
    change iteratedDeriv 2 Q s * (iteratedDeriv 0 Q s)⁻¹ -
      (iteratedDeriv 1 Q s * (iteratedDeriv 0 Q s)⁻¹)^2 = _
    rw [jet2, jet0, jet1]
    field_simp
  | v =>
    have hv : (velocity true).value x = (component (.var 24) .v).value x := ha.1 true
    rw [← he, ← hv]
    convert (dif (jet hQb)).hasDerivAt.div (dif hQb).hasDerivAt h4 using 1 <;> try rfl
    change iteratedDeriv 2 Qb s * (iteratedDeriv 0 Qb s)⁻¹ -
      (iteratedDeriv 1 Qb s * (iteratedDeriv 0 Qb s)⁻¹)^2 = _
    rw [jet2, jet0, jet1]
    field_simp
  | eta =>
    rw [← he, ← ha.2]
    have h := (((dif (jet (jet hQ))).hasDerivAt.div (dif hQ).hasDerivAt h3).sub
      ((dif (jet (jet hQb))).hasDerivAt.div (dif hQb).hasDerivAt h4)).div_const (2 : ℂ)
    convert h using 1 <;> try rfl
    simp [etaVelocity, coordExpr, normalized, sub, Expr.value, x, curveJets, jetVal, jet0, jet1, jet2, jet3]
    <;> field_simp <;> ring

end QS
