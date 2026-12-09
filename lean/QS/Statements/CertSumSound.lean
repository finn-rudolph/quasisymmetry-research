module

public import QS.Defs.CertCheck

@[expose] public section

namespace QS

open Cert

/-- `lean/statements/CertSound.md`, statement 1 (sources: `swarm/M167/result.md` §7 and `swarm/M167/REVIEW.md`,
Errors 1; the format: `swarm/M169/design.md`). If the sum check accepts the pairs `(q, X)`, then the sum of
the products `q * X` is zero in every commutative ring at every point: the identity of integer polynomials. -/
def CertSumSound : Prop :=
  ∀ cs : List (CPoly × CPoly), checkSum cs = true →
    ∀ (A : Type) [CommRing A] (x : ℕ → A), (cs.map fun c => eval x c.1 * eval x c.2).sum = 0

end QS
