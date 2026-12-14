module

public import QS.Defs.Space
public import Mathlib.Analysis.Calculus.ContDiff.Defs
public import Mathlib.Analysis.Calculus.FDeriv.Basic
public import Mathlib.GroupTheory.Perm.Sign
public import Mathlib.Algebra.BigOperators.Intervals

/-! Lane M210. Formal Lie series of matrix fields (general, not about this project).

A sequence of matrix fields `Xₖ` on an open set `U ⊆ ℝ³` is a *Lie series* along a vector field
`B` if `X₀ = I` and `(k+1) Xₖ₊₁ = L Xₖ + Xₖ X₁` on `U`, with `L f = Df · B`. Formally
`P(t) = Σ tᵏ Xₖ` solves `∂ₜP = L P + P X₁`, as `DΦₜ` does for the flow `Φ` of `B` when
`X₁ = DB`.

* `formal_det` (open): if `tr X₁ = 0` then `det P(t) = 1` to all orders, in the solved form
  `tr Xₙ = −Σ σ₂(Xᵢ, Xₙ₋ᵢ) − Σ mixed(Xᵢ, Xⱼ, Xₙ₋ᵢ₋ⱼ)` (`n ≥ 1`). Proof: `d(t) = det P(t)` satisfies
  `∂ₜd = L d + tr(X₁) d`, coefficientwise `(n+1) dₙ₊₁ = L dₙ`, and `d₀ = 1`.
* `formal_skew` (open): if `Ω = X₁ − X₁ᵀ` satisfies `L Ω + Ω X₁ + X₁ᵀ Ω = 0` then
  `PᵀP' − P'ᵀP = Ω` to all orders, in the solved form `n (Xₙ − Xₙᵀ) = −Σ (n−i)(XᵢᵀXₙ₋ᵢ − Xₙ₋ᵢᵀXᵢ)`
  (`n ≥ 2`). Proof: `V = PᵀP' − P'ᵀP` satisfies `∂ₜV = L V + V X₁ + X₁ᵀ V` (from `∂ₜ²P = L P' + P' X₁`).

Both are checked exactly for `n ≤ 4` with an arbitrary polynomial `B` and `X₁`
(`swarm/M210/check_formal.py`). -/

public section

namespace QS.MagneticTime

open Finset
open scoped ContDiff

/-- The polarized second invariant `σ₂(X, Y) = (tr X · tr Y − tr(XY)) / 2`. -/
@[expose] noncomputable def sigma2 (X Y : Fin 3 → Fin 3 → ℝ) : ℝ :=
  ((∑ a, ∑ b, X a a * Y b b) - ∑ a, ∑ c, X a c * Y c a) / 2

/-- The mixed determinant with row 0 from `X`, row 1 from `Y`, row 2 from `Z`. Summed over all
ordered triples of indices adding to `n` it is the `tⁿ` coefficient of `det (Σ tᵏ Xₖ)`. -/
@[expose] def mixedDet (X Y Z : Fin 3 → Fin 3 → ℝ) : ℝ :=
  ∑ σ : Equiv.Perm (Fin 3), ((Equiv.Perm.sign σ : ℤ) : ℝ) * (X 0 (σ 0) * Y 1 (σ 1) * Z 2 (σ 2))

/-- `Xₖ` is the formal Lie series of `X₁` along `B` on the open set `U`:
`X₀ = I`, `(k+1) Xₖ₊₁ = L Xₖ + Xₖ X₁` with `L f (y) = Df(y) (B y)`. -/
structure IsLieSeries (U : Set E3) (B : E3 → E3) (X : ℕ → E3 → Fin 3 → Fin 3 → ℝ) : Prop where
  isOpen : IsOpen U
  smooth : ∀ k a b, ContDiffOn ℝ ∞ (fun y => X k y a b) U
  zero : ∀ y ∈ U, ∀ a b, X 0 y a b = if a = b then 1 else 0
  succ : ∀ k, ∀ y ∈ U, ∀ a b, ((k + 1 : ℕ) : ℝ) * X (k + 1) y a b =
    fderiv ℝ (fun z => X k z a b) y (B y) + ∑ c, X k y a c * X 1 y c b

/-- **Formal Liouville theorem** (open): `tr X₁ = 0` gives `det (Σ tᵏ Xₖ) = 1` to all orders. -/
theorem formal_det {U : Set E3} {B : E3 → E3} {X : ℕ → E3 → Fin 3 → Fin 3 → ℝ}
    (hX : IsLieSeries U B X) (htr : ∀ y ∈ U, ∑ a, X 1 y a a = 0) {n : ℕ} (hn : 1 ≤ n)
    {y : E3} (hy : y ∈ U) :
    ∑ a, X n y a a =
      -(∑ i ∈ Ioo 0 n, sigma2 (X i y) (X (n - i) y)) -
        ∑ i ∈ Ioo 0 n, ∑ j ∈ Ioo 0 (n - i), mixedDet (X i y) (X j y) (X (n - i - j) y) := sorry

/-- **Formal vorticity invariant** (open): transport of `Ω = X₁ − X₁ᵀ` gives
`PᵀP' − P'ᵀP = Ω` to all orders. -/
theorem formal_skew {U : Set E3} {B : E3 → E3} {X : ℕ → E3 → Fin 3 → Fin 3 → ℝ}
    (hX : IsLieSeries U B X)
    (hΩ : ∀ y ∈ U, ∀ a b, fderiv ℝ (fun z => X 1 z a b - X 1 z b a) y (B y) +
      ∑ c, ((X 1 y a c - X 1 y c a) * X 1 y c b + X 1 y c a * (X 1 y c b - X 1 y b c)) = 0)
    {n : ℕ} (hn : 2 ≤ n) {y : E3} (hy : y ∈ U) (a b : Fin 3) :
    (n : ℝ) * (X n y a b - X n y b a) =
      -∑ i ∈ Ioo 0 n, ((n - i : ℕ) : ℝ) *
        ∑ c, (X i y c a * X (n - i) y c b - X (n - i) y c a * X i y c b) := sorry

end QS.MagneticTime
