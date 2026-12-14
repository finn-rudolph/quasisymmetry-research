module

public import QS.Defs.RankOneRows
public import QS.Proofs.RankTransverseLaw

/-! Lane M231. The two local steps of 13 (`statements/TransverseKernelRigidity.md`)
that remain open. Both are local on an open interval of positive state norm
`G = p² + T² > 0`, with the six post-solve rows of `TransverseRowsOn` and the tilt
law there; neither uses the period. They are the moving and the constant-curvature
halves of X157/algebraic.md with poles.md, bounded.md, fast.md and linear.md
(X157/transverse step 2 and step 5, X157/REVIEW §2 "Algebraic norm and constant
curvature" and "Poles and periodicity" items 1–4).

Inputs needed by a proof, in order:
1. the exact reduction of the rows `R₂₀, R₃₂, R₃₀, R₄₃` of `QS.Defs.RankOneRows` to
   the four corrected equations `[Q]₄ = 0, [C]₅ = 0, [M]₄ + 6KD₄ + 2E_P = 0,
   [N]₇ − 12K²XD₄/5 − 2K(X+2p)E_P/5 = 0` of X157/disk (2), with `D₄ = H₄₀` in V,
   `E_P = P(3 − 2b₂₀)/4`, `b₂₀ = e/4`, `b₁₁ = j/3` (certificate: X157/vcheck.py,
   transcript vcheck.txt; the recurrence itself against X157/disk.py: X177/compare.py);
2. analyticity of the polar flow on `G > 0` (pivots `8G/3`, `−G`) and the algebraic
   closure of the germ (X157/algebraic.md);
3. the pole analysis (X157/poles.md, fast.md, linear.md, bounded.md), with the raw
   rows `R₄₂, R₄₀` for the bounded tests and `D₄ = H₄₀ ≥ 0`, `H₅₀ = 0` if `D₄ = 0`. -/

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

/-- Open: X157/transverse step 2 with algebraic.md, poles.md, bounded.md, fast.md,
linear.md and the exact reduction of the rows (X157/vcheck.py). -/
theorem movingLaw : MovingLaw := sorry

/-- Open: X157/algebraic.md §Constant curvature with the finite-place argument of
poles.md, and the same row reduction. -/
theorem constantState : ConstantState := sorry

end QS.RankTransverse
