module

public import QS.Lib.ChartExpressions
public import Mathlib.RingTheory.PowerSeries.Derivative
import Mathlib.Tactic

/-! The first three coefficients of a power series, as polynomial expressions in
independent scalar coefficients. Multiplication discards only degrees above two. -/

@[expose] public section
namespace QS.ChartCalc.QuadraticJet

open Expr

structure Jet where
  c0 : Expr
  c1 : Expr
  c2 : Expr

/-- Constant folding keeps products of many letters with vanishing coefficients small. -/
def plus : Expr → Expr → Expr
  | .rat q, .rat r => .rat (q+r)
  | .rat q, e => if q = 0 then e else (Expr.rat q).add e
  | e, .rat q => if q = 0 then e else e.add (.rat q)
  | e, f => e.add f

def times : Expr → Expr → Expr
  | .rat q, .rat r => .rat (q*r)
  | .rat q, e => if q = 0 then .rat 0 else if q = 1 then e else (Expr.rat q).mul e
  | e, .rat q => if q = 0 then .rat 0 else if q = 1 then e else e.mul (.rat q)
  | e, f => e.mul f

variable {K : Type*} [Field K] [CharZero K]

theorem plus_value (x : ℕ → K) (u v : Expr) :
    (plus u v).value x = u.value x + v.value x := by
  cases u <;> cases v <;> simp [plus,Expr.value, apply_ite] <;> split_ifs <;> simp_all

theorem times_value (x : ℕ → K) (u v : Expr) :
    (times u v).value x = u.value x * v.value x := by
  cases u <;> cases v <;> simp only [times] <;> (repeat' split) <;> simp_all [Expr.value]

def Jet.constant (e : Expr) : Jet := ⟨e,.rat 0,.rat 0⟩
def Jet.add (a b : Jet) : Jet := ⟨plus a.c0 b.c0,plus a.c1 b.c1,plus a.c2 b.c2⟩
def Jet.mul (a b : Jet) : Jet :=
  ⟨times a.c0 b.c0, plus (times a.c0 b.c1) (times a.c1 b.c0),
    plus (times a.c0 b.c2) (plus (times a.c1 b.c1) (times a.c2 b.c0))⟩
def Jet.shift : ℕ → Jet → Jet
  | 0, a => a
  | 1, a => ⟨.rat 0,a.c0,a.c1⟩
  | 2, a => ⟨.rat 0,.rat 0,a.c0⟩
  | _+3, _ => .constant (.rat 0)

def Models (x : ℕ → K) (a : Jet) (P : PowerSeries K) : Prop :=
  a.c0.value x = PowerSeries.coeff 0 P ∧ a.c1.value x = PowerSeries.coeff 1 P ∧
  a.c2.value x = PowerSeries.coeff 2 P

theorem models_constant (x : ℕ → K) (e : Expr) :
    Models x (Jet.constant e) (PowerSeries.C (e.value x)) := by
  simp [Models,Jet.constant,PowerSeries.coeff_C,Expr.value]

theorem Models.add {x : ℕ → K} {a b : Jet} {P Q : PowerSeries K}
    (ha : Models x a P) (hb : Models x b Q) : Models x (a.add b) (P+Q) := by
  rcases ha with ⟨h0,h1,h2⟩
  rcases hb with ⟨i0,i1,i2⟩
  simp only [Models,Jet.add,plus_value,map_add,h0,h1,h2,i0,i1,i2,and_self]

theorem Models.mul {x : ℕ → K} {a b : Jet} {P Q : PowerSeries K}
    (ha : Models x a P) (hb : Models x b Q) : Models x (a.mul b) (P*Q) := by
  rcases ha with ⟨h0,h1,h2⟩
  rcases hb with ⟨i0,i1,i2⟩
  simp only [Models,Jet.mul,plus_value,times_value,h0,h1,h2,i0,i1,i2,PowerSeries.coeff_mul,
    Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk,Finset.sum_range_succ,Finset.sum_range_zero,
    Nat.reduceSub,Nat.reduceAdd,add_zero,zero_add]
  norm_num [Finset.sum_range_succ] <;> ring

theorem Models.shift {x : ℕ → K} {a : Jet} {P : PowerSeries K}
    (ha : Models x a P) (n : ℕ) : Models x (a.shift n) (PowerSeries.X ^ n * P) := by
  rcases ha with ⟨h0,h1,h2⟩
  match n with
  | 0 => simpa [Jet.shift,Models] using And.intro h0 (And.intro h1 h2)
  | 1 | 2 | n+3 =>
    simp [Models,Jet.shift,Jet.constant,Expr.value,PowerSeries.coeff_X_pow_mul', h0, h1, h2, -PowerSeries.coeff_zero_eq_constantCoeff, -pow_one]

def term (x : Fin 24 → Jet) (a : ℚ) (l : List (Fin 24)) : Jet :=
  l.foldr (fun i b => (x i).mul b) (.constant (.rat a))

theorem term_models (x : ℕ → K) (z : Fin 24 → Jet) (P : Fin 24 → PowerSeries K)
    (hz : ∀ i, Models x (z i) (P i)) (a : ℚ) (l : List (Fin 24)) :
    Models x (term z a l) ((l.map P).prod * algebraMap ℚ (PowerSeries K) a) := by
  induction l with
  | nil =>
    simp only [List.map_nil,List.prod_nil,one_mul]
    rw [← RingHom.map_rat_algebraMap (PowerSeries.C : K →+* PowerSeries K) a]
    exact models_constant x (.rat a)
  | cons i l ih => simpa [term,mul_assoc] using (hz i).mul ih

end QS.ChartCalc.QuadraticJet
