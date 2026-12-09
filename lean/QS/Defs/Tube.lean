module

public import QS.Defs.Profile
public import Mathlib.Data.Finset.NatAntidiagonal
public import Mathlib.Data.Nat.Choose.Basic
public import Mathlib.Data.Nat.Factorial.Basic

/-! The tube around a curve with a frame, and the Taylor coefficients of a function along its fibres.
For a curve `σ` and two vector functions `e₁`, `e₂` along it (in every use a positively oriented parallel frame,
`QS/Defs/Frames.lean`), the tube map is `Φ(s, y) = σ(s) + y₁ e₁(s) + y₂ e₂(s)`, and `ζ = y₁ + i y₂`. The fibre
coefficient `f_ab(s)` of a real function `f` is the coefficient of `ζ^a ζ̄^b` in the Taylor polynomial at `y = 0` of
`y ↦ f(Φ(s, y))`; the part of degree `m` of `f` is `f_m = ∑_{a+b=m} f_ab ζ^a ζ̄^b`. The multipole `c_n` of a
potential `χ` is twice its coefficient of `ζ̄^n`.
Source: `swarm/M145/hierarchy.md` §1 (Level `n`), §2 (the tube, Jets); `swarm/M156/composition.tex` §1 (Axis data);
`rounds/R19/formalization_plan/definitions.md` #11; English text `lean/statements/GenuineRows.md`, Definitions. -/

@[expose] public section

namespace QS

noncomputable section

/-- The tube map `Φ(s, y) = σ(s) + y₁ e₁(s) + y₂ e₂(s)`, for `y = (y₁, y₂)`. -/
def tube (σ e₁ e₂ : ℝ → E3) (s : ℝ) (y : ℝ × ℝ) : E3 := σ s + y.1 • e₁ s + y.2 • e₂ s

/-- The coefficient of `ζ^a ζ̄^b`, `ζ = y₁ + i y₂`, in the Taylor polynomial at `y = 0` of a real function `g` of
`y = (y₁, y₂)`: `(1 / (a! b!)) ∂_ζ^a ∂_ζ̄^b g(0)` with `∂_ζ = (∂₁ - i ∂₂)/2` and `∂_ζ̄ = (∂₁ + i ∂₂)/2`, that is
`(1 / (2^(a+b) a! b!)) ∑_{j ≤ a} ∑_{k ≤ b} C(a, j) C(b, k) (-i)^j i^k ∂₁^(a+b-j-k) ∂₂^(j+k) g(0)`.
The sums run over the pairs `p = (a - j, j)` and `q = (b - k, k)`. -/
def taylorCoeff (g : ℝ × ℝ → ℝ) (a b : ℕ) : ℂ :=
  (∑ p ∈ Finset.antidiagonal a, ∑ q ∈ Finset.antidiagonal b,
      (a.choose p.2 : ℂ) * (b.choose q.2 : ℂ) * (-Complex.I) ^ p.2 * Complex.I ^ q.2
        * ((partialFG g (p.1 + q.1) (p.2 + q.2) 0 : ℝ) : ℂ))
    / (2 ^ (a + b) * (a.factorial : ℂ) * (b.factorial : ℂ))

/-- The fibre coefficient `f_ab(s)` of the function `f` along the curve `σ` with the frame `(e₁, e₂)`: the
coefficient of `ζ^a ζ̄^b` in the Taylor polynomial at `y = 0` of `y ↦ f(Φ(s, y))`. -/
def fibreCoeff (f : E3 → ℝ) (σ e₁ e₂ : ℝ → E3) (s : ℝ) (a b : ℕ) : ℂ :=
  taylorCoeff (fun y => f (tube σ e₁ e₂ s y)) a b

/-- The multipole `c_n(s)` of the function `χ` along `σ` in the frame `(e₁, e₂)`: twice the coefficient of `ζ̄^n`.
So the part of degree `n` of `χ` is `P_n + (c_n ζ̄^n + c̄_n ζ^n)/2` with `P_n` divisible by `ζ ζ̄`. -/
def multipole (χ : E3 → ℝ) (σ e₁ e₂ : ℝ → E3) (n : ℕ) (s : ℝ) : ℂ := 2 * fibreCoeff χ σ e₁ e₂ s 0 n

end

end QS
