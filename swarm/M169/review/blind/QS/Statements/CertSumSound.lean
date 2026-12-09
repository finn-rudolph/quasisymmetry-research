module

public import QS.Defs.CertCheck

@[expose] public section

namespace QS

open Cert

def CertSumSound : Prop :=
  ∀ cs : List (CPoly × CPoly), checkSum cs = true →
    ∀ (A : Type) [CommRing A] (x : ℕ → A), (cs.map fun c => eval x c.1 * eval x c.2).sum = 0

end QS
