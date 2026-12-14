module

public import QS.Defs.RankOneRows

/-! M232. The state variables and the undivided equations of companion 14
(`statements/BinormalMixedRigidity.md`, "To specify the reduction"; X157/lcurve (1); X177/result §14).

For data `d` in L: `w = k²`, `x = Dk/k`, `y = τ - I`, `m = -s`, `G = x² + y²`, `E = G + w/4`,
`S = x Dy - y Dx + (E + G) y`, `a = DS + (3e/2)(w m y - x)`, the right side `φ` of the equation for `Da`,
and `Q = 4 DE + 2 e w m`, which is `R₂₁` in L with `e ≠ 0` (`RankMixedRows.row21_eq`).
All are functions of arclength; `D` is `deriv`, meaningful on the open set of the hypotheses.

The two open steps of 14 are recorded here as propositions with exact hypotheses:
* `Row32Identity`: the identity of X177/result §14 (checked on free jets by X157/lpole.py `energy`)
  expressing the actual row `R₃₂` of `QS.RankOne.Data.row` through `Da - φ`, `Q` and `DQ`;
* `NoMovingArc`: X157/lproject, lsurface and lcurve ("This rules out even one moving arc"), on an open
  interval where `Dk` never vanishes, with the actual rows of 14. -/

@[expose] public section

namespace QS.RankMixed

open QS.RankOne

noncomputable section

variable (d : RankOne.Data)

/-- `w = k²`. -/
def w (l : ℝ) : ℝ := d.K l

/-- `x = Dk/k`. -/
def x (l : ℝ) : ℝ := d.L₀ l

/-- `y = τ - I`. -/
def y (l : ℝ) : ℝ := d.τ l - d.c.I

/-- `m = -s`. -/
def m (l : ℝ) : ℝ := -d.s l

/-- The squared state norm `G = x² + y²`. -/
def G (l : ℝ) : ℝ := x d l ^ 2 + y d l ^ 2

/-- `E = G + w/4`, the energy of 12. -/
def E (l : ℝ) : ℝ := G d l + w d l / 4

def S (l : ℝ) : ℝ := x d l * deriv (y d) l - y d l * deriv (x d) l + (E d l + G d l) * y d l

def a (l : ℝ) : ℝ := deriv (S d) l + 3 * d.c.e / 2 * (w d l * m d l * y d l - x d l)

/-- The right side of the undivided equation for `Da`, with `H₂₂, H₁₃, v = H₀₄` the ordinary quartic
coefficients of `x_d² y_d²`, `x_d y_d³`, `y_d⁴`. -/
def φ (l : ℝ) : ℝ :=
  w d l * (d.c.higher 2 2 / 2 + 3 * d.c.higher 1 3 * m d l / 2 + 3 * d.c.higher 0 4 * m d l ^ 2) +
    3 * d.c.higher 0 4 / w d l +
    d.c.e * (2 * w d l * y d l + w d l * (2 * d.c.I + d.c.P / 2 - 1 / 2) - d.c.I ^ 2 + G d l) / 4

/-- `Q = 4 DE + 2 e w m`, equal to `R₂₁` in L with `e ≠ 0`. -/
def Q (l : ℝ) : ℝ := 4 * deriv (E d) l + 2 * d.c.e * w d l * m d l

theorem E_eq_energy : E d = d.energy := rfl

/-- X177/result §14 and X157/lpole.py (function `energy`): on free jets in L with `d₃ = 0`, after the
prescription of `Df₂` by `R₂₀`,
`R₃₂ + 4(Da - φ) + 2 I DQ + (2y DQ - (2xy - Dy) Q)/3 = 0`.
Here it is stated for the actual rows of `QS.RankOne.Data.row` on an open set of smooth data with the tilt
law. The hypothesis `R₂₀ = 0` is included in case `R₃₂` contains `Df₂`; it holds in every use. -/
def Row32Identity : Prop :=
  ∀ (d : RankOne.Data) (J : Set ℝ), d.c.InL → d.c.e ≠ 0 → d.RegularOn J → d.RiccatiOn J →
    (∀ l ∈ J, d.row 2 0 l = 0) →
    ∀ l ∈ J, d.row 3 2 l + 4 * (deriv (a d) l - φ d l) + 2 * d.c.I * deriv (Q d) l +
      (2 * y d l * deriv (Q d) l - (2 * x d l * y d l - deriv (y d) l) * Q d l) / 3 = 0

/-- X157/lproject (projection lemma), lsurface (no surface) and lcurve ("A pole of `w` on a moving arc"):
there is no open arc on which `Dk ≠ 0` everywhere and the rows of 14 vanish. -/
def NoMovingArc : Prop :=
  ∀ (d : RankOne.Data) (a b : ℝ), a < b → d.c.InL → d.c.e ≠ 0 →
    d.RegularOn (Set.Ioo a b) → d.RiccatiOn (Set.Ioo a b) → d.MixedRowsOn (Set.Ioo a b) →
    (∀ l ∈ Set.Ioo a b, deriv d.k l ≠ 0) → False

end

end QS.RankMixed
