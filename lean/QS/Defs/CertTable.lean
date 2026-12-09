module

public import QS.Defs.CertCheck
public import QS.Defs.TStarTerms

/-! The bridge from X91's tables (`QS/Defs/TStarTerms.lean`: integer coefficients with words in 24 letters,
coded in bijective base 24) to certificate polynomials (`lean/statements/CertSound.md`, statement 3).
An alphabet map lists, for each letter, its variable and whether the letter is that variable's inverse. -/

@[expose] public section

namespace QS.Cert

noncomputable section

/-- The entry of letter `l` in the alphabet map, if there is one. -/
def lookup (alph : List (ℕ × Bool)) : ℕ → Option (ℕ × Bool) :=
  List.rec (motive := fun _ => ℕ → Option (ℕ × Bool)) (fun _ => none)
    (fun a _ r l => Nat.rec (motive := fun _ => Option (ℕ × Bool)) (some a) (fun n _ => r n) l) alph

/-- One letter applied to the code `acc`: add `256 ^ j` for a letter of variable `j` (its digit must be
below 255), subtract it for an inverse letter (its digit must be at least 1). `none` if the letter has no
entry or the digit would leave `0 … 255`. -/
def letterStep (alph : List (ℕ × Bool)) (l acc : ℕ) : Option ℕ :=
  Option.rec (motive := fun _ => Option ℕ) none
    (fun e => Bool.rec (motive := fun _ => Option ℕ)
      (bif Nat.beq (Nat.mod (Nat.div acc (Nat.pow 256 e.1)) 256) 255 then none
        else some (Nat.add acc (Nat.pow 256 e.1)))
      (bif Nat.beq (Nat.mod (Nat.div acc (Nat.pow 256 e.1)) 256) 0 then none
        else some (Nat.sub acc (Nat.pow 256 e.1)))
      e.2)
    (lookup alph l)

/-- Decode the word `w` (bijective base 24, as `QS.TStar.factors` reads it: the first letter is
`(w - 1) % 24`, the rest is the word `(w - 1) / 24`) into the code `acc`, with at most `n` letters. -/
def decodeN (alph : List (ℕ × Bool)) (n : ℕ) : ℕ → ℕ → Option ℕ :=
  Nat.rec (motive := fun _ => ℕ → ℕ → Option ℕ)
    (fun w acc => bif Nat.beq w 0 then some acc else none)
    (fun _ r w acc => bif Nat.beq w 0 then some acc else
      Option.rec (motive := fun _ => Option ℕ) none (fun acc' => r (Nat.div (Nat.sub w 1) 24) acc')
        (letterStep alph (Nat.mod (Nat.sub w 1) 24) acc)) n

/-- Decode a word of at most 64 letters, starting from the code `s`. -/
def decode (alph : List (ℕ × Bool)) (s w : ℕ) : Option ℕ := decodeN alph 64 w s

/-- The terms of one chunk of a table, each as a one-term polynomial, coefficients multiplied by `c`;
`none` if a word does not decode. -/
def chunkTerms (alph : List (ℕ × Bool)) (s : ℕ) (c : ℤ) (chunk : List (ℤ × ℕ)) : Option (List CPoly) :=
  List.rec (motive := fun _ => Option (List CPoly)) (some [])
    (fun t _ r => Option.rec (motive := fun _ => Option (List CPoly)) none
      (fun m => Option.rec (motive := fun _ => Option (List CPoly)) none
        (fun ps => some ([(Int.mul c t.1, m)] :: ps)) r)
      (decode alph s t.2)) chunk

/-- The terms of all chunks of a table, each as a one-term polynomial. -/
def tableTerms (alph : List (ℕ × Bool)) (s : ℕ) (c : ℤ) (chunks : List (List (ℤ × ℕ))) :
    Option (List CPoly) :=
  List.rec (motive := fun _ => Option (List CPoly)) (some [])
    (fun ch _ r => Option.rec (motive := fun _ => Option (List CPoly)) none
      (fun ps => Option.rec (motive := fun _ => Option (List CPoly)) none
        (fun qs => some (List.append ps qs)) r)
      (chunkTerms alph s c ch)) chunks

/-- **The table check.** `true` iff every word of `T` decodes and the sum of the decoded terms, minus `P`,
merges to the empty list. -/
def checkTable (alph : List (ℕ × Bool)) (s : ℕ) (c : ℤ) (T : TStar.TermTable) (P : CPoly) : Bool :=
  Option.rec (motive := fun _ => Bool) false (fun ps => isNil (addP (sumAll ps) (negP P)))
    (tableTerms alph s c T.chunks)

/-- X91's alphabet (`QS.TStar.symbols`): letters 0-6 are t, c, d, a, u, v, η (variables 0-6), letters 7-9
the inverses of t, c, d, letters 10-23 the fourteen constants (variables 7-20). -/
def x91Alph : List (ℕ × Bool) :=
  [(0, false), (1, false), (2, false), (3, false), (4, false), (5, false), (6, false),
   (0, true), (1, true), (2, true),
   (7, false), (8, false), (9, false), (10, false), (11, false), (12, false), (13, false),
   (14, false), (15, false), (16, false), (17, false), (18, false), (19, false), (20, false)]

end

end QS.Cert
