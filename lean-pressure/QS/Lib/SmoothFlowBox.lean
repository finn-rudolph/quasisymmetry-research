module

public import QS.Lib.SmoothFlowProps
public import Mathlib.Analysis.Calculus.FDeriv.Prod
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Comp
import Mathlib.Analysis.Calculus.FDeriv.Linear
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.Deriv.Comp
import Mathlib.Analysis.Calculus.Deriv.Prod

/-! Lane M198. The flow box (general ODE theory), the analytic core of a local product of an
orbit and a section.

`flow_box`: near `p ∈ Ω`, a smooth field `W` has a smooth local flow `φ` such that for every
continuous linear `L : F →L[ℝ] E` the map `X (t, v) = φ (t, p + L v)` has strict derivative
`(s, v) ↦ s • W p + L v` at `(0, 0)`. When this derivative is invertible (`L` parametrizes a
complement of `W p`), Mathlib's inverse function theorem (`HasStrictFDerivAt.toPartialHomeomorph`)
makes `X` a local diffeomorphism, and `IsFlow.add_time` gives `X (t + s, v) = φ (s, X (t, v))`. -/

@[expose] public section

namespace QS.SmoothFlow

open Set Metric Filter
open scoped Topology ContDiff

universe u

variable {E : Type u} [NormedAddCommGroup E] [NormedSpace ℝ E]

