module

public import QS.Defs.CertTable

@[expose] public section

namespace QS.Cert

/-- Decode the word table with the given bias and integer multiplier, set coordinate
`j` to one in each decoded monomial, and compare the sum with the stored polynomial. -/
noncomputable def checkTableAtOne (alph : List (ℕ × Bool)) (s : ℕ) (c : ℤ)
    (T : TStar.TermTable) (j : ℕ) (P : CPoly) : Bool :=
  Option.rec (motive := fun _ => Bool) false
    (fun ps => isNil (addP (sumAll (ps.map fun q => q.map fun t =>
      (t.1, Nat.sub t.2 (Nat.mul (digit t.2 j) (Nat.pow 256 j))))) (negP P)))
    (tableTerms alph s c T.chunks)

end QS.Cert
