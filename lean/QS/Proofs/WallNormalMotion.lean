module

public import QS.Proofs.WallNormalSystem
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! Differential coordinates for the first-order neighborhood of the exceptional
wall. The unsubscripted perturbations are b=B−4, n=L−4X and r=P−2X. -/
@[expose] public section
namespace QS.TStar.WallNormal
open IntegerPolynomialIdentity

structure Coordinates (R : Type) where
  X : R
  H : R
  A : R
  g : R
  b : R
  n : R
  r : R
  s : R

variable {R S : Type} [CommRing R] [CommRing S]

def Coordinates.map (v : Coordinates R) (q : R →+* S) : Coordinates S :=
  ⟨q v.X,q v.H,q v.A,q v.g,q v.b,q v.n,q v.r,q v.s⟩

def Coordinates.generators (v : Coordinates R) : Fin 4 → R := ![v.b,v.n,v.r,v.s]

def Coordinates.env (v : Coordinates R) (D : Derivation ℤ R R) (y : ℕ → R) : ℕ → R
  | 0 => v.X | 1 => v.H | 2 => v.A | 3 => v.g
  | 4 => v.b | 5 => v.n | 6 => v.r | 7 => D v.n | 8 => D v.r
  | 9 => D (D v.n) | 10 => D (D v.r) | 11 => v.s
  | 12 => D (D (D v.n)) | 13 => D (D (D v.r))
  | i+14 => y (i+11)

structure RawMotion (v : Coordinates R) (D : Derivation ℤ R R) : Prop where
  dx : D v.X = v.H-3*v.X^2 + v.A*(4+v.b)*v.s
  dh : D v.H = 0
  da : D v.A = 0
  dg : D v.g = 0
  db : D v.b = (4+v.b)*(2*v.r-v.n)
  ds : D v.s = -v.s*(2*v.X+v.r)

theorem RawMotion.map {v : Coordinates R} {D : Derivation ℤ R R} (m : RawMotion v D)
    (q : R →+* S) (d : Derivation ℤ S S) (hd : ∀ u, d (q u) = q (D u)) :
    RawMotion (v.map q) d := by
  constructor <;> simp only [Coordinates.map,hd,m.dx,m.dh,m.da,m.dg,m.db,m.ds,
    map_add,map_sub,map_mul,map_pow,map_ofNat,map_neg,map_zero]

structure Motion (v : Coordinates R) (D : Derivation ℤ R R) : Prop where
  dx : D v.X = v.H-3*v.X^2 + 4*v.A*v.s
  dh : D v.H = 0
  da : D v.A = 0
  dg : D v.g = 0
  db : D v.b = 4*(2*v.r-v.n)
  ds : D v.s = -2*v.X*v.s

theorem RawMotion.reduce {v : Coordinates R} {D : Derivation ℤ R R} (m : RawMotion v D)
    (hp : ∀ i j, v.generators i*v.generators j = 0) : Motion v D := by
  have hbs : v.b*v.s = 0 := hp 0 3
  have hbr : v.b*v.r = 0 := hp 0 2
  have hbn : v.b*v.n = 0 := hp 0 1
  have hsr : v.s*v.r = 0 := hp 3 2
  refine ⟨?_,m.dh,m.da,m.dg,?_,?_⟩
  · rw [m.dx]; linear_combination v.A*hbs
  · rw [m.db]; linear_combination 2*hbr-hbn
  · rw [m.ds]; linear_combination -hsr

theorem Motion.speed {v : Coordinates R} {D : Derivation ℤ R R} (m : Motion v D) (y : ℕ → R)
    (i : Fin 12) : D (v.env D y i.val) = (speeds i).eval (fun j => v.env D y j.val) := by
  fin_cases i <;> simp [speeds,Coordinates.env,weighted,baseSlope,Expr.eval_sub,Expr.eval_pow,Expr.eval,
    m.dx,m.dh,m.da,m.dg,m.db,m.ds] <;> ring

private theorem dn (D : Derivation ℤ R R) (n : ℕ) [n.AtLeastTwo] : D (ofNat(n) : R)=0 :=
  D.map_natCast n

theorem Motion.second {v : Coordinates R} {D : Derivation ℤ R R} (m : Motion v D) :
    D (D v.X) = -6*v.X*(v.H-3*v.X^2)-32*v.X*v.A*v.s := by
  rw [m.dx]
  simp only [map_add,map_sub,D.leibniz,D.leibniz_pow,dn,m.dh,m.dx,m.ds,m.da,
    smul_eq_mul,nsmul_eq_mul,Nat.cast_ofNat,Nat.reduceSub,pow_one]
  ring

/-- The four nonconstant jet letters of order one and two. -/
theorem Motion.jet_letters {v : Coordinates R} {D : Derivation ℤ R R} (m : Motion v D)
    (y : ℕ → R) (hL : y 3 = 4*v.X+v.n) (hP : y 4 = 2*v.X+v.r)
    (h7 : y 7 = D (y 3)) (h8 : y 8 = D (y 4)) (h9 : y 9 = D (D (y 3))) (h10 : y 10 = D (D (y 4))) :
    ∀ i : Fin 4, y (i.val+7) = (letter (i.val+7)).eval (fun j => v.env D y j.val) := by
  have first (k : ℕ) (n : R) : D ((k:R)*v.X+n) = k*D v.X+D n := by
    simp [D.leibniz,D.map_natCast,smul_eq_mul]
  have second (k : ℕ) (n : R) : D (D ((k:R)*v.X+n)) = k*D (D v.X)+D (D n) := by
    rw [first]; simp [D.leibniz,D.map_natCast,smul_eq_mul]
  have f4 := first 4 v.n
  have f2 := first 2 v.r
  have s4 := second 4 v.n
  have s2 := second 2 v.r
  simp only [Nat.cast_ofNat] at f4 f2 s4 s2
  rw [hL,f4,m.dx] at h7
  rw [hP,f2,m.dx] at h8
  rw [hL,s4,m.second] at h9
  rw [hP,s2,m.second] at h10
  intro i
  fin_cases i
  all_goals
    norm_num only [Fin.val_zero,Fin.val_one,Fin.val_ofNat,Fin.coe_ofNat_eq_mod,Nat.reduceMod,Nat.reduceAdd]
    simp only [h7,h8,h9,h10]
    simp [letter,baseSlope,weighted,Coordinates.env,Expr.eval_sub,Expr.eval_pow,Expr.eval]
    ring

end QS.TStar.WallNormal
