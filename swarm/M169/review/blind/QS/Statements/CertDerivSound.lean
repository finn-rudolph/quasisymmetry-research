module

public import QS.Defs.CertCheck
public import Mathlib.RingTheory.Derivation.Basic

@[expose] public section

namespace QS

open Cert

def CertDerivSound : Prop :=
  ∀ (B k : ℕ) (comps : List (ℕ × CPoly)) (P Q : CPoly), checkDeriv B k comps P Q = true →
    ∀ (A : Type) [CommRing A] (x : ℕ → A) (δ : Derivation ℤ A A),
      (∀ c ∈ comps, eval x c.2 = mono x (dropVar B c.1) * δ (x c.1)) →
      (∀ j, j ∉ comps.map Prod.fst → δ (x j) = 0) →
      eval x Q = mono x B * δ (eval x P) - (k : A) * eval x P * δ (mono x B)

end QS
