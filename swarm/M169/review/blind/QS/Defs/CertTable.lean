module

public import QS.Defs.CertCheck
public import QS.Defs.TStarTerms

@[expose] public section

namespace QS.Cert

noncomputable section

def lookup (alph : List (ℕ × Bool)) : ℕ → Option (ℕ × Bool) :=
  List.rec (motive := fun _ => ℕ → Option (ℕ × Bool)) (fun _ => none)
    (fun a _ r l => Nat.rec (motive := fun _ => Option (ℕ × Bool)) (some a) (fun n _ => r n) l) alph

def letterStep (alph : List (ℕ × Bool)) (l acc : ℕ) : Option ℕ :=
  Option.rec (motive := fun _ => Option ℕ) none
    (fun e => Bool.rec (motive := fun _ => Option ℕ)
      (bif Nat.beq (Nat.mod (Nat.div acc (Nat.pow 256 e.1)) 256) 255 then none
        else some (Nat.add acc (Nat.pow 256 e.1)))
      (bif Nat.beq (Nat.mod (Nat.div acc (Nat.pow 256 e.1)) 256) 0 then none
        else some (Nat.sub acc (Nat.pow 256 e.1)))
      e.2)
    (lookup alph l)

def decodeN (alph : List (ℕ × Bool)) (n : ℕ) : ℕ → ℕ → Option ℕ :=
  Nat.rec (motive := fun _ => ℕ → ℕ → Option ℕ)
    (fun w acc => bif Nat.beq w 0 then some acc else none)
    (fun _ r w acc => bif Nat.beq w 0 then some acc else
      Option.rec (motive := fun _ => Option ℕ) none (fun acc' => r (Nat.div (Nat.sub w 1) 24) acc')
        (letterStep alph (Nat.mod (Nat.sub w 1) 24) acc)) n

def decode (alph : List (ℕ × Bool)) (s w : ℕ) : Option ℕ := decodeN alph 64 w s

def chunkTerms (alph : List (ℕ × Bool)) (s : ℕ) (c : ℤ) (chunk : List (ℤ × ℕ)) : Option (List CPoly) :=
  List.rec (motive := fun _ => Option (List CPoly)) (some [])
    (fun t _ r => Option.rec (motive := fun _ => Option (List CPoly)) none
      (fun m => Option.rec (motive := fun _ => Option (List CPoly)) none
        (fun ps => some ([(Int.mul c t.1, m)] :: ps)) r)
      (decode alph s t.2)) chunk

def tableTerms (alph : List (ℕ × Bool)) (s : ℕ) (c : ℤ) (chunks : List (List (ℤ × ℕ))) :
    Option (List CPoly) :=
  List.rec (motive := fun _ => Option (List CPoly)) (some [])
    (fun ch _ r => Option.rec (motive := fun _ => Option (List CPoly)) none
      (fun ps => Option.rec (motive := fun _ => Option (List CPoly)) none
        (fun qs => some (List.append ps qs)) r)
      (chunkTerms alph s c ch)) chunks

def checkTable (alph : List (ℕ × Bool)) (s : ℕ) (c : ℤ) (T : TStar.TermTable) (P : CPoly) : Bool :=
  Option.rec (motive := fun _ => Bool) false (fun ps => isNil (addP (sumAll ps) (negP P)))
    (tableTerms alph s c T.chunks)

def x91Alph : List (ℕ × Bool) :=
  [(0, false), (1, false), (2, false), (3, false), (4, false), (5, false), (6, false),
   (0, true), (1, true), (2, true),
   (7, false), (8, false), (9, false), (10, false), (11, false), (12, false), (13, false),
   (14, false), (15, false), (16, false), (17, false), (18, false), (19, false), (20, false)]

end

end QS.Cert
