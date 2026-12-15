module

public import QS.Defs.DiskTransport

/-! Lane M254. The jet theorem for transported functions on the tube (X162/disk §2), in the
abstract form used by companion 18. -/

namespace QS
namespace DiskRadial

open BoozerDisk Real Set
open scoped ContDiff

/-- **Open (X162/disk §2).** A smooth function on the tube `ψ < δ`, `2πg`-periodic in `l`,
transported by `∂_l + ω(ψ) R`, with zero angular and zero longitudinal mean, has radial jets
that are real trigonometric polynomials with one global family of oscillating pairs at rate
`m ω(0)`. Either it is flat and every pair vanishes, or `g ω` is a fixed nonzero rational `p/h`
on an initial interval `[0, δ₀)` and only multiples of `h` occur as frequencies. -/
public theorem transported_pairs {δ g : ℝ} {sp : ℝ → ℝ} {f : ℝ × ℝ × ℝ → ℝ}
    (hδ : 0 < δ) (hg : 0 < g) (hsp : ContDiffOn ℝ ∞ sp (Ico 0 δ))
    (hw : ∀ h ∈ Ico 0 δ, g * sp h ≠ 0) (hf : IsTransported δ g sp f) :
    ∃ c : TransportPairs, c.IsPeriodicFamily (sp 0) (2 * π * g) ∧
      (∀ (j : ℕ) (l θ : ℝ), radialJet f j l θ =
        ∑ m ∈ Finset.Icc 1 j, (c.a j m l * cos (m * θ) + c.b j m l * sin (m * θ))) ∧
      ((Flat f ∧ ∀ j m : ℕ, c.AbsentOn univ j m) ∨
       (¬Flat f ∧ ∃ (p : ℤ) (h : ℕ) (δ₀ : ℝ), IsReducedSpeed (g * sp 0) p h ∧ 0 < δ₀ ∧
          δ₀ ≤ δ ∧ (∀ t ∈ Ico 0 δ₀, g * sp t = g * sp 0) ∧
          ∀ j m : ℕ, ¬h ∣ m → c.AbsentOn univ j m)) := sorry

end DiskRadial
end QS
