module

public import QS.Defs.CertPoly

@[expose] public section

namespace QS.Cert

noncomputable section

def intIsZero (z : ℤ) : Bool :=
  Int.rec (motive := fun _ => Bool) (fun n => Nat.beq n 0) (fun _ => false) z

def isNil (p : CPoly) : Bool :=
  List.rec (motive := fun _ => Bool) true (fun _ _ _ => false) p

def addAux (x : ℤ × ℕ) (k : CPoly → CPoly) (ys : CPoly) : CPoly :=
  List.rec (motive := fun _ => CPoly) (x :: k [])
    (fun y ys r =>
      bif Nat.blt x.2 y.2 then x :: k (y :: ys)
      else bif Nat.beq x.2 y.2 then
        (bif intIsZero (Int.add x.1 y.1) then k ys else (Int.add x.1 y.1, x.2) :: k ys)
      else y :: r) ys

def addP (xs : CPoly) : CPoly → CPoly :=
  List.rec (motive := fun _ => CPoly → CPoly) (fun ys => ys) (fun x _ r => addAux x r) xs

def shiftP (c : ℤ) (m : ℕ) (p : CPoly) : CPoly :=
  List.rec (motive := fun _ => CPoly) [] (fun t _ r => (Int.mul c t.1, Nat.add m t.2) :: r) p

def negP (p : CPoly) : CPoly :=
  List.rec (motive := fun _ => CPoly) [] (fun t _ r => (Int.neg t.1, t.2) :: r) p

def pairUp (ps : List CPoly) : List CPoly :=
  (List.rec (motive := fun _ => Option CPoly → List CPoly)
    (fun o => Option.rec (motive := fun _ => List CPoly) [] (fun p => [p]) o)
    (fun p _ r o => Option.rec (motive := fun _ => List CPoly) (r (some p)) (fun q => addP q p :: r none) o)
    ps) none

def sumRounds (n : ℕ) : List CPoly → CPoly :=
  Nat.rec (motive := fun _ => List CPoly → CPoly)
    (fun ps => List.rec (motive := fun _ => CPoly) [] (fun p _ r => addP p r) ps)
    (fun _ r ps => List.rec (motive := fun _ => CPoly) []
      (fun p rest _ => List.rec (motive := fun _ => CPoly) p (fun _ _ _ => r (pairUp ps)) rest) ps) n

def sumAll (ps : List CPoly) : CPoly := sumRounds ps.length ps

def mulP (q p : CPoly) : CPoly :=
  sumAll (List.rec (motive := fun _ => List CPoly) [] (fun t _ r => shiftP t.1 t.2 p :: r) q)

def orAll (p : CPoly) : ℕ :=
  List.rec (motive := fun _ => ℕ) 0 (fun t _ r => Nat.lor t.2 r) p

def noCarryN (n : ℕ) : ℕ → ℕ → Bool :=
  Nat.rec (motive := fun _ => ℕ → ℕ → Bool) (fun a b => Nat.beq a 0 || Nat.beq b 0)
    (fun _ r a b => Nat.beq a 0 || Nat.beq b 0 ||
      (Nat.blt (Nat.add (Nat.mod a 256) (Nat.mod b 256)) 256 && r (Nat.div a 256) (Nat.div b 256))) n

def noCarry (a b : ℕ) : Bool := noCarryN 256 a b

def pairsOk (cs : List (CPoly × CPoly)) : Bool :=
  List.rec (motive := fun _ => Bool) true (fun c _ r => noCarry (orAll c.1) (orAll c.2) && r) cs

def checkSum (cs : List (CPoly × CPoly)) : Bool :=
  pairsOk cs && isNil (sumAll (List.rec (motive := fun _ => List CPoly) [] (fun c _ r => mulP c.1 c.2 :: r) cs))

def derivP (u b sub : ℕ) (p : CPoly) : CPoly :=
  List.rec (motive := fun _ => CPoly) []
    (fun t _ r =>
      bif Nat.beq (Nat.mod (Nat.div t.2 u) 256) b then r
      else (Int.mul t.1 (Int.subNatNat (Nat.mod (Nat.div t.2 u) 256) b), Nat.sub t.2 sub) :: r) p

def derivVar (B k j : ℕ) (p : CPoly) : CPoly :=
  bif Nat.beq (Nat.mod (Nat.div B (Nat.pow 256 j)) 256) 0 then derivP (Nat.pow 256 j) 0 (Nat.pow 256 j) p
  else derivP (Nat.pow 256 j) (Nat.mul k (Nat.mod (Nat.div B (Nat.pow 256 j)) 256)) 0 p

def derivD (B k : ℕ) (comps : List (ℕ × CPoly)) (p : CPoly) : CPoly :=
  sumAll (List.rec (motive := fun _ => List CPoly) []
    (fun comp _ r =>
      List.rec (motive := fun _ => List CPoly) r
        (fun t _ r' => shiftP t.1 t.2 (derivVar B k comp.1 p) :: r') comp.2) comps)

def compsOk (p : CPoly) (comps : List (ℕ × CPoly)) (lo : ℕ) : Bool :=
  (List.rec (motive := fun _ => ℕ → Bool) (fun _ => true)
    (fun comp _ r lo => Nat.ble lo comp.1 && noCarry (orAll p) (orAll comp.2) && r (Nat.succ comp.1))
    comps) lo

def checkDeriv (B k : ℕ) (comps : List (ℕ × CPoly)) (P Q : CPoly) : Bool :=
  compsOk P comps 0 && isNil (addP (derivD B k comps P) (negP Q))

end

end QS.Cert
