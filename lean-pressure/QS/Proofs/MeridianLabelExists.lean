module

public import QS.Proofs.MeridianLabelPlanar
public import QS.Proofs.MeridianLabelSeries
public import Mathlib.Analysis.Complex.Basic
public import Mathlib.Topology.Algebra.InfiniteSum.Basic

/-! Lane M236. Existence of the meridian label: convergence and evaluation of the formal label.

The formal label `coef` of `MeridianLabelSeries` solves X154 (88), `k = 2`, coefficientwise in
`ζ^a ζ̄^b`, `ζ = x + i y` (`resid_coef`), is symmetric (`coef_symm`) and is normalized,
`v = ζ ζ̄ + O₃ = x² + y² + O₃` (`coef_low`). Two steps remain, each a separate lemma:

* **Convergence** (`coef_bound`): `|coef a b| ≤ K M^(a+b)`. This is X154's majorant argument
  (`swarm/X154/finite_control.md`, "Convergence"; `swarm/X154/REVIEW.md` §6).
* **Evaluation** (`isPlanarLabel_of_formal`): a symmetric real coefficient array with a geometric
  bound that solves the recurrence coefficientwise and has the normalization gives a smooth planar
  label `v = Σ c a b Re(ζ^a ζ̄^b)` on a small ball. This is termwise differentiation and
  multiplication of absolutely convergent double power series.

`exists_planarLabel` combines them, and `exists_meridian` transports the planar label to the
meridian coordinates `(t, z) = (R², z)` by `IsPlanarLabel.meridian`. -/

public section

namespace QS.MeridianLabel

open scoped ContDiff

/-- `ζ = x + i y`. -/
def zeta (p : ℝ × ℝ) : ℂ := ⟨p.1, p.2⟩

/-- The real function of a coefficient array in the basis `ζ^a ζ̄^b`. -/
noncomputable def evalSeries (c : ℕ → ℕ → ℝ) (p : ℝ × ℝ) : ℝ :=
  ∑' ab : ℕ × ℕ, c ab.1 ab.2 * (zeta p ^ ab.1 * (starRingEnd ℂ) (zeta p) ^ ab.2).re

/-- The radius of the ball on which the series is evaluated. -/
noncomputable def evalRadius (M : ℝ) : ℝ := min (1 / (4 * M)) (1 / 2)

/-- **Open: convergence of the formal label** (X154 (89), majorant). In degree `m = a + b ≥ 3`,
`8 (ab + m - 1) w a b` equals minus the lower-degree part of the residual (`resid_split`); the
diagonal bounds the derivative costs `(2a-1)(b+1)`, `(a+1)(b+1)` of the residual up to a constant,
and the per-degree `ℓ¹` sums of `|w|` then satisfy a scalar quadratic majorant inequality with no
linear term at the origin, whose solution is geometric. -/
theorem coef_bound : ∃ K M : ℝ, 0 < M ∧ ∀ a b : ℕ, |coef a b| ≤ K * M ^ (a + b) := sorry

/-- **Open: evaluation of a convergent formal label.** A symmetric real array `c` with
`|c a b| ≤ K M^(a+b)` solving X154 (88), `k = 2`, coefficientwise, with `c = ζ ζ̄ + O₃`, gives the
planar label `v = Σ c a b Re(ζ^a ζ̄^b)` on the ball of radius `min (1/(4M)) (1/2)` about the core.
On that ball `|ζ| ≤ √2 ‖p‖ < 1/(2M)`, so the series and its termwise derivatives converge
absolutely and uniformly; `v` is real analytic, `v² = Σ (cmul c c) ζ^a ζ̄^b` (Cauchy product; `c`
symmetric makes the series real), and `(1 + x) Δ(v²) - ∂ₓ(v²) - 16 (1 + x)³ v =
Σ resid c a b ζ^a ζ̄^b = 0`, by `x = (ζ + ζ̄)/2`, `Δ = 4 ∂∂̄`, `∂ₓ = ∂ + ∂̄`. -/
theorem isPlanarLabel_of_formal {c : ℕ → ℕ → ℝ} (hres : ∀ a b, resid c a b = 0)
    (hsym : IsSymm c)
    (hlow : c 0 0 = 0 ∧ c 1 0 = 0 ∧ c 0 1 = 0 ∧ c 2 0 = 0 ∧ c 1 1 = 1 ∧ c 0 2 = 0)
    {K M : ℝ} (hM : 0 < M) (hb : ∀ a b : ℕ, |c a b| ≤ K * M ^ (a + b)) :
    IsPlanarLabel (Metric.ball 0 (evalRadius M)) (evalSeries c) := sorry

/-- **The planar label exists**: X154 (87) at `k = 2` in the planar coordinates. -/
theorem exists_planarLabel : ∃ (U : Set (ℝ × ℝ)) (v : ℝ × ℝ → ℝ), IsPlanarLabel U v := by
  obtain ⟨K, M, hM, hb⟩ := coef_bound
  exact ⟨_, _, isPlanarLabel_of_formal resid_coef coef_symm coef_low hM hb⟩

/-- **The meridian label exists**: every field of `QS.ZeroMomentExample.IsMeridianLabel`, for
`f (t, z) = v (√t - 1, z)`. -/
theorem exists_meridian : ∃ (D : Set (ℝ × ℝ)) (f : ℝ × ℝ → ℝ),
    IsOpen D ∧ ((1 : ℝ), (0 : ℝ)) ∈ D ∧ (∀ p ∈ D, 0 < p.1) ∧ ContDiffOn ℝ ∞ f D ∧
    (∀ p ∈ D, 4 * p.1 * fderiv ℝ (fderiv ℝ fun r => f r ^ 2) p (1, 0) (1, 0) +
      fderiv ℝ (fderiv ℝ fun r => f r ^ 2) p (0, 1) (0, 1) = 16 * p.1 * f p) ∧
    f (1, 0) = 0 ∧ fderiv ℝ f (1, 0) = 0 ∧
    (∀ a b : ℝ × ℝ, fderiv ℝ (fderiv ℝ f) (1, 0) a b = a.1 * b.1 / 2 + 2 * (a.2 * b.2)) := by
  obtain ⟨U, v, h⟩ := exists_planarLabel
  exact ⟨_, _, h.meridian⟩

end QS.MeridianLabel
