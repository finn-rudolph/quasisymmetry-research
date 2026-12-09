module

public import QS.Defs.Pairs
public import QS.Defs.AxisData
public import QS.Defs.Profile

@[expose] public section

namespace QS

open scoped ContDiff

open TStar

/-- Arcs without quadrupole: `swarm/M156/composition.tex` §1, (C6), and its use in §5; graph [8af2d63b]
(`swarm/X73/zero_quadrupole.md`); `statements/N_proof_nodes.md` §3, (L6); for the data of a C^∞ pair.
English text `lean/statements/QZero.md`.
Along an arc of the curve of a C^∞ pair, with `|B| = 1` and `Q = 0` on it, in a parallel frame and with a profile
around it: `t = 1/(K K̄)` and `a = g/K` are constant on the arc. -/
def QZero : Prop :=
  ∀ (γ : ℝ → E3) (N : Set E3) (B u : E3 → E3), IsPair ∞ γ N B u →
    ∀ (σ : ℝ → E3) (a b : ℝ), IsAxisArc γ B σ (Set.Ioo a b) →
      ∀ e₁ e₂ : ℝ → E3, IsBishopFrameOn σ e₁ e₂ (Set.Ioo a b) →
        ∀ (U : Set E3) (h w : ℝ × ℝ → ℝ), IsProfile B U h w → σ '' Set.Ioo a b ⊆ U →
          (∀ s ∈ Set.Ioo a b, quadrupole B σ e₁ e₂ s = 0) →
            ∀ s ∈ Set.Ioo a b, ∀ s' ∈ Set.Ioo a b,
              frameQuotient B σ e₁ e₂ s Coord.t = frameQuotient B σ e₁ e₂ s' Coord.t ∧
              frameQuotient B σ e₁ e₂ s Coord.a = frameQuotient B σ e₁ e₂ s' Coord.a

end QS