/-- The derivative of a flow at a point of time `0`: `(s, v) ↦ s • W x + v`. -/
theorem fderiv_flow_zero [FiniteDimensional ℝ E] {Ω : Set E} (hΩ : IsOpen Ω) {W : E → E}
    (hW : ContDiffOn ℝ ∞ W Ω) {φ : ℝ × E → E} {a b : ℝ} {N : Set E} (hN : IsOpen N)
    (hab : (0 : ℝ) ∈ Ioo a b) (hφ : IsFlow W Ω φ a b N) {x : E} (hx : x ∈ N) :
    HasStrictFDerivAt φ (((1 : ℝ →L[ℝ] ℝ).smulRight (W x)).coprod (ContinuousLinearMap.id ℝ E))
      (0, x) := by
  have hU : IsOpen (Ioo a b ×ˢ N) := isOpen_Ioo.prod hN
  have hsm : ContDiffOn ℝ ∞ φ (Ioo a b ×ˢ N) := contDiffOn_infty_of_isFlow hΩ hW hN hab hφ
  have hat : ContDiffAt ℝ ∞ φ (0, x) := hsm.contDiffAt (hU.mem_nhds ⟨hab, hx⟩)
  have hstrict := hat.hasStrictFDerivAt_fderiv (by simp)
  convert hstrict using 1
  set D := fderiv ℝ φ (0, x)
  have hD : HasFDerivAt φ D (0, x) := hstrict.hasFDerivAt
  -- the time direction
  have ht : D (1, 0) = W x := by
    have h1 : HasDerivAt (fun t => φ (t, x)) (D (1, 0)) 0 := by
      have hpath : HasDerivAt (fun t : ℝ => (t, x)) ((1 : ℝ), (0 : E)) 0 :=
        HasDerivAt.prodMk (hasDerivAt_id' 0) (hasDerivAt_const 0 x)
      have := hD.comp_hasDerivAt (0 : ℝ) hpath
      simpa [Function.comp_def] using this
    have h2 := ((hφ x hx).2 0 hab).2
    rw [(hφ x hx).1] at h2
    exact h1.unique h2
  -- the space direction
  have hs : ∀ v : E, D (0, v) = v := by
    intro v
    have hg : HasFDerivAt (fun y : E => ((0 : ℝ), y)) ((0 : E →L[ℝ] ℝ).prod (ContinuousLinearMap.id ℝ E)) x :=
      (hasFDerivAt_const (0 : ℝ) x).prodMk (hasFDerivAt_id x)
    have h1 : HasFDerivAt (fun y => φ (0, y)) (D.comp ((0 : E →L[ℝ] ℝ).prod
        (ContinuousLinearMap.id ℝ E))) x := hD.comp x hg
    have heq : (fun y => φ (0, y)) =ᶠ[𝓝 x] id :=
      Filter.eventually_of_mem (hN.mem_nhds hx) fun y hy => (hφ y hy).1
    have h2 : HasFDerivAt (fun y => φ (0, y)) (ContinuousLinearMap.id ℝ E) x :=
      (hasFDerivAt_id x).congr_of_eventuallyEq heq
    have := congrArg (fun T : E →L[ℝ] E => T v) (h1.unique h2)
    simpa using this
  refine ContinuousLinearMap.ext fun q => ?_
  obtain ⟨s, v⟩ := q
  have hq : ((s, v) : ℝ × E) = s • ((1 : ℝ), (0 : E)) + ((0 : ℝ), v) := by
    ext <;> simp
  calc (((1 : ℝ →L[ℝ] ℝ).smulRight (W x)).coprod (ContinuousLinearMap.id ℝ E)) (s, v)
      = s • W x + v := by simp
    _ = D (s, v) := by rw [hq, map_add, map_smul, ht, hs]

/-- **Flow box.** -/
theorem flow_box [FiniteDimensional ℝ E] {Ω : Set E} (hΩ : IsOpen Ω) {W : E → E}
    (hW : ContDiffOn ℝ ∞ W Ω) {p : E} (hp : p ∈ Ω) :
    ∃ ε > 0, ∃ r > 0, ∃ φ : ℝ × E → E, IsFlow W Ω φ (-ε) ε (ball p r) ∧
      ContDiffOn ℝ ∞ φ (Ioo (-ε) ε ×ˢ ball p r) ∧
      ∀ {F : Type u} [NormedAddCommGroup F] [NormedSpace ℝ F] (L : F →L[ℝ] E),
        HasStrictFDerivAt (fun q : ℝ × F => φ (q.1, p + L q.2))
          (((1 : ℝ →L[ℝ] ℝ).smulRight (W p)).coprod L) (0, 0) := by
  obtain ⟨ε, hε, r, hr, φ, hφ, -⟩ := exists_local_flow_contDiff 0 hΩ hW hp
  have hab : (0 : ℝ) ∈ Ioo (-ε) ε := ⟨by linarith, hε⟩
  refine ⟨ε, hε, r, hr, φ, hφ, contDiffOn_infty_of_isFlow hΩ hW isOpen_ball hab hφ, ?_⟩
  intro F _ _ L
  have h0 := fderiv_flow_zero hΩ hW isOpen_ball hab hφ (mem_ball_self hr)
  have hg : HasStrictFDerivAt (fun q : ℝ × F => (q.1, p + L q.2))
      ((ContinuousLinearMap.fst ℝ ℝ F).prod (L.comp (ContinuousLinearMap.snd ℝ ℝ F)))
      ((0 : ℝ), (0 : F)) :=
    hasStrictFDerivAt_fst.prodMk
      (((L.hasStrictFDerivAt.comp ((0 : ℝ), (0 : F)) hasStrictFDerivAt_snd)).const_add p)
  have h0' : HasStrictFDerivAt φ
      (((1 : ℝ →L[ℝ] ℝ).smulRight (W p)).coprod (ContinuousLinearMap.id ℝ E))
      ((fun q : ℝ × F => (q.1, p + L q.2)) ((0 : ℝ), (0 : F))) := by
    simpa using h0
  have hcomp := h0'.comp ((0 : ℝ), (0 : F)) hg
  have hD : (((1 : ℝ →L[ℝ] ℝ).smulRight (W p)).coprod (ContinuousLinearMap.id ℝ E)).comp
      ((ContinuousLinearMap.fst ℝ ℝ F).prod (L.comp (ContinuousLinearMap.snd ℝ ℝ F))) =
      ((1 : ℝ →L[ℝ] ℝ).smulRight (W p)).coprod L :=
    ContinuousLinearMap.ext fun q => by simp
  rw [hD] at hcomp
  exact hcomp
