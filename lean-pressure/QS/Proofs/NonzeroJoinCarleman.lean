module

public import QS.Defs.Space
public import Mathlib.Analysis.Calculus.ContDiff.Defs
public import Mathlib.Analysis.Calculus.Gradient.Basic
public import Mathlib.Order.Filter.Basic
public import Mathlib.Topology.Defs.Filter

/-! The unique continuation step of S6 lines 577–614 (Q5 §5c.2–3) for companion 33
(`statements/NonzeroPairingJoin.md`), as a statement about a normalized system alone.

No MHD hypothesis enters: only a smooth nowhere-zero solenoidal `B`, a smooth function `r`
constant along `B` (the label), a smooth `H` (total pressure `p + F/2` in the application) and a
field `U ⊥ B` satisfying the normalized variation system `(eq:normalized)` of S6,
`div U = ℓ₁(BU) + ℓ₀(U)` and `B²U = -∇⟪U, ∇H⟫ + M₁(BU) + M₀(U)`, with smooth coefficients.
The guard is that the binormal direction `B × ∇H` is transverse to the levels of `r`, written
`dH(∇r × B) ≠ 0`; it gives `κ > 0` and `L ⋔ {r = const}` in S6's notation. -/

public section

namespace QS

namespace NonzeroJoin

open Filter Topology
open scoped ContDiff

/-- **Carleman unique continuation for the normalized system** (S6 lines 577–614, Q5 §5c.2–3,
ACCEPTED there). If `U` vanishes on one side `r < r(x₀)` or `r > r(x₀)` near `x₀`, it vanishes
near `x₀`.

OPEN (not formalized). The proof in S6: write `u = ⟪U, ∇H⟫`, `Z₁ = BU`; the system gives
`|Δu| ≤ C(|j¹U| + |j¹Z₁|)` (divergence of the second equation, `B³U` from its derivative) and,
with `U = (u / |∇H^⊥|) N + z L` for the binormal `L ∝ B × ∇H`, `|L(j¹z)| ≤ C(|j²u| + |j¹U| + |j¹Z₁|)`.
With the weight `φ = -r + b r² - ε|x - x₀|²` on a small ball, the Carleman estimate for `Δ`
(`√(b/t) X_t(a) ≲ ‖Δa‖_*`), the transport estimate along `L` (`t‖a‖_* ≲ ‖La‖_*`) and the magnetic
estimate `‖Ba‖_*² ≲ ‖a‖_*‖B²a‖_* + t‖a‖_*²` (uses `div B = 0` and `Br = 0`) are absorbed after a
cutoff for `b` large and then `t → ∞`. -/
theorem carleman_unique_continuation {W : Set E3} (hW : IsOpen W) {B U : E3 → E3}
    {H r : E3 → ℝ} {ℓ₀ ℓ₁ : E3 → E3 →L[ℝ] ℝ} {M₀ M₁ : E3 → E3 →L[ℝ] E3}
    (hB : ContDiffOn ℝ ∞ B W) (hBne : ∀ x ∈ W, B x ≠ 0)
    (hdivB : ∀ x ∈ W, divergence B x = 0)
    (hH : ContDiffOn ℝ ∞ H W) (hr : ContDiffOn ℝ ∞ r W)
    (hBr : ∀ x ∈ W, fderiv ℝ r x (B x) = 0)
    (hU : ContDiffOn ℝ ∞ U W) (hℓ₀ : ContDiffOn ℝ ∞ ℓ₀ W) (hℓ₁ : ContDiffOn ℝ ∞ ℓ₁ W)
    (hM₀ : ContDiffOn ℝ ∞ M₀ W) (hM₁ : ContDiffOn ℝ ∞ M₁ W)
    (hperp : ∀ x ∈ W, inner ℝ (U x) (B x) = 0)
    (hdiv : ∀ x ∈ W, divergence U x = ℓ₁ x (fderiv ℝ U x (B x)) + ℓ₀ x (U x))
    (hsecond : ∀ x ∈ W, fderiv ℝ (fun y => fderiv ℝ U y (B y)) x (B x) =
      -gradient (fun y => inner ℝ (U y) (gradient H y)) x +
        M₁ x (fderiv ℝ U x (B x)) + M₀ x (U x))
    {x₀ : E3} (hx₀ : x₀ ∈ W) (hT : fderiv ℝ H x₀ (cross (gradient r x₀) (B x₀)) ≠ 0)
    (hside : (∀ᶠ x in 𝓝 x₀, r x < r x₀ → U x = 0) ∨ (∀ᶠ x in 𝓝 x₀, r x₀ < r x → U x = 0)) :
    ∀ᶠ x in 𝓝 x₀, U x = 0 := sorry

end NonzeroJoin

end QS
