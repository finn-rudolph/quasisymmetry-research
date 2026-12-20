module

public import QS.Defs.IsodynamicSlabs
public import QS.Defs.IsodynamicModes

/-! Lane M318, Proposition B (`statements/IsodynamicJoinFixedModes.md`). The analytic core,
open as one named lemma: M181 §4 for a reference that carries A4's inputs. The reduction of
the frozen statement (any adapted reference) to this one is proved in
`QS/Proofs/IsodynamicJoinFixedModes.lean`. -/

public section

namespace QS.IsoFixedModes

variable {d : IsoJoin} {α : ℝ → ℝ} {U : Set E3} {c : ℝ}

/-- **Open: Proposition B for a reference with A4's inputs** (M181 §4, M280 B4.4 §5).
Hypotheses: the common setting and isodynamic join (`d.Valid`), nonzero pairing, the central
value `c`, an adapted reference `(α, U)` (so `α c = A t₀ ≠ 0` by `Adapted.actual`), and the
A4 inputs of `IsoJoin.Inputs` for this reference on both sides for all small radii.
Conclusion: Proposition B's bound for this reference, without the containment conjunct.

Steps of M181 §4: the rows (B0) for the modes of `y, d, u, e = Pd, h, s₀ = Xu` modulo errors
`err = C_τ F^{2-τ}` (A4's `strain`, `transport`, `scalars`); Lemma 4 (two points with
`|J| ≥ c` and `|κ(ℓ₁) - κ(ℓ₂)| ≥ c 𝔥₀`, from M181 Lemma 2 or from `∮ TΛ = 0` at order ≥ 2);
(M1) `u` from the `Pe` row (B6) and the transport (B7); (M2) `h` from the period of `s₀` and of
`h`, solving a quadratic inequality, which costs `(err S)^{1/2} = O(F^{3/2-τ})`; (M3) `𝔥₀ S`
from (B6) at the two points; (M4) the combination; Gronwall for the four `X`-rows from the join.
At `F = 0` all five modes vanish. -/
theorem core (ok : d.Valid) (hA : d.A d.t₀ ≠ 0) (hc : d.Center c) (ha : d.Adapted α U)
    (hin : ∃ r₀ > 0, ∀ r ∈ Set.Ioc 0 r₀, ∀ σ : ℝ, (σ = 1 ∨ σ = -1) → d.Inputs α U c r σ) :
    ∃ r₀ > 0, ∀ r ∈ Set.Ioc 0 r₀, ∀ σ : ℝ, (σ = 1 ∨ σ = -1) → ∀ n : ℤ, n ≠ 0 →
      ∀ τ > (0 : ℝ), ∃ C > (0 : ℝ), ∃ ε₀ > 0, ∀ ε ∈ Set.Ioc 0 ε₀,
        ∀ x ∈ d.slab c r σ ε,
          let F := d.amplitude c r σ ε
          d.modeSize α x n ≤ if F = 0 then 0 else C * F ^ ((3 : ℝ) / 2 - τ) := sorry

end QS.IsoFixedModes
