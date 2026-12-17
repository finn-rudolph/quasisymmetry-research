module

public import QS.Proofs.AlgStarSection
public import QS.Lib.ActiveClockFieldRewrite
public import Mathlib.RingTheory.PowerSeries.Derivative
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! Integer jet recurrence for the signed N comparison. The first
seven variables are x,t,a,b,s,y,d in the order of the section input.
Multiplying the Euler operator by 8·24 clears both pressure pivots.
The two jet recurrences use the same polynomial vector field. -/

@[expose] public section

namespace QS.ParticularAlg.Fast.Branch.Signed.StarSeries.Normalization

open ActiveClock

noncomputable section

section Field

open Symbols.Form
open Symbols.Form renaming v → sym

def rate := sub (sym 2) (mul (sym 3) (sym 1))

/-- The right hand side of 8 E a. -/
def radial :=
  let x := sym 0
  let a := sym 2
  let y := sym 5
  let d := sym 6
  sub (add (scale 16 a) (scale 4 (mul x (add a (num 1)))))
    (add (add (scale 8 (mul rate a)) (scale 16 a.sq))
      (mul y (add (sub (scale 2 rate) (scale 6 x)) (mul d x.sq))))

/-- The right hand side of 192 E s. Here e and H are both
multiplied by 8, since they use the first pressure pivot. -/
def angular :=
  let x := sym 0
  let t := sym 1
  let a := sym 2
  let b := sym 3
  let s := sym 4
  let y := sym 5
  let d := sym 6
  let e := add radial (scale 8 (mul rate a))
  let H := add e (scale 8 (add a.sq b.sq))
  let N := add s (scale 2 (mul a b))
  let M := sub b (mul a t)
  let Y := add (add (scale 144 (mul d (mul t x.sq))) (scale 384 (mul t (add (num 1) rate))))
    (add (sub (scale 48 (mul x M)) (scale 96 M))
      (sub (scale 6 (sub (scale 8 N) (mul H t))) (scale 1056 (mul t x))))
  let B := add (add (scale 3 (mul e b)) (scale 24 (mul a s)))
    (add (scale 24 (mul a.sq b)) (scale 8 (mul b.sq b)))
  let C := add (add (scale 192 (mul t a))
    (mul x (sub (scale 120 (mul t a)) (scale 84 M))))
    (sub (mul t (add (scale 48 x) (scale 60 x.sq)))
      (scale 60 (add (mul b x.sq) (mul N x))))
  sub (add (scale 8 C) (scale 24 (sub (mul b H) (scale 8 (mul a N)))))
    (add (add (scale 384 (mul rate s)) (mul y Y))
      (add (scale 24 B) (add (scale 96 (mul t (add e (scale 16 a.sq))))
        (scale 384 (add (mul rate b) N)))))

def component : ℕ → Symbols.Form
  | 0 => scale 192 (mul (sub (sym 0) rate) (sym 0))
  | 1 => scale 192 (mul (sym 3) (sub (sym 1).sq (num 1)))
  | 2 => scale 24 radial
  | 3 => scale 192 (sub (sym 4) (mul rate (sym 3)))
  | 4 => angular
  | _ => scale 384 (mul (sub (sub (num 1) (sym 0)) (sym 2)) (sym 5))

def pack (p : Symbols.Form) : Packed := ⟨p.poly,p.ok⟩

def field := (List.range 6).map fun i => (i, pack (component i))

end Field

open Packed

/-- 192ⁱ times a normalized jet. The initial logarithmic rate r
is a−b for the plus jets and a+b for the minus jets. -/
def integral (r : Packed) : ℕ → Packed
  | 0 => const 1
  | i+1 =>
    let p := integral r i
    let shift := if i = 0 then r else plus r (times (const i) (pack rate))
    plus (p.diff field [6]) (times (times (const 192) shift) p)

def power (p : Packed) : ℕ → Packed
  | 0 => const 1
  | i+1 => times (power p i) p

/-- Slot 9 is 1/192. -/
def signedJet (r : Packed) (i : ℕ) := times (power (Packed.v 9) i) (integral r i)

def leftRate := plus (Packed.v 2) (Packed.neg (Packed.v 3))
def rightRate := plus (Packed.v 2) (Packed.v 3)

end

end QS.ParticularAlg.Fast.Branch.Signed.StarSeries.Normalization
