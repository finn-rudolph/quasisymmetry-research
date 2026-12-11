module

public import QS.Lib.IntegerPolynomialIdentity
public import Mathlib.RingTheory.Derivation.Basic
public import Mathlib.Data.Fin.VecNotation

@[expose] public section
namespace QS.IntegerPolynomialIdentity.Expr
variable {n m : ℕ}

def neg (f : Expr n) : Expr n := mul (lit (-1)) f
def sub (f g : Expr n) : Expr n := add f g.neg
def pow (f : Expr n) : ℕ → Expr n
  | 0 => lit 1
  | k+1 => mul (pow f k) f

/-- Coefficients in ascending order. A constant row gets no spurious leading zero. -/
def horner (x : Expr n) : List (Expr n) → Expr n
  | [] => lit 0
  | [a] => a
  | a::b::t => add a (mul x (horner x (b::t)))

def dense1 (b : Expr n) (p : List ℤ) := horner b (p.map lit)
def dense2 (b l : Expr n) (p : List (List ℤ)) := horner l (p.map (dense1 b))
def dense3 (b l y : Expr n) (p : List (List (List ℤ))) := horner y (p.map (dense2 b l))
def dense4 (b l s y : Expr n) (p : List (List (List (List ℤ)))) := horner y (p.map (dense3 b l s))

def subst (v : Fin n → Expr m) : Expr n → Expr m
  | .lit c => .lit c
  | .var i => v i
  | .add f g => .add (f.subst v) (g.subst v)
  | .mul f g => .mul (f.subst v) (g.subst v)

def deriv (v : Fin n → Expr n) : Expr n → Expr n
  | .lit _ => .lit 0
  | .var i => v i
  | .add f g => .add (f.deriv v) (g.deriv v)
  | .mul f g => .add (.mul f (g.deriv v)) (.mul g (f.deriv v))

theorem eval_subst {R : Type*} [CommRing R] (v : Fin n → Expr m) (x : Fin m → R) (f : Expr n) :
    (f.subst v).eval x = f.eval (fun j => (v j).eval x) := by
  induction f <;> simp_all [subst,eval]

theorem eval_deriv {R : Type*} [CommRing R] (D : Derivation ℤ R R)
    (x : Fin n → R) (v : Fin n → Expr n) (hv : ∀ i, D (x i) = (v i).eval x) (f : Expr n) :
    (f.deriv v).eval x = D (f.eval x) := by
  induction f <;> simp_all [deriv,eval,D.leibniz,smul_eq_mul]

theorem eval_sub {R : Type*} [CommRing R] (x : Fin n → R) (f g : Expr n) :
    (f.sub g).eval x = f.eval x - g.eval x := by simp [sub,neg,eval,sub_eq_add_neg]

theorem eval_pow {R : Type*} [CommRing R] (x : Fin n → R) (f : Expr n) (k : ℕ) :
    (f.pow k).eval x = (f.eval x)^k := by induction k <;> simp_all [pow,eval,pow_succ]

theorem equal_of_checks {R : Type*} [CommRing R] [IsDomain R] [CharZero R] (f g : Expr n)
    (z : Fin n → ℕ) (hc : (f.sub g).checks z) (x : Fin n → R) : f.eval x = g.eval x := by
  exact sub_eq_zero.mp (eval_sub x f g ▸ identity _ z hc x)

theorem eq_of_test {R : Type*} [CommRing R] [IsDomain R] [CharZero R] (f g : Expr n)
    (ht : (f.sub g).test = true) (x : Fin n → R) : f.eval x = g.eval x := by
  exact sub_eq_zero.mp (eval_sub x f g ▸ test_sound ht x)

end QS.IntegerPolynomialIdentity.Expr
