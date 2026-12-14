module

public import QS.Defs.RankOneRows
public import QS.Proofs.RankTransverseLaw

/-! Lane M231. The local steps of 13 (`statements/TransverseKernelRigidity.md`) on an
open interval of positive state norm `G = p² + T² > 0`, with the six post-solve rows
of `TransverseRowsOn` and the tilt law there. None uses the period.

* `MovingLaw`, `ConstantState`: the weakest forms the assembly needs
  (`RankTransverseMain.rigidity_of`).
* `MovingInvariants`, `ConstantInvariants`: the forms in which X157 proves them
  (bounded.md §"Global use of (B)" and linear.md; algebraic.md §Constant curvature).
  `RankTransverseInvariant` derives the first pair from the second. -/

@[expose] public section

namespace QS.RankTransverse

open Set RankOne

/-- X157/transverse step 2: on a moving arc of positive state norm the orbit is
algebraic, and `(DK)²` is affine in `K` (bounded.md (3)) or a polynomial of degree at
most three with a repeated root (linear.md). Only the weakest form needed is asked
for: a law on **some** nonempty open subinterval. A germ argument at one point gives
it; X157 gives the law on the whole arc. -/
def MovingLaw : Prop :=
  ∀ (d : Data) (a b : ℝ), a < b → d.c.InV → d.RegularOn univ → d.RiccatiOn (Ioo a b) →
    d.TransverseRowsOn (Ioo a b) → (∀ l ∈ Ioo a b, 0 < d.G l) →
    (∀ l ∈ Ioo a b, deriv d.K l ≠ 0) →
    ∃ c e : ℝ, c < e ∧ Ioo c e ⊆ Ioo a b ∧
      ∃ F : ℝ → ℝ, CubicLaw F ∧ ∀ l ∈ Ioo c e, deriv d.K l ^ 2 = F (d.K l)

/-- X157/algebraic.md §Constant curvature: on an arc of constant curvature and
positive state norm, `G`, `p`, `T`, `X` are constant; in particular the torsion
`τ = I + T − 1/K` is constant. Only the weakest form needed is asked for: `Dτ`
vanishes at **some** point of the arc. -/
def ConstantState : Prop :=
  ∀ (d : Data) (a b : ℝ), a < b → d.c.InV → d.RegularOn univ → d.RiccatiOn (Ioo a b) →
    d.TransverseRowsOn (Ioo a b) → (∀ l ∈ Ioo a b, 0 < d.G l) →
    (∀ l ∈ Ioo a b, deriv d.k l = 0) → ∃ l ∈ Ioo a b, deriv d.τ l = 0

/-- X157's form of the moving step: on some subarc of a moving arc of positive state
norm, either `r₀ = KX² + 1/K` and `Z₀ = KXp + T` are constant (bounded.md, global
use of (B)), or `(DK)²` is a cubic in `K` with a repeated root (linear.md). -/
def MovingInvariants : Prop :=
  ∀ (d : Data) (a b : ℝ), a < b → d.c.InV → d.RegularOn univ → d.RiccatiOn (Ioo a b) →
    d.TransverseRowsOn (Ioo a b) → (∀ l ∈ Ioo a b, 0 < d.G l) →
    (∀ l ∈ Ioo a b, deriv d.K l ≠ 0) →
    ∃ c e : ℝ, c < e ∧ Ioo c e ⊆ Ioo a b ∧
      ((∃ r₀ Z₀ : ℝ, ∀ l ∈ Ioo c e,
          d.K l * d.X l ^ 2 + 1 / d.K l = r₀ ∧ d.K l * d.X l * d.pD l + d.T l = Z₀) ∨
        ∃ r α β : ℝ, ∀ l ∈ Ioo c e, deriv d.K l ^ 2 = (d.K l - r) ^ 2 * (α * d.K l + β))

/-- X157/algebraic.md §Constant curvature, in the form proved there: on some subarc
of an arc of constant curvature and positive state norm, `T = τ − I + 1/K` is
constant (X157: `G`, `p`, `T`, `X` are constant on the whole germ). -/
def ConstantInvariants : Prop :=
  ∀ (d : Data) (a b : ℝ), a < b → d.c.InV → d.RegularOn univ → d.RiccatiOn (Ioo a b) →
    d.TransverseRowsOn (Ioo a b) → (∀ l ∈ Ioo a b, 0 < d.G l) →
    (∀ l ∈ Ioo a b, deriv d.k l = 0) →
    ∃ c e : ℝ, c < e ∧ Ioo c e ⊆ Ioo a b ∧ ∃ T₀ : ℝ, ∀ l ∈ Ioo c e, d.T l = T₀

end QS.RankTransverse
