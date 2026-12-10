module

public import QS.Defs.Places
public import Mathlib.Algebra.MvPolynomial.Derivation
public import Mathlib.Algebra.MvPolynomial.Rename

@[expose] public section

namespace QS

open TStar

def PlaceRegular : Prop :=
  ∀ (k : Constants ℂ) (I : Ideal ChartRing), I.IsPrime → IsDStable k I →
    ∀ (F' : Type) [Field F'] [Algebra ℂ F'] [Algebra (FunctionField I) F']
      [IsScalarTower ℂ (FunctionField I) F'] [Module.Finite (FunctionField I) F']
      (δ : Derivation ℂ F' F'), IsInduced k I δ →
      ∀ ν : AddValuation F' (WithTop ℤ), IsPlace ν → IsDRegular ν δ →
      ∀ τ : F', 0 < ν τ → ν τ ≠ ⊤ → ν τ ≤ ν (δ τ) →
        (∀ (n : ℕ) (f : F'), (n : WithTop ℤ) ≤ ν f → (n : WithTop ℤ) ≤ ν (δ f)) ∧
        (∀ (n : ℕ) (g : F'), 0 ≤ ν g → ∃ h : F', 0 ≤ ν h ∧ δ (τ ^ n * g) = τ ^ n * h) ∧
        ∀ K₀ : Subring F', (∀ a ∈ K₀, a ≠ 0 → ν a = 0) → (∀ a ∈ K₀, δ a = 0) →
        ∀ (r : ℕ) (y : Fin r → F'), (∀ i, 0 ≤ ν (y i)) →
        ∀ Λ : MvPolynomial (Option (Fin r × ℕ)) K₀,
          let ev : MvPolynomial (Option (Fin r × ℕ)) K₀ → F' :=
            MvPolynomial.eval₂ K₀.subtype
              (fun o => o.elim τ (fun ij => (⇑δ)^[ij.2] (y ij.1)))
          let dA : MvPolynomial (Option (Fin r × ℕ)) K₀ →
              MvPolynomial (Option (Fin r × ℕ)) K₀ :=
            MvPolynomial.mkDerivation K₀ (fun o => o.elim (MvPolynomial.X none * Λ)
              (fun ij => MvPolynomial.X (some (ij.1, ij.2 + 1))))
          δ τ = τ * ev Λ →
          (∀ P : MvPolynomial (Option (Fin r × ℕ)) K₀,
            0 ≤ ν (ev P) ∧ ev (dA P) = δ (ev P)) ∧
          ∀ (Q : MvPolynomial (Fin r × ℕ) K₀) (P' : MvPolynomial (Option (Fin r × ℕ)) K₀),
            ev (MvPolynomial.rename some Q + MvPolynomial.X none * P') = 0 →
            0 < ν (ev (MvPolynomial.rename some Q))

end QS
