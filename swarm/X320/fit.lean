module

import QS.Lib.CauchyKovalevskayaCurve
import Mathlib.Analysis.Analytic.ChangeOrigin
import Mathlib.Analysis.Analytic.Constructions
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Prod
import Mathlib.Analysis.Calculus.FDeriv.Analytic
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Application check for the two B4 analytic inputs, in coordinates y = (ρ,z).
Copy to lean-pressure/scratch/X320-fit.lean for a targeted lake lean check. -/

namespace QS.CK.Fit

open Filter Topology

noncomputable section

/-- Apply the change to X(t,s) = γ(s) + t ν(s), solve on a periodic strip and
descend to an open neighbourhood of the whole meridian in the right half-plane. -/
private theorem solve {L : ℝ} {γ ν : ℝ → ℝ × ℝ} {H : PlaneArgs → ℝ} {h : ℝ → ℝ}
    (radius : ∀ s, 0 < (γ s).1) {S : Set ℝ} (hS : IsOpen S) (zero : 0 ∈ S)
    (D : CurveData L γ ν H (fun _ => 0) h) :
    ∃ U ψ, CurveSolution γ ν H (fun _ => 0) h U ψ ∧ (∀ y ∈ U, 0 < y.1 ∧ ψ y ∈ S) ∧
      ∀ s φ, CurveSolutionAt γ ν H (fun _ => 0) h s φ → ψ =ᶠ[𝓝 (γ s)] φ := by
  obtain ⟨data, descend, pull, localMap⟩ := normalCoordinates D
  obtain ⟨δ, u, sol, per, unique, _⟩ := CauchyKovalevskaya data
  obtain ⟨ε, he, _, ψ, c, eq⟩ := descend δ u sol per
  have ho := c.analytic.continuousOn.isOpen_inter_preimage c.isOpen hS
  refine ⟨((tube γ ν '' strip ε) ∩ ψ ⁻¹' S) ∩ {y | 0 < y.1}, ψ, ?_,
    fun _ hy => ⟨hy.2, hy.1.2⟩, ?_⟩
  · refine ⟨ho.inter (isOpen_lt continuous_const continuous_fst), ?_,
      fun y hy => c.analytic y hy.1.1, fun y hy => c.equation y hy.1.1, c.value, c.normal⟩
    rintro _ ⟨s, rfl⟩
    exact ⟨⟨c.contains ⟨s, rfl⟩, show ψ (γ s) ∈ S by rw [c.value]; exact zero⟩, radius s⟩
  · intro s φ hφ
    have nh : strip ε ∈ 𝓝 ((0, s) : ℝ × ℝ) :=
      (isOpen_Ioo.prod isOpen_univ).mem_nhds ⟨⟨neg_lt_zero.mpr he.1, he.1⟩, trivial⟩
    rw [← localMap s]
    exact (eq.eventuallyEq_of_mem nh).trans (unique s _ (pull s φ hφ))

private def circle (s : ℝ) := (2 + Real.cos s, Real.sin s)
private def outward (s : ℝ) := (Real.cos s, Real.sin s)

private theorem circle_normal : NormalCurve (2 * Real.pi) circle outward := by
  have ds (s : ℝ) : deriv circle s = (-Real.sin s, Real.cos s) :=
    (((Real.hasDerivAt_cos s).const_add 2).prodMk (Real.hasDerivAt_sin s)).deriv
  refine ⟨Real.two_pi_pos, fun s => by simp [circle], fun s => ?_, fun s => ?_,
    ?_, fun s => by simp [outward], fun s => ?_, fun s => ?_, fun s => ?_⟩
  · exact (analyticAt_const.fun_add Real.analyticAt_cos).prod Real.analyticAt_sin
  · simp [lengthSq, ds, Real.sin_sq_add_cos_sq]
  · intro s r e
    simp [circle] at e
    have eq : Real.cos (s - r) = 1 := by
      rw [Real.cos_sub, e.1, e.2, ← sq, ← sq, add_comm, Real.sin_sq_add_cos_sq]
    obtain ⟨k, hk⟩ := (Real.cos_eq_one_iff _).mp eq
    exact ⟨k, hk.symm⟩
  · exact Real.analyticAt_cos.prod Real.analyticAt_sin
  · exact Real.cos_sq_add_sin_sq s
  · rw [ds]
    simp only [outward]
    ring

private theorem quotient (b : PlaneArgs) (r : b.1.1 ≠ 0) :
    AnalyticAt ℝ (fun a : PlaneArgs => a.2.2.1 / a.1.1) b :=
  (analyticAt_fst.comp (analyticAt_snd.comp analyticAt_snd)).fun_div
    (analyticAt_fst.comp analyticAt_fst) r

/-- X317 REVIEW §4 and M313 b29c4f6. Centre (2,0), radius 1, Δ*ψ = 0, ψ = 0, ∂ₙψ = ρ. -/
theorem circularVacuum :
    ∃ U ψ, CurveSolution circle outward (fun a => a.2.2.1 / a.1.1)
      (fun _ => 0) (fun s => (circle s).1) U ψ ∧ ∀ y ∈ U, 0 < y.1 := by
  have r (s : ℝ) : 0 < (circle s).1 := by
    change 0 < 2 + Real.cos s
    linarith [Real.neg_one_le_cos s]
  have d : CurveData (2 * Real.pi) circle outward (fun a => a.2.2.1 / a.1.1)
      (fun _ => 0) (fun s => (circle s).1) :=
    ⟨circle_normal, fun _ => rfl, fun s => by rw [circle_normal.periodic s],
    fun _ => analyticAt_const, fun s => analyticAt_fst.comp (circle_normal.analytic s),
    fun s => quotient _ (r s).ne'⟩
  obtain ⟨U, ψ, c, h, _⟩ := solve r isOpen_univ (Set.mem_univ _) d
  exact ⟨U, ψ, c, fun y hy => (h y hy).1⟩

/-- M186 review/shell.md, lines 22–30. Assume the closed analytic meridian and
analytic profiles from its construction. Orient ν along the prescribed gradient. -/
theorem unitStrength {L : ℝ} {γ ν : ℝ → ℝ × ℝ} (C : NormalCurve L γ ν)
    (P a : ℝ → ℝ) (hp : AnalyticAt ℝ P 0) (ha : AnalyticAt ℝ a 0)
    (r : ∀ s, 0 < (γ s).1) (gap : ∀ s, a 0 < (γ s).1 ^ 2) :
    let H : PlaneArgs → ℝ := fun b =>
      b.2.2.1 / b.1.1 - b.1.1 ^ 2 * P b.2.1 - deriv a b.2.1 / 2
    let h := fun s => Real.sqrt ((γ s).1 ^ 2 - a 0)
    ∃ U ψ, CurveSolution γ ν H (fun _ => 0) h U ψ ∧
      (∀ y ∈ U, 0 < y.1 ∧ AnalyticAt ℝ P (ψ y) ∧ AnalyticAt ℝ a (ψ y)) ∧
      ∀ s φ, CurveSolutionAt γ ν H (fun _ => 0) h s φ → ψ =ᶠ[𝓝 (γ s)] φ := by
  dsimp only
  have op : IsOpen ({x | AnalyticAt ℝ P x} ∩ {x | AnalyticAt ℝ a x}) :=
    (isOpen_analyticAt ℝ P).inter (isOpen_analyticAt ℝ a)
  apply solve r op ⟨hp, ha⟩
  refine ⟨C, fun _ => rfl, fun s => by rw [C.periodic s], fun _ => analyticAt_const, ?_, ?_⟩
  · intro s
    have h : AnalyticAt ℝ (fun x => (γ x).1 ^ 2 - a 0) s :=
      ((analyticAt_fst.comp (C.analytic s)).fun_pow 2).fun_sub analyticAt_const
    exact (h.contDiffAt.sqrt (sub_pos.mpr (gap s)).ne').analyticAt
  · intro s
    have rhs (b : PlaneArgs) (hr : b.1.1 ≠ 0) (hz : b.2.1 = 0) :
        AnalyticAt ℝ (fun b : PlaneArgs =>
          b.2.2.1 / b.1.1 - b.1.1 ^ 2 * P b.2.1 - deriv a b.2.1 / 2) b := by
      have R : AnalyticAt ℝ (fun x : PlaneArgs => x.1.1) b := analyticAt_fst.comp analyticAt_fst
      have z : AnalyticAt ℝ (fun x : PlaneArgs => x.2.1) b := analyticAt_fst.comp analyticAt_snd
      exact ((quotient b hr).fun_sub ((R.fun_pow 2).fun_mul (hp.comp_of_eq z hz))).fun_sub
        (ha.deriv.comp_of_eq z hz).div_const
    exact rhs _ (r s).ne' rfl

end

end QS.CK.Fit
