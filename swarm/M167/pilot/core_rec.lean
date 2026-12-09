-- M167 pilot, kernel variant: the same functions as core_src.lean, written with List.rec directly
-- (noncomputable for the compiler; the kernel reduces them by iota without brecOn).
set_option autoImplicit false

namespace M167

abbrev Poly := List (Int × Nat)

noncomputable def addAux (x : Int × Nat) (k : Poly → Poly) (ys : Poly) : Poly :=
  List.rec (motive := fun _ => Poly) (x :: k [])
    (fun y ys r =>
      bif Nat.blt x.2 y.2 then x :: k (y :: ys)
      else bif Nat.beq x.2 y.2 then
        (bif x.1 + y.1 == 0 then k ys else (x.1 + y.1, x.2) :: k ys)
      else y :: r) ys

noncomputable def addP (xs : Poly) : Poly → Poly :=
  List.rec (motive := fun _ => Poly → Poly) (fun ys => ys) (fun x _ r => addAux x r) xs

noncomputable def shiftP (c : Int) (m : Nat) (p : Poly) : Poly :=
  List.rec (motive := fun _ => Poly) [] (fun t _ r => (c * t.1, m + t.2) :: r) p

/-- pairUp with a flag: the motive returns the pending element (if any). -/
noncomputable def pairUp (ps : List Poly) : List Poly :=
  (List.rec (motive := fun _ => Option Poly → List Poly)
    (fun o => match o with | none => [] | some p => [p])
    (fun p _ r o => match o with
      | none => r (some p)
      | some q => addP q p :: r none) ps) none

noncomputable def sumRounds (n : Nat) : List Poly → Poly :=
  Nat.rec (motive := fun _ => List Poly → Poly)
    (fun ps => List.rec (motive := fun _ => Poly) [] (fun p _ r => addP p r) ps)
    (fun _ r ps => List.rec (motive := fun _ => Poly) []
      (fun p rest _ => List.rec (motive := fun _ => Poly) p (fun _ _ _ => r (pairUp ps)) rest) ps) n

noncomputable def sumAll (ps : List Poly) : Poly := sumRounds ps.length ps

noncomputable def mulP (q p : Poly) : Poly :=
  sumAll (List.rec (motive := fun _ => List Poly) [] (fun t _ r => shiftP t.1 t.2 p :: r) q)

noncomputable def derivP (sh unit bias : Nat) (p : Poly) : Poly :=
  List.rec (motive := fun _ => Poly) []
    (fun t _ r =>
      bif Nat.beq ((t.2 >>> sh) &&& 255) bias then r
      else (t.1 * (Int.ofNat ((t.2 >>> sh) &&& 255) - Int.ofNat bias), t.2 - unit) :: r) p

abbrev FieldComp := Nat × Nat × Nat × Poly

noncomputable def derivD (fld : List FieldComp) (p : Poly) : Poly :=
  sumAll (List.rec (motive := fun _ => List Poly) []
    (fun comp _ r =>
      List.rec (motive := fun _ => List Poly) r
        (fun t _ r' => shiftP t.1 t.2 (derivP comp.1 comp.2.1 comp.2.2.1 p) :: r') comp.2.2.2) fld)

noncomputable def validAux (g : Nat) (prev : Nat) (p : Poly) : Bool :=
  (List.rec (motive := fun _ => Nat → Bool) (fun _ => true)
    (fun t _ r prev =>
      Nat.blt prev t.2 && Nat.beq (t.2 &&& g) 0 && Nat.ble 1 (t.2 &&& 255) &&
        Nat.ble 1 ((t.2 >>> 8) &&& 255) && Nat.ble 1 ((t.2 >>> 16) &&& 255) && r t.2) p) prev

noncomputable def valid (g : Nat) (p : Poly) : Bool :=
  List.rec (motive := fun _ => Bool) true
    (fun t ps _ => Nat.beq (t.2 &&& g) 0 && Nat.ble 1 (t.2 &&& 255) &&
      Nat.ble 1 ((t.2 >>> 8) &&& 255) && Nat.ble 1 ((t.2 >>> 16) &&& 255) && validAux g t.2 ps) p

def isNil : Poly → Bool
  | [] => true
  | _ => false

noncomputable def allValid (g : Nat) (ps : List Poly) : Bool :=
  List.rec (motive := fun _ => Bool) true (fun p _ r => valid g p && r) ps

noncomputable def checkLin (g : Nat) (ps : List Poly) (terms : List (Poly × Poly)) : Bool :=
  allValid g ps && isNil (sumAll (List.rec (motive := fun _ => List Poly) []
    (fun t _ r => mulP t.1 t.2 :: r) terms))

end M167
