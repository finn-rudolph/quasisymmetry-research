module

public import QS.Lib.CauchyKovalevskaya
public import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Analysis.Analytic.Constructions
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Prod
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv

namespace QS.CK

/-- The wave equation uₜₜ = uₛₛ with both Cauchy data nonconstant. The travelling wave
sin(s + t) verifies the hypotheses and solves the problem independently of CK. -/
public theorem wave_witness :
    let F : Args → ℝ := fun a => a.2.2.2.2
    let u : ℝ × ℝ → ℝ := fun q => Real.sin (q.2 + q.1)
    Data (2 * Real.pi) F Real.sin Real.cos ∧
    Solution F Real.sin Real.cos 1 u ∧ PeriodicOnStrip (2 * Real.pi) 1 u := by
  dsimp only
  refine ⟨⟨Real.two_pi_pos, Real.sin_periodic, Real.cos_periodic,
    fun _ => Real.analyticAt_sin, fun _ => Real.analyticAt_cos, fun _ _ _ _ _ => rfl, ?_⟩,
    ⟨one_pos, ?_, ?_, ?_, ?_⟩, ?_⟩
  · intro s
    exact analyticAt_snd.comp (analyticAt_snd.comp (analyticAt_snd.comp analyticAt_snd))
  · intro q _
    exact Real.analyticAt_sin.comp (analyticAt_snd.fun_add analyticAt_fst)
  · intro q _
    have du (x : ℝ × ℝ) := (hasFDerivAt_snd (𝕜 := ℝ) (p := x)).fun_add hasFDerivAt_fst
    have dt : d₁ (fun x => Real.sin (x.2 + x.1)) = fun x => Real.cos (x.2 + x.1) := by
      funext x
      simp [d₁, (du x).sin.fderiv]
    have ds : d₂ (fun x => Real.sin (x.2 + x.1)) = fun x => Real.cos (x.2 + x.1) := by
      funext x
      simp [d₂, (du x).sin.fderiv]
    simp only [jet, dt, ds]
    simp [d₁, d₂, (du q).cos.fderiv]
  · intro s
    simp
  · intro s
    have du := (hasFDerivAt_snd (𝕜 := ℝ) (p := ((0, s) : ℝ × ℝ))).fun_add hasFDerivAt_fst
    simp [d₁, du.sin.fderiv]
  · intro t _ s
    simp [add_right_comm s (2 * Real.pi) t]

end QS.CK
