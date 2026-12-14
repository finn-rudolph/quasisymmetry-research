module

public import QS.Defs.ActionAverage
public import QS.Defs.RotationMatch
public import QS.Proofs.NonzeroJoinGeometry
import QS.Lib.FrenetCross
import QS.Lib.Vector3
import Mathlib.Analysis.Calculus.VectorField
import Mathlib.Analysis.InnerProductSpace.Calculus

/-! The local Cauchy assertion of S6 lines 563–614 (Q5 §5c.1–3) for companion 33
(`statements/NonzeroPairingJoin.md`), and its input for `v = K - R`.

`local_cauchy` is the one analytic step of 33 that is not formalized here: the normalized
variation system, the Carleman estimate with the weight `φ = -r + b r² - ε|x|²`, the magnetic
integration by parts and the absorption. It is stated for a general solenoidal `v` whose strain
against `B` is a transported multiple of `ds`, as in S6 line 560. The hypotheses are those of 33
(band, angular leaves, action), so 03 is available inside its proof for `𝓛_K B♭ = -h_s ds`.
The geometric guards `κ > 0` and `L ⋔ {s = const}` of S6 are the single condition
`⟪B × ∇F, ∇s⟫ ≠ 0` at the point: `∇p ∥ ∇s` on the band, so `⟪B × ∇𝓗, ∇s⟫ = ½ ⟪B × ∇F, ∇s⟫`
with `𝓗 = p + F/2` and `∇𝓗 = (B·∇)B`, whose part across `B` is `Fκ N`.

`strain_sub_rotation` gives the strain hypothesis for `K - R` with `h = h_s`, from 03,
`[K, B] = 0` and skew symmetry of the derivative of `R`. -/

public section

namespace QS

namespace NonzeroJoin

open Filter Topology Set
open scoped ContDiff

/-- **Local Cauchy assertion** (S6 lines 563–614, Q5 §5c.1–3, ACCEPTED there).
On a regular band with angular leaves and a regular angular action, let `v` be a smooth
solenoidal field whose strain against `B` is a transported multiple of `ds`:
`⟪Dv(B), w⟫ + ⟪B, Dv(w)⟫ = -h ds(w)` with `B h = 0`. At a point with `A ≠ 0` and
`⟪B × ∇F, ∇s⟫ ≠ 0`, if `v` vanishes on one side `s < s(x₀)` or `s > s(x₀)` near the point,
then near the point `v` is the multiple `(⟪B, v⟫ / A) K` of the generator.

OPEN (not formalized): the proof is the Carleman argument of S6, which needs the weighted
`L²` estimates `(eq:car)`, `(eq:bint)` for compactly supported functions, the normalized
system `(eq:normalized)`, the Laplacian bound `(eq:ulap)` and the absorption with a cutoff. -/
theorem local_cauchy {V : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ}
    (band : IsRegularBand V B p s I) (angles : HasAngularLeaves V B s I)
    {Φ : ℝ → E3 → E3} {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ}
    (act : IsRegularAngularAction V B s I Φ K Ψ A a)
    {v : E3 → E3} {h : E3 → ℝ} (hv : ContDiffOn ℝ ∞ v V)
    (hdiv : ∀ x ∈ V, divergence v x = 0)
    (hh : ContDiffOn ℝ ∞ h V) (htransport : ∀ x ∈ V, fderiv ℝ h x (B x) = 0)
    (hstrain : ∀ x ∈ V, ∀ w : E3,
      inner ℝ (fderiv ℝ v x (B x)) w + inner ℝ (B x) (fderiv ℝ v x w) =
        -h x * fderiv ℝ s x w)
    {x₀ : E3} (hx₀ : x₀ ∈ V) (hA : A (s x₀) ≠ 0)
    (hQ : inner ℝ (cross (B x₀) (gradient (strengthSq B) x₀)) (gradient s x₀) ≠ 0)
    (hside : (∀ᶠ x in 𝓝 x₀, s x < s x₀ → v x = 0) ∨ (∀ᶠ x in 𝓝 x₀, s x₀ < s x → v x = 0)) :
    ∀ᶠ x in 𝓝 x₀, A (s x) • v x = inner ℝ (B x) (v x) • K x := sorry

