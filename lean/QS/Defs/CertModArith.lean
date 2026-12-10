module

public import Mathlib.Data.Nat.Notation
public import Mathlib.Data.Int.Notation

/-! Integer and modular helpers for the checkers of kinds 7 and 8 (`lean/statements/CertElimDet.md`;
`QS/Defs/CertElim.lean`, `QS/Defs/CertMinor.lean`). Written with `List.rec`, `Nat.rec`, `Int.rec` and the plain
`Nat` operations, which the kernel computes on literals (`swarm/M173/pilot/core_det.lean`, from which most are
taken). Noncomputable: for `decide +kernel` only. -/

@[expose] public section

namespace QS.Cert.ModArith

noncomputable section

/-- `k v`, with `v` passed as a literal: `Nat.rec` on the value forces it, so later terms never hold the formula
that computed it (M173: lazy formula DAGs make the kernel's cache comparisons explode). -/
def forceN {β : Type} (v : ℕ) (k : ℕ → β) : β :=
  Nat.rec (motive := fun _ => β) (k 0) (fun m _ => k (Nat.succ m)) v

/-- The same for integers. -/
def forceI {β : Type} (v : ℤ) (k : ℤ → β) : β :=
  Int.rec (motive := fun _ => β) (fun n => k (Int.ofNat n)) (fun n => k (Int.negSucc n)) v

/-- `true` iff the list is empty. -/
def isNilL {α : Type} (l : List α) : Bool :=
  List.rec (motive := fun _ => Bool) true (fun _ _ _ => false) l

/-- The length of a list. -/
def lenL {α : Type} (l : List α) : ℕ :=
  List.rec (motive := fun _ => ℕ) 0 (fun _ _ r => Nat.succ r) l

/-- The integer `z` reduced to `[0, M)` (`Int.negSucc n = -(n+1)`). -/
def modZ (M : ℕ) (z : ℤ) : ℕ :=
  Int.rec (motive := fun _ => ℕ) (fun n => Nat.mod n M) (fun n => Nat.sub (Nat.sub M 1) (Nat.mod n M)) z

/-- The absolute value of an integer, as a natural number. -/
def absZ (z : ℤ) : ℕ :=
  Int.rec (motive := fun _ => ℕ) (fun n => n) (fun n => Nat.succ n) z

/-- `true` iff the integers are equal. -/
def eqZ (a b : ℤ) : Bool :=
  Int.rec (motive := fun _ => Bool) (fun n => Nat.beq n 0) (fun _ => false) (Int.sub a b)

/-- `n!`. -/
def fact (n : ℕ) : ℕ :=
  Nat.rec (motive := fun _ => ℕ) 1 (fun k r => Nat.mul (Nat.succ k) r) n

/-- The larger of two natural numbers. -/
def maxN (a b : ℕ) : ℕ := bif Nat.blt a b then b else a

/-- The largest absolute value of an entry of the list (`0` for the empty list). -/
def maxAbsL (l : List ℤ) : ℕ :=
  List.rec (motive := fun _ => ℕ) 0 (fun z _ r => maxN (absZ z) r) l

/-- The first entry of a list of natural numbers (`0` for the empty list). -/
def headN (l : List ℕ) : ℕ := List.rec (motive := fun _ => ℕ) 0 (fun x _ _ => x) l

/-- The list without its first entry. -/
def tailN (l : List ℕ) : List ℕ := List.rec (motive := fun _ => List ℕ) [] (fun _ t _ => t) l

/-- `l` reversed, put in front of `acc`. -/
def revAcc {α : Type} (acc : List α) (l : List α) : List α :=
  (List.rec (motive := fun _ => List α → List α) (fun acc => acc) (fun x _ r acc => r (x :: acc)) l) acc

/-- Every entry of a list of integers reduced mod `M`. -/
def modL (M : ℕ) (l : List ℤ) : List ℕ :=
  List.rec (motive := fun _ => List ℕ) [] (fun z _ r => modZ M z :: r) l

/-- `(-1)^e` mod `M`, as `1` or `M - 1`. -/
def negPow (M e : ℕ) : ℕ := bif Nat.beq (Nat.mod e 2) 0 then 1 else Nat.sub M 1

/-- `a x + nh y mod M` along the lists `x` and `y`, aligned at their heads; once `y` ends, `a x mod M`. -/
def combPad (M a nh : ℕ) (r : List ℕ) : List ℕ → List ℕ :=
  List.rec (motive := fun _ => List ℕ → List ℕ) (fun _ => [])
    (fun x _ k pr => List.rec (motive := fun _ => List ℕ)
       (forceN (Nat.mod (Nat.mul a x) M) (fun v => v :: k []))
       (fun y pr' _ => forceN (Nat.mod (Nat.add (Nat.mul a x) (Nat.mul nh y)) M) (fun v => v :: k pr')) pr) r

/-- `true` iff `p` is prime: `p ≥ 2` and no `d` with `2 ≤ d`, `d * d ≤ p` divides it (trial division). -/
def isPrimeTD (p : ℕ) : Bool :=
  Nat.ble 2 p &&
    (Nat.rec (motive := fun _ => ℕ → Bool) (fun _ => true)
      (fun _ r d => bif Nat.blt p (Nat.mul d d) then true
        else (!(Nat.beq (Nat.mod p d) 0)) && r (Nat.succ d)) p) 2

/-- `true` iff the lists of natural numbers are equal. -/
def eqListN : List ℕ → List ℕ → Bool :=
  fun xs => List.rec (motive := fun _ => List ℕ → Bool) (fun ys => isNilL ys)
    (fun x _ r ys => List.rec (motive := fun _ => Bool) false (fun y ys' _ => Nat.beq x y && r ys') ys) xs

/-- `true` iff the lists of integers are equal. -/
def eqListZ : List ℤ → List ℤ → Bool :=
  fun xs => List.rec (motive := fun _ => List ℤ → Bool) (fun ys => isNilL ys)
    (fun x _ r ys => List.rec (motive := fun _ => Bool) false (fun y ys' _ => eqZ x y && r ys') ys) xs

/-- `true` iff the list is strictly ascending and every entry is below `b`. -/
def ascBelow (l : List ℕ) (b : ℕ) : Bool :=
  (List.rec (motive := fun _ => ℕ → Bool) (fun _ => true)
    (fun x _ r lo => Nat.ble lo x && Nat.blt x b && r (Nat.succ x)) l) 0

/-- The sum of a list of natural numbers. -/
def sumN (l : List ℕ) : ℕ := List.rec (motive := fun _ => ℕ) 0 (fun x _ r => Nat.add x r) l

end

end QS.Cert.ModArith
