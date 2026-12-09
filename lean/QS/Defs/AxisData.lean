module

public import QS.Defs.Frames
public import QS.Defs.FieldFunctions
public import QS.Defs.TStarChart

/-! The axis data of a field `B` along an arc of a field line, in a Bishop frame: the quadrupole `Q`, the
function `g = K' + 2 K̄ Q`, and the frame quotient `P = (t, c, d, a, u, v, η)`, a curve in the chart of
`QS/Defs/TStarChart.lean`. Bars are complex conjugates. Conventions: `swarm/M156/composition.tex` §1 (Axis data,
(C3)(ii)) = `swarm/M126/lane/result.md` §4.1 (Lemma 4.1) = `swarm/M145/hierarchy.md` §2 (Dictionary):
with `x = σ(s) + y₁ e₁ + y₂ e₂` and `ζ = y₁ + i y₂`, the part of degree 2 in `y` of a potential `χ` of `B`
(`B = ∇χ`) at `σ(s)` is `q₂ = P₂ + ½ (Q ζ̄² + Q̄ ζ²)` with `P₂` a multiple of `ζ ζ̄`. -/

@[expose] public section

namespace QS

open TStar

noncomputable section

/-- `σ`, on the parameter set `I`, is an arc of the curve `γ` parametrized by arclength in the direction of `B`,
with `|B| = 1` on it: for `s ∈ I`, `σ s` is a point of the curve, `σ'(s) = B(σ s)` and `|B(σ s)| = 1`. -/
structure IsAxisArc (γ : ℝ → E3) (B : E3 → E3) (σ : ℝ → E3) (I : Set ℝ) : Prop where
  mem_range : ∀ s ∈ I, σ s ∈ Set.range γ
  hasDerivAt : ∀ s ∈ I, HasDerivAt σ (B (σ s)) s
  norm_B : ∀ s ∈ I, ‖B (σ s)‖ = 1

/-- The quadrupole `Q = c₂` of the field `B` at the point `σ s`, in the frame `(e₁, e₂)`:
`Q = ¼ (M₁₁ - M₂₂) + (i/4) (M₁₂ + M₂₁)` with `M_jk = ⟨DB(σ s) e_j, e_k⟩`.
It is the coefficient in `½ ⟨DB(σ s) y, y⟩ = p ζ ζ̄ + ½ (Q ζ̄² + Q̄ ζ²)` for `y = y₁ e₁ + y₂ e₂`, `ζ = y₁ + i y₂`.
For a curl-free field `M₁₂ = M₂₁` and `Q = ¼ (M₁₁ - M₂₂) + (i/2) M₁₂`. -/
def quadrupole (B : E3 → E3) (σ e₁ e₂ : ℝ → E3) (s : ℝ) : ℂ :=
  ⟨(inner ℝ (fderiv ℝ B (σ s) (e₁ s)) (e₁ s) - inner ℝ (fderiv ℝ B (σ s) (e₂ s)) (e₂ s)) / 4,
    (inner ℝ (fderiv ℝ B (σ s) (e₁ s)) (e₂ s) + inner ℝ (fderiv ℝ B (σ s) (e₂ s)) (e₁ s)) / 4⟩

/-- `g = K' + 2 K̄ Q`, with `K` the complex curvature of `σ` and `Q` the quadrupole of `B` in the frame
`(e₁, e₂)`. -/
def axisG (B : E3 → E3) (σ e₁ e₂ : ℝ → E3) (s : ℝ) : ℂ :=
  deriv (complexCurvature σ e₁ e₂) s
    + 2 * (starRingEnd ℂ) (complexCurvature σ e₁ e₂ s) * quadrupole B σ e₁ e₂ s

/-- The chart coordinates as functions of the jets of the axis data, with the barred symbols independent
(M156 (C3)(ii)): `t = 1/(K K̄)`, `c = Q K̄/K`, `d = Q̄ K/K̄`, `a = g/K`, `u = Q'/Q`, `v = Q̄'/Q̄`,
`η = ½ (Q''/Q - Q̄''/Q̄)`. The arguments are `K, K̄, g, Q, Q̄, Q', Q̄', Q'', Q̄''`. -/
def chartPoint (K Kb g Q Qb Q₁ Qb₁ Q₂ Qb₂ : ℂ) : Coord → ℂ
  | .t => 1 / (K * Kb)
  | .c => Q * Kb / K
  | .d => Qb * K / Kb
  | .a => g / K
  | .u => Q₁ / Q
  | .v => Qb₁ / Qb
  | .eta => (Q₂ / Q - Qb₂ / Qb) / 2

/-- The frame quotient `P(s) = (t, c, d, a, u, v, η)(s)` of the field `B` along `σ` in the frame `(e₁, e₂)`:
`chartPoint` at the axis data, the barred symbols being the complex conjugates (the derivative of `Q̄` is the
conjugate of `Q'`). It is a point of the chart `{t c d ≠ 0}` where `K ≠ 0` and `Q ≠ 0`. -/
def frameQuotient (B : E3 → E3) (σ e₁ e₂ : ℝ → E3) (s : ℝ) : Coord → ℂ :=
  chartPoint (complexCurvature σ e₁ e₂ s) ((starRingEnd ℂ) (complexCurvature σ e₁ e₂ s)) (axisG B σ e₁ e₂ s)
    (quadrupole B σ e₁ e₂ s) ((starRingEnd ℂ) (quadrupole B σ e₁ e₂ s))
    (deriv (quadrupole B σ e₁ e₂) s) ((starRingEnd ℂ) (deriv (quadrupole B σ e₁ e₂) s))
    (deriv (deriv (quadrupole B σ e₁ e₂)) s) ((starRingEnd ℂ) (deriv (deriv (quadrupole B σ e₁ e₂)) s))

/-- `φ` is the point `p` of the chart: the ℂ-algebra map from the chart ring `ℂ[t^±, c^±, d^±, a, u, v, η]` to `ℂ`
that sends each of the seven coordinates `ξ` to `p ξ` (evaluation at `p`). Such a map exists if and only if
`p t`, `p c`, `p d` are nonzero, and it is then unique; it is quantified in the statements. -/
def IsChartPoint (φ : ChartRing →ₐ[ℂ] ℂ) (p : Coord → ℂ) : Prop := ∀ i, φ (coord i) = p i

end

end QS