/-- The cross product with a fixed vector is skew. -/
theorem inner_cross_skew (e b w : E3) :
    inner ℝ (cross e b) w + inner ℝ b (cross e w) = 0 := by
  simp only [inner_eq_sum3, cross_apply_zero, cross_apply_one, cross_apply_two]
  ring

/-- The strain of `K - R` against `B` is `-h_s ds`: by `[K, B] = 0` it is `𝓛_K B♭`, which is
`-h_s ds` by 03, and `R` is a Killing field. -/
theorem strain_sub_rotation {V : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ}
    (band : IsRegularBand V B p s I)
    {Φ : ℝ → E3 → E3} {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ}
    (act : IsRegularAngularAction V B s I Φ K Ψ A a)
    (defect : HasRegularDefect V B p s Φ K Ψ a) (o e : E3) :
    ∀ x ∈ V, ∀ w : E3,
      inner ℝ (fderiv ℝ (fun y => K y - rotationField o e y) x (B x)) w +
        inner ℝ (B x) (fderiv ℝ (fun y => K y - rotationField o e y) x w) =
      -labelDefect B s Φ a x * fderiv ℝ s x w := by
  intro x hx w
  have hV := band.label.isOpen
  have hKd : DifferentiableAt ℝ K x :=
    (act.action.generator_smooth.differentiableOn (by simp)).differentiableAt (hV.mem_nhds hx)
  have hd : fderiv ℝ (fun y => K y - rotationField o e y) x = fderiv ℝ K x - crossLeftCLM e := by
    rw [fderiv_fun_sub hKd (hasFDerivAt_rotationField o e x).differentiableAt,
      (hasFDerivAt_rotationField o e x).fderiv]
  have hcomm : fderiv ℝ K x (B x) = fderiv ℝ B x (K x) := by
    have := act.commute x hx
    rw [VectorField.lieBracket_eq] at this
    exact (sub_eq_zero.mp this).symm
  have hlie := defect.label_lie_eq x hx w
  simp only [lieMagneticForm] at hlie
  have hskew := inner_cross_skew e (B x) w
  rw [hd, ContinuousLinearMap.sub_apply, ContinuousLinearMap.sub_apply, crossLeftCLM_apply,
    crossLeftCLM_apply, inner_sub_left, inner_sub_right, hcomm]
  linarith

/-- `K - R` is smooth on the band. -/
theorem contDiffOn_sub_rotation {V : Set E3} {Φ : ℝ → E3 → E3} {K : E3 → E3}
    (act : IsFreeCircleAction V Φ K) (o e : E3) :
    ContDiffOn ℝ ∞ (fun y => K y - rotationField o e y) V :=
  act.generator_smooth.sub (contDiff_rotationField o e).contDiffOn

/-- `K - R` is solenoidal on the band. -/
theorem divergence_sub_rotation {V : Set E3} (hV : IsOpen V) {Φ : ℝ → E3 → E3}
    {K : E3 → E3} (act : IsFreeCircleAction V Φ K) (hdivK : ∀ x ∈ V, divergence K x = 0)
    (o e : E3) : ∀ x ∈ V, divergence (fun y => K y - rotationField o e y) x = 0 := by
  intro x hx
  have hKd : DifferentiableAt ℝ K x :=
    (act.generator_smooth.differentiableOn (by simp)).differentiableAt (hV.mem_nhds hx)
  rw [divergence_sub hKd (hasFDerivAt_rotationField o e x).differentiableAt, hdivK x hx,
    divergence_rotationField, sub_zero]

end NonzeroJoin

end QS
