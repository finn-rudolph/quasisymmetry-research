module

public import QS.Data.CubicExample
public import QS.Proofs.QuarticRigidityHalfRaw

/-! Specialize the six checked half-speed formulas at the profiles of
gen/cubic_example.py. Slots 5 and 6 remain free. The last three rows
also receive the increments of companion 19 multiplied by 2160 K¹⁰.
See CubicExampleRows for the actual check and CubicExampleMoving for
the identification with the geometric data. -/

@[expose] public section

namespace QS.CubicExample

open Cert Arithmetic Quartic.RawHalf

def strengthAt : ℕ → ℕ → Profile
  | 0, 2 => Input.b02
  | 2, 0 => Input.b20
  | 1, 2 => Input.c12
  | 3, 0 => Input.c30
  | 4, 0 => Input.e40
  | 2, 2 => Input.e22
  | 0, 4 => Input.e04
  | _, _ => ⟨1, 0, []⟩

def assign (i : ℕ) : Term :=
  if i < 20 then
    match i with
    | 0 => fixed Input.amp
    | 1 => fixed Input.freq
    | 2 => fixed Input.current
    | 4 => fixed Input.invw
    | 5 => axis 1 0
    | 6 => axis 0 1
    | 13 => fixed Input.I4
    | 14 => fixed ⟨1, 0, []⟩
    | 16 => fixed Input.pp
    | 17 => fixed Input.pp2
    | _ => bad
  else fixed (strengthAt ((i-20)/6) ((i-20)%6))

/-- Each increment has a common factor 432 bC. -/
def correction (c : ℤ) (k e : ℕ) (u : Term) : Term :=
  normalize (times (times (scalar (432*c)) (fixed Input.bC)) (times (axis k e) u))

def add42 := [correction 1 11 0 (scalar 1), correction (-1) 10 0 (fixed Input.amp)]
def add43 := [correction 1 10 1 (scalar 1)]

/-- Use η² = 2AK - K² - 1 in the product of pD with a₃₁. -/
def addQ4 := [correction 10 11 0 (fixed Input.freq),
  correction (-12) 10 0 (times (fixed Input.amp) (fixed Input.freq)),
  correction 2 9 0 (fixed Input.freq)]

def clears (p : CPoly) (extra : List Term) : Bool :=
  check Input.equation (subst assign extra p)

def inverseEq : CPoly := [(-1,0), (1,256^1 + 256^4)]

def allRows : Bool :=
  clears pQ2 [] && clears pC32 [] && clears pQ3 [] &&
  clears pC42 add42 && clears pC43 add43 && clears pQ4 addQ4

end QS.CubicExample
