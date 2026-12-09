module

public import QS.Defs.CertTable

@[expose] public section

namespace QS

open Cert

/-- `lean/statements/CertSound.md`, statement 3 (sources as for `QS.CertSumSound`; the tables:
`QS/Defs/TStarTerms.lean`). If the table check accepts the alphabet map `alph`, the code `s`, the integer
`c`, the table `T` and the polynomial `P`, then at letter values `z` that agree with `x` (a letter of variable
`j` is `x j`, an inverse letter of `j` is an inverse of `x j`), `P` is `c * mono s` times the numerator of `T`. -/
def CertTableSound : Prop :=
  ∀ (alph : List (ℕ × Bool)) (s : ℕ) (c : ℤ) (T : TStar.TermTable) (P : CPoly),
    checkTable alph s c T P = true →
    ∀ (A : Type) [CommRing A] (x : ℕ → A) (z : Fin 24 → A),
      (∀ (l : Fin 24) (j : ℕ), alph[(l : ℕ)]? = some (j, false) → z l = x j) →
      (∀ (l : Fin 24) (j : ℕ), alph[(l : ℕ)]? = some (j, true) → x j * z l = 1) →
      eval x P = (c : A) * mono x s * T.numerator z

end QS
