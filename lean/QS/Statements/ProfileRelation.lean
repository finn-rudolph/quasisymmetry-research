module

public import QS.Defs.Levels

@[expose] public section

namespace QS

/-- The profile relation: `swarm/M145/hierarchy.md` §1, (2) (= `swarm/M156/composition.tex` §1, "the profile
relation of M145 §1, (2): `h_G = G L_F + h L_G`, which is `div B = 0` in the box").
A profile `(U, h, w)` of a `C^∞` curl-free and divergence-free field around a nonempty vacuum arc satisfies
`∂_G h = G ∂_F L + h ∂_G L`, `L = log(w / w(1, 0))`, to infinite order at `(1, 0)`. -/
def ProfileRelation : Prop :=
  ∀ (N : Set E3) (B : E3 → E3) (σ : ℝ → E3) (a b : ℝ), IsVacuumArc N B σ (Set.Ioo a b) → a < b →
    ∀ (U : Set E3) (h w : ℝ × ℝ → ℝ), IsProfile B U h w → σ '' Set.Ioo a b ⊆ U →
      IsFormalProfile h w

end QS
