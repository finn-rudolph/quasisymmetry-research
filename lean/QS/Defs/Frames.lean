module

public import QS.Defs.Curves
public import Mathlib.Analysis.Complex.Basic

/-! Curves in `E3` parametrized by arclength: parallel (Bishop) frames, the complex curvature in such a frame, and
the Frenet data (curvature, principal normal, binormal, torsion). A curve is a map `σ : ℝ → E3` together with a set
`I` of parameters, open in every use (an open interval for an arc, all of `ℝ` for a closed curve); only the
behaviour of `σ` near the points of `I` enters. Throughout `T = σ'` is the unit tangent and `'` the derivative in
the arclength parameter `s`. A frame is not constructed here: it is quantified with its defining properties
(`IsBishopFrameOn`), and its existence and uniqueness up to a constant rotation are theorems.
Source: `swarm/M156/composition.tex` §1, Axis data; `swarm/M126/lane/result.md` §1 (Frenet convention) and §4.1. -/

@[expose] public section

namespace QS

noncomputable section

/-- `σ` is parametrized by arclength on the parameter set `I`: `|σ'(s)| = 1` for `s ∈ I`. (Then `σ` is
differentiable at every point of `I`, since `deriv` is `0` where the derivative does not exist.) -/
def IsUnitSpeedOn (σ : ℝ → E3) (I : Set ℝ) : Prop := ∀ s ∈ I, ‖deriv σ s‖ = 1

/-- `(T, e₁, e₂)`, with `T = σ'`, is a positively oriented parallel (Bishop) frame along the arclength-parametrized
curve `σ` on the parameter set `I`: at every `s ∈ I`, `T` is a unit vector and differentiable, `e₁` is a unit
vector orthogonal to `T`, `e₂ = T × e₁`, and `e₁' = -⟨T', e₁⟩ T`, `e₂' = -⟨T', e₂⟩ T`.
So `(T, e₁, e₂)` is orthonormal with `T × e₁ = e₂`, and `e₁'`, `e₂'` are multiples of `T`. -/
structure IsBishopFrameOn (σ e₁ e₂ : ℝ → E3) (I : Set ℝ) : Prop where
  unitSpeed : IsUnitSpeedOn σ I
  differentiableAt_T : ∀ s ∈ I, DifferentiableAt ℝ (deriv σ) s
  norm_e₁ : ∀ s ∈ I, ‖e₁ s‖ = 1
  inner_T_e₁ : ∀ s ∈ I, inner ℝ (deriv σ s) (e₁ s) = 0
  e₂_eq : ∀ s ∈ I, e₂ s = cross (deriv σ s) (e₁ s)
  hasDerivAt_e₁ : ∀ s ∈ I, HasDerivAt e₁ (-(inner ℝ (deriv (deriv σ) s) (e₁ s)) • deriv σ s) s
  hasDerivAt_e₂ : ∀ s ∈ I, HasDerivAt e₂ (-(inner ℝ (deriv (deriv σ) s) (e₂ s)) • deriv σ s) s

/-- The complex curvature `K = κ₁ + i κ₂` of the curve `σ` in the frame `(e₁, e₂)`, where
`κ₁ = ⟨T', e₁⟩` and `κ₂ = ⟨T', e₂⟩`; so `T' = κ₁ e₁ + κ₂ e₂` for a Bishop frame. -/
def complexCurvature (σ e₁ e₂ : ℝ → E3) (s : ℝ) : ℂ :=
  ⟨inner ℝ (deriv (deriv σ) s) (e₁ s), inner ℝ (deriv (deriv σ) s) (e₂ s)⟩

/-- The curvature `κ = |T'|` of the arclength-parametrized curve `σ`. -/
def curvature (σ : ℝ → E3) (s : ℝ) : ℝ := ‖deriv (deriv σ) s‖

/-- The principal normal `n = T'/κ` of the arclength-parametrized curve `σ`, where `κ > 0`. -/
def frenetNormal (σ : ℝ → E3) (s : ℝ) : E3 := (curvature σ s)⁻¹ • deriv (deriv σ) s

/-- The binormal `m = T × n` of the arclength-parametrized curve `σ`, where `κ > 0`. -/
def frenetBinormal (σ : ℝ → E3) (s : ℝ) : E3 := cross (deriv σ s) (frenetNormal σ s)

/-- The torsion `τ = ⟨n', m⟩` of the arclength-parametrized curve `σ`, where `κ > 0`; the Frenet equations are
`T' = κ n`, `n' = -κ T + τ m`, `m' = -τ n`. -/
def torsion (σ : ℝ → E3) (s : ℝ) : ℝ := inner ℝ (deriv (frenetNormal σ) s) (frenetBinormal σ s)

end

end QS
