module

public import QS.Defs.AngularAction
public import QS.Defs.RotationMatch

/-! The open geometric step of companion 32 (lane M240): near every point of the band over an
interval of zero phase speed, the generator `K` is a rotation field.

Source: S6 lines 662–730 (`rounds/R22/strategy/strategy.tex`), ACCEPTED in Q5 §§3a–b
(`rounds/R22/strategy/REVIEW.md`), with the independent check in `review/moments.md`.
With `a = 0` on `D`: `F K = c B` for a constant `c ≠ 0` and `dp = 0` (proved in
`ResonantBandPairing.lean` from 03), so `curl B = λ B` with `B λ = 0` and the time-`2π|c|` map of
`B / F` is the identity with its differential. With `f = log |B|`, `T = B/|B|`, `∇_T T = ∇f = k N`
(`k > 0`: `df` is transported along `T`, a closed orbit is not straight), `L = T × N`,
`x = k'/k`, `y = τ - λ/2`, `b = k²`, `E = x² + y² + b/4`, the bracket identities give
`V λ = 4 E'` and `D E = S'` along each orbit, hence `E' = S' = 0` and `∮ y / b = 0`; on `x² + y² > 0`
the quantity `b H` is constant, and integrating `x' = -b/4 + H y` gives a contradiction. Thus
`x = y = 0`, each orbit has constant curvature and torsion `λ/2`, closure gives `τ = λ = 0`, and
`∇L = 0`, a fixed projected centre and constant `e^f / k` give `B = c' ∇φ` about one line near each
point, so `K = (c/F) B` is a constant multiple of one rotation field there.

The conclusion here is weaker than the source's: only local, with any `e` (not unit, any sign).
`ResonantBandGlue.lean` makes the line global on the band over `D`, and `ResonantBandFlow.lean`
derives `‖e‖ = 1` from the exact stabilizer `2πℤ`. -/

public section

namespace QS.ResonantBand

/-- **Open (named) lemma.** S6 662–730, Q5 §3b: on the band over an open interval of zero
phase speed, the generator is near every point some rotation field `e × (y - o)`. -/
theorem local_rotation : ∀ (V : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ),
    IsRegularBand V B p s I → HasAngularLeaves V B s I →
      ∀ (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ),
        IsRegularAngularAction V B s I Φ K Ψ A a →
          ∀ D : Set ℝ, IsBandInterval I D → (∀ t ∈ D, a t = 0) →
            ∀ x ∈ V, s x ∈ D → ∃ o e : E3, K =ᶠ[nhds x] rotationField o e := sorry

end QS.ResonantBand
