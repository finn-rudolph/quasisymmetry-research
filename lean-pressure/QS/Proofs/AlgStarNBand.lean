module

public import QS.Proofs.AlgStarNJets
import QS.Lib.CertSum
import Mathlib.Tactic.Ring

/-! Evaluate the two surviving bands of the signed lift directly
on the polynomial jets. The source inputs are NRow.ordinary and
NRow.paired. No precomputed jet or coefficient tables are needed. -/

@[expose] public section

namespace QS.ParticularAlg.Fast.Branch.Signed.StarSeries.Normalization

open ActiveClock Packed Cert
open Packed renaming v → symbol

noncomputable section

def up := plus (const 1) (symbol 1)
def down := plus (const 1) (Packed.neg (symbol 1))
def half := times (const 96) (symbol 9)
def left (i : ℕ) := times (signedJet leftRate i) half
def right (i : ℕ) := times (signedJet rightRate i) half

def first (pair : Bool) (i : ℕ) :=
  if pair then left i else plus (times up (left i)) (times down (right i))

def second (pair : Bool) (i : ℕ) :=
  if pair then right i else times (symbol 8) (plus (times down (right i))
    (Packed.neg (times up (left i))))

/-- Keep the pilot indices 25 and higher. The two frequency slots
move to 10 and 11. Slot 8 carries j and slot 9 carries 1/192. -/
def entry (pair : Bool) (i : ℕ) :=
  if i < 2 then const 1
  else if i < 4 then symbol (i+8)
  else if i = 4 then symbol 0
  else if i < 12 then first pair (i-5)
  else if i < 19 then second pair (i-12)
  else if i = 19 && pair then symbol 8
  else if i < 25 then raw []
  else symbol i

def monomial (u : ℕ → Packed) (m : ℕ) : ℕ → Packed
  | 0 => const 1
  | i+1 =>
    let p := monomial u m i
    if digit m i = 0 then p else times p (power (u i) (digit m i))

def factor (pair : Bool) (m : ℕ) :=
  if pair then times (power up (NRow.plusCount m - 1)) (power down (NRow.minusCount m - 1))
  else times (symbol 5) (power (times (symbol 5) (plus (const 1) (Packed.neg (Packed.sq (symbol 1)))))
    (digit m 0 / 2 - 1))

def survives (m : ℕ) := Nat.beq (NRow.degree m) 7 && Nat.beq (digit m 1) 0

def term (pair : Bool) (a : ℤ × ℕ) :=
  let p := times (const a.1) (times (factor pair a.2) (monomial (entry pair) a.2 39))
  Packed.mk p.terms (p.ok && Nat.blt a.2 (256^39))

def band (pair : Bool) (p : CPoly) :=
  collect ((p.filter fun a => survives a.2).map (term pair))

def source := plus (band false NRow.ordinary) (band true NRow.paired)

end

end QS.ParticularAlg.Fast.Branch.Signed.StarSeries.Normalization
