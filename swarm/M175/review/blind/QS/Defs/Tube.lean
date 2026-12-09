module

public import QS.Defs.Profile
public import Mathlib.Data.Finset.NatAntidiagonal
public import Mathlib.Data.Nat.Choose.Basic
public import Mathlib.Data.Nat.Factorial.Basic

@[expose] public section

namespace QS

noncomputable section

def tube (σ e₁ e₂ : ℝ → E3) (s : ℝ) (y : ℝ × ℝ) : E3 := σ s + y.1 • e₁ s + y.2 • e₂ s

def taylorCoeff (g : ℝ × ℝ → ℝ) (a b : ℕ) : ℂ :=
  (∑ p ∈ Finset.antidiagonal a, ∑ q ∈ Finset.antidiagonal b,
      (a.choose p.2 : ℂ) * (b.choose q.2 : ℂ) * (-Complex.I) ^ p.2 * Complex.I ^ q.2
        * ((partialFG g (p.1 + q.1) (p.2 + q.2) 0 : ℝ) : ℂ))
    / (2 ^ (a + b) * (a.factorial : ℂ) * (b.factorial : ℂ))

def fibreCoeff (f : E3 → ℝ) (σ e₁ e₂ : ℝ → E3) (s : ℝ) (a b : ℕ) : ℂ :=
  taylorCoeff (fun y => f (tube σ e₁ e₂ s y)) a b

def multipole (χ : E3 → ℝ) (σ e₁ e₂ : ℝ → E3) (n : ℕ) (s : ℝ) : ℂ := 2 * fibreCoeff χ σ e₁ e₂ s 0 n

end

end QS
