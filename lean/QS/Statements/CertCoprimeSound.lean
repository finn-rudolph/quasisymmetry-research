module

public import QS.Defs.CertElim
public import Mathlib.RingTheory.Coprime.Basic
public import Mathlib.Algebra.Polynomial.Eval.Defs
public import Mathlib.Algebra.Field.Rat
public import Mathlib.Data.Int.Cast.Lemmas

@[expose] public section

namespace QS

open Cert

/-- `lean/statements/CertElimDet.md`, statement 2 (inventory kind 7, gcd mod p with the leading coefficient as
guard; M173's closing, `swarm/M173/result.md` §3, and the stored factorization of `swarm/M173/REVIEW.md` verdict 6).
If the coprimality check passes, then `P₁ = G₁ S₁` and `P₂ = G₂ S₂` in `ℤ[X]` (`P_i` the eliminants at
`x₀ = X`) and `S₁`, `S₂` are coprime in `ℚ[X]`. -/
def CertCoprimeSound : Prop :=
  ∀ c : CoprimeCert, coprimeCheck c = true →
    elimEval (fun _ => (Polynomial.X : Polynomial ℤ)) c.P1 = upoly c.G1 * upoly c.S1 ∧
      elimEval (fun _ => (Polynomial.X : Polynomial ℤ)) c.P2 = upoly c.G2 * upoly c.S2 ∧
      IsCoprime ((upoly c.S1).map (Int.castRingHom ℚ)) ((upoly c.S2).map (Int.castRingHom ℚ))

end QS
