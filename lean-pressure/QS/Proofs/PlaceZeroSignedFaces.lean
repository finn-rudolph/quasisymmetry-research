module

public import QS.Proofs.PlaceZeroSignedEdge
import QS.Lib.CertSum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Integral formulas for the two- and four-power boundaries of D §3.
Slots 4, 5, 12 are a, T, Z on a boundary and a, b, T in the interior.
The two rate slots before taking limits stand for the half-sum and half-difference. -/

@[expose] public section

namespace QS.PressurePlace.SignedZero

open scoped LaurentSeries WithZero
open Face Cert Rows

open Formula

def insideModel (e : ℤ) :=
  let X := mul (c e) jn
  model (x 12) (c 1) (c 1) (mul (c 2) X) (mul X (x 4)) (mul (c (-1)) (mul X (x 5)))

def boundaryModel (e b : ℤ) :=
  let X := mul (c e) jn
  model (x 5) (c 1) (x 12) (mul (c 2) X) (mul X (x 4)) (mul (c (-1)) (mul X (c b)))

theorem inside_ok {u : ℕ → ℂ} {J : ℂ} {e : ℤ} {p : CPoly} {f : Formula}
    (h : checked (insideModel e) p f = true) (hc : u 2 * u 3 = 1)
    (hj : J ^ 2 = -1) (a b T : ℂ) :
    eval (atEdge u J (e * (J * u 2)) T a b 1) p = f.val (args u 1 J a b T) := by
  rw [← checked_ok h (args u 1 J a b T) (by simp [args]) hc hj, insideModel, model_eval]
  norm_num [atEdge, jn, val, args]

theorem boundary_ok {u : ℕ → ℂ} {J : ℂ} {e b : ℤ} {p : CPoly} {f : Formula}
    (h : checked (boundaryModel e b) p f = true) (hc : u 2 * u 3 = 1)
    (hj : J ^ 2 = -1) (a T Z : ℂ) :
    eval (atEdge u J (e * (J * u 2)) T a b Z) p = f.val (args u 1 J a T Z) := by
  rw [← checked_ok h (args u 1 J a T Z) (by simp [args]) hc hj, boundaryModel, model_eval]
  norm_num [atEdge, jn, val, args]

def diffBA := add (x 5) (mul (c (-1)) (x 4))
def firstExp (e : ℤ) := if e = 1 then mul (c (-1)) (x 4) else x 5

def insideQ (e : ℤ) :=
  let d := diffBA
  mul (mul (c (-16)) (power (x 2) 2)) <|
    add (add (power d 2) (mul (c (-1)) d)) (add (c (-2)) (mul (c (-1)) (firstExp e)))

def insideC (e : ℤ) :=
  let d := diffBA
  let a := firstExp e
  let f := add (mul (c (-6)) a) <|
    add (mul (c (-7)) (power d 2)) (add (mul (c 68) d) (c (-160)))
  let g := add (add (power d 4) (mul (c (-9)) (power d 3))) <|
    add (mul (c (-8)) (power d 2)) (add (mul (c 192) d) (c (-296)))
  mul (mul (c 16) (power (x 2) 3)) (add (mul a f) g)

def deg4 (a b d e f : ℤ) := add (mul (cub a b d e) (x 4)) (c f)
def deg5 (a b d e f g : ℤ) := add (mul (deg4 a b d e f) (x 4)) (c g)

def twoQ :=
  mul (mul (c (-8)) (x 2)) (add (mul (x 19) stepK)
    (mul (quad 2 (-6) (-4)) (mul (x 2) (x 12))))

def twoC :=
  mul (mul (c 8) (power (x 2) 2)) <|
    add (mul (mul (x 19) (quad 1 (-2) (-8))) stepK)
      (mul (deg4 2 2 (-104) (-328) (-256)) (mul (x 2) (x 12)))

def shiftedA := add stepA <|
  mul (c (-1)) (mul (mul (x 19) (x 3)) (mul stepK (x 5)))

def edgeRow (j : ℕ) (D W V C : Formula) :=
  let scale := mul (c (-2)) (mul (x 19) (power (x 2) j))
  let w := mul (c (-2)) (mul jn (x 12))
  mul scale (add (add (mul W w) (mul V D)) C)

def plusQ := edgeRow 1 shiftedA (quad 4 (-24) 40) (c (-2)) (lin (-1) (-3))
def plusC := edgeRow 2 shiftedA (add (mul (c (-4)) (power (x 4) 4)) (quad 56 (-192) (-96)))
  (quad 2 24 24) (cub 1 9 48 60)
def plusH := edgeRow 3 shiftedA (add (mul (c (-4)) (power (x 4) 5)) (cub 72 (-144) (-896) (-384)))
  (cub 2 36 160 96) (deg4 1 9 86 384 240)

def minusQ := edgeRow 1 stepA (quad 4 (-28) 24)
  (add (x 5) (c (-2))) (add (mul (c 2) (x 5)) (lin 1 (-9)))
def minusC := edgeRow 2 stepA (add (mul (quad (-4) 28 192) (power (x 4) 2)) (c 288))
  (quad 2 (-16) (-24)) (mul (quad (-1) 9 (-2)) (x 4))
def minusH := edgeRow 3 stepA (mul (deg4 (-4) 28 424 1328 1248) (x 4))
  (cub 2 (-4) (-80) (-128)) (deg4 (-1) 9 80 60 (-112))

noncomputable def poly (e : ℤ) (P : CPoly) :=
  if e = 1 then moved e P else cut (moved e P)

def idx (e : ℤ) : ℤ := if e = 1 then 0 else 1

noncomputable def checkOpen (P : CPoly) (e D : ℤ) (f : Formula) :=
  region 4 0 (baseW 4) (rateW (idx e)) smallW D 1 1 (poly e P) &&
    checked (insideModel e) (top3 (baseW 4) (rateW (idx e)) smallW D 1 1 (poly e P)) f

noncomputable def checkTwo (P : CPoly) (D : ℤ) (f : Formula) :=
  ends (baseW 2) (rateW 1) D 1 2 (moved (-1) P) &&
    checked (boundaryModel (-1) 2) (top (baseW 2) (rateW 1) D 1 (moved (-1) P)) f

noncomputable def checkFour (P : CPoly) (e D : ℤ) (f : Formula) :=
  ends (baseW 4) (rateW (idx e)) D 1 2 (poly e P) &&
    checked (boundaryModel e 4) (top (baseW 4) (rateW (idx e)) D 1 (poly e P)) f

end QS.PressurePlace.SignedZero
