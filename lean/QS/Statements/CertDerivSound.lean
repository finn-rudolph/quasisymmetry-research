module

public import QS.Defs.CertCheck
public import Mathlib.RingTheory.Derivation.Basic

@[expose] public section

namespace QS

open Cert

/-- `lean/statements/CertSound.md`, statement 2 (sources as for `QS.CertSumSound`). If the derivation check
accepts `B, k`, the components `comps` and `P, Q`, then for every derivation `δ` of a commutative ring whose
value at each listed variable `j` is given by its component (`eval F = mono (B ⊖ j) * δ (x j)`) and which
kills every other variable, `Q` is `β δ P - k P δ β` with `β = mono B`: the derivative of the Laurent
polynomial `β^(-k) P`, stored one depth higher. -/
def CertDerivSound : Prop :=
  ∀ (B k : ℕ) (comps : List (ℕ × CPoly)) (P Q : CPoly), checkDeriv B k comps P Q = true →
    ∀ (A : Type) [CommRing A] (x : ℕ → A) (δ : Derivation ℤ A A),
      (∀ c ∈ comps, eval x c.2 = mono x (dropVar B c.1) * δ (x c.1)) →
      (∀ j, j ∉ comps.map Prod.fst → δ (x j) = 0) →
      eval x Q = mono x B * δ (eval x P) - (k : A) * eval x P * δ (mono x B)

end QS
