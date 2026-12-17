module

public import QS.Proofs.AlgStarNBand
import Mathlib.Tactic.Ring

/-! Compare the two normalizations of the N row by a single
integer polynomial identity on the six field variables. -/

@[expose] public section

namespace QS.ParticularAlg.Fast.Branch.Signed.StarSeries.Normalization

open ActiveClock Packed Cert
open Packed renaming v → symbol

noncomputable section

def signRule : Rule := ⟨1,[8,8],const (-1)⟩
def denomRule : Rule := ⟨192,[9],const 1⟩

section Profiles

open Symbols.Form
open Symbols.Form renaming v → sym

def dRule : Rule :=
  ⟨1,[37],pack (sub (add (sub (num 2) (scale 4 (sym 25))) (scale 2 (sym 27))) (sym 6))⟩

def hRule : Rule :=
  let d := sym 6
  let B := sub (sym 25) (sym 27)
  ⟨16,[7],pack (add (add (scale 48 (mul (sym 11) (sym 32)))
    (add (scale 13 d.sq) (sub (scale 72 (mul d B)) (scale 53 d))))
    (add (sub (scale 288 B.sq) (scale 144 B))
      (add (scale 144 (sub (sub (sym 30) (sym 28)) (sym 26).sq)) (num 58))))⟩

end Profiles

def reduceSource :=
  (times (const (4*192^7)) source).rewriteAll
    (List.replicate 7 denomRule ++ [signRule,signRule,signRule,dRule,dRule])

def target : Packed := ⟨nForm.poly,nForm.safe⟩

def reduceTarget := (times (const (3*192^7)) target).rewriteBy hRule

theorem direct : check reduceSource reduceTarget = true := by decide +kernel

end

end QS.ParticularAlg.Fast.Branch.Signed.StarSeries.Normalization
