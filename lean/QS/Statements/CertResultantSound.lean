module

public import QS.Defs.CertElim
public import Mathlib.RingTheory.Polynomial.Resultant.Basic

@[expose] public section

namespace QS

open Cert

/-- `lean/statements/CertElimDet.md`, statement 1 (inventory kind 7; M173's stored form, `swarm/M173/result.md` §3,
with `swarm/M173/REVIEW.md` verdicts 6, 7, E5). If a stored resultant passes the head check and the check at every
point of its grid, then in every commutative ring at every point the resultant in `U` with the formal degrees of
`f` and `g` (the array lengths minus one) is the content times the eliminant. -/
def CertResultantSound : Prop :=
  ∀ c : ResCert, resHead c = true → (∀ w ∈ resPoints c, resAt c w = true) →
    ∀ (A : Type) [CommRing A] (x : ℕ → A),
      Polynomial.resultant (upolyOver x c.f) (upolyOver x c.g) (c.f.length - 1) (c.g.length - 1) =
        (c.content : A) * elimEval x c.elim

end QS
