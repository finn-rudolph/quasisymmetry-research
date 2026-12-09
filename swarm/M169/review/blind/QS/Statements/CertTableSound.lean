module

public import QS.Defs.CertTable

@[expose] public section

namespace QS

open Cert

def CertTableSound : Prop :=
  ∀ (alph : List (ℕ × Bool)) (s : ℕ) (c : ℤ) (T : TStar.TermTable) (P : CPoly),
    checkTable alph s c T P = true →
    ∀ (A : Type) [CommRing A] (x : ℕ → A) (z : Fin 24 → A),
      (∀ (l : Fin 24) (j : ℕ), alph[(l : ℕ)]? = some (j, false) → z l = x j) →
      (∀ (l : Fin 24) (j : ℕ), alph[(l : ℕ)]? = some (j, true) → x j * z l = 1) →
      eval x P = (c : A) * mono x s * T.numerator z

end QS
