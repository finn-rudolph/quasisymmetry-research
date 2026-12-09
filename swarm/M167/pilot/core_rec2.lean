-- M167 pilot, kernel variant v2: the functions of core_src.lean written with List.rec directly, and
-- direct Nat/Int operations (no instances, no BEq Int). Noncomputable: kernel only.
set_option autoImplicit false

namespace M167

abbrev Poly := List (Int × Nat)

def intIsZero : Int → Bool
  | Int.ofNat n => Nat.beq n 0
  | Int.negSucc _ => false

noncomputable def addAux (x : Int × Nat) (k : Poly → Poly) (ys : Poly) : Poly :=
  List.rec (motive := fun _ => Poly) (x :: k [])
    (fun y ys r =>
      bif Nat.blt x.2 y.2 then x :: k (y :: ys)
      else bif Nat.beq x.2 y.2 then
        (bif intIsZero (Int.add x.1 y.1) then k ys else (Int.add x.1 y.1, x.2) :: k ys)
      else y :: r) ys

noncomputable def addP (xs : Poly) : Poly → Poly :=
  List.rec (motive := fun _ => Poly → Poly) (fun ys => ys) (fun x _ r => addAux x r) xs

noncomputable def shiftP (c : Int) (m : Nat) (p : Poly) : Poly :=
  List.rec (motive := fun _ => Poly) [] (fun t _ r => (Int.mul c t.1, Nat.add m t.2) :: r) p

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
      bif Nat.beq ((t.2 |>.shiftRight sh) |>.land 255) bias then r
      else (Int.mul t.1 (Int.subNatNat ((t.2 |>.shiftRight sh) |>.land 255) bias), Nat.sub t.2 unit) :: r) p

abbrev FieldComp := Nat × Nat × Nat × Poly

noncomputable def derivD (fld : List FieldComp) (p : Poly) : Poly :=
  sumAll (List.rec (motive := fun _ => List Poly) []
    (fun comp _ r =>
      List.rec (motive := fun _ => List Poly) r
        (fun t _ r' => shiftP t.1 t.2 (derivP comp.1 comp.2.1 comp.2.2.1 p) :: r') comp.2.2.2) fld)

noncomputable def validAux (g : Nat) (prev : Nat) (p : Poly) : Bool :=
  (List.rec (motive := fun _ => Nat → Bool) (fun _ => true)
    (fun t _ r prev =>
      Nat.blt prev t.2 && Nat.beq (t.2 |>.land g) 0 && Nat.ble 1 (t.2 |>.land 255) &&
        Nat.ble 1 ((t.2 |>.shiftRight 8) |>.land 255) && Nat.ble 1 ((t.2 |>.shiftRight 16) |>.land 255) && r t.2) p) prev

noncomputable def valid (g : Nat) (p : Poly) : Bool :=
  List.rec (motive := fun _ => Bool) true
    (fun t ps _ => Nat.beq (t.2 |>.land g) 0 && Nat.ble 1 (t.2 |>.land 255) &&
      Nat.ble 1 ((t.2 |>.shiftRight 8) |>.land 255) && Nat.ble 1 ((t.2 |>.shiftRight 16) |>.land 255) && validAux g t.2 ps) p

def isNil : Poly → Bool
  | [] => true
  | _ => false

noncomputable def allValid (g : Nat) (ps : List Poly) : Bool :=
  List.rec (motive := fun _ => Bool) true (fun p _ r => valid g p && r) ps

noncomputable def checkLin (g : Nat) (ps : List Poly) (terms : List (Poly × Poly)) : Bool :=
  allValid g ps && isNil (sumAll (List.rec (motive := fun _ => List Poly) []
    (fun t _ r => mulP t.1 t.2 :: r) terms))

end M167
