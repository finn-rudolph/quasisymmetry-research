module

public import QS.Lib.LaurentTableOps
import QS.Lib.CertElimUniversal
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.LinearCombination

/-! Arithmetic of the finite collision certificates. The common truncation
relation g*z^10=0 includes the whole axis and the order-nine formal jet. -/

@[expose] public section
namespace QS.TStar.Grading
open Cert Cert.Place

def collisionPairs : Pairs := [(1,4),(2,5),(3,6)]

inductive JetExpr where
  | rat (c : ℚ)
  | var (j : ℕ)
  | tab (p : BoundaryPoly)
  | add (e f : JetExpr)
  | mul (e f : JetExpr)

namespace JetExpr

def pow (e : JetExpr) : ℕ → JetExpr
  | 0 => .rat 1
  | n+1 => .mul (e.pow n) e

def neg (e : JetExpr) : JetExpr := .mul (.rat (-1)) e
def sub (e f : JetExpr) : JetExpr := .add e f.neg
def sum (es : List JetExpr) : JetExpr := es.foldr .add (.rat 0)

noncomputable def value {R : Type*} [CommRing R] [Algebra ℚ R] (x : ℕ → R) : JetExpr → R
  | .rat c => algebraMap ℚ R c
  | .var i => x i
  | .tab p => p.qeval x
  | .mul e f => e.value x * f.value x
  | .add e f => e.value x + f.value x

noncomputable def poly : JetExpr → Option BoundaryPoly
  | .rat q => some (ratPoly q)
  | .var j => some (varPoly j)
  | .tab p => if p.den > 0 then some p else none
  | .mul e f => (laurentOps collisionPairs).mul e.poly f.poly
  | .add e f => (laurentOps collisionPairs).add e.poly f.poly

theorem value_pow {R : Type*} [CommRing R] [Algebra ℚ R] (x : ℕ → R) (e : JetExpr) (n : ℕ) :
    (e.pow n).value x = (e.value x)^n := by
  induction n with
  | zero => simp [pow,value]
  | succ n ih => simp [pow,value,ih,pow_succ]
theorem value_sub {R : Type*} [CommRing R] [Algebra ℚ R] (x : ℕ → R) (e f : JetExpr) :
    (e.sub f).value x = e.value x - f.value x := by simp [sub,neg,value,sub_eq_add_neg]
theorem value_sum {R : Type*} [CommRing R] [Algebra ℚ R] (x : ℕ → R) (l : List JetExpr) :
    (sum l).value x = (l.map (value x)).sum := by
  induction l with
  | nil => simp [sum,value]
  | cons e l ih => exact (congrArg (e.value x + ·) ih)

theorem poly_sound {R : Type*} [CommRing R] [Algebra ℚ R] (x : ℕ → R)
    (h : ∀ ab ∈ collisionPairs, x ab.1*x ab.2 = 1) (e : JetExpr) : polyRep x e.poly (e.value x) := by
  let hr := laurentRep x collisionPairs (by decide) h
  induction e with
  | rat q => exact hr.rat _
  | var i =>
    rintro p H
    cases Option.some.inj H
    exact ⟨Nat.zero_lt_one,qeval_varPoly x i⟩
  | tab p =>
    intro s H
    simp only [poly] at H
    split at H
    next hp => cases Option.some.inj H; exact ⟨hp,rfl⟩
    next => contradiction
  | add e f he hf => exact hr.add he hf
  | mul e f he hf => exact hr.mul he hf

/-- Depth zero selects g=0. Depth ten also allows a series modulo z^10. -/
noncomputable def vanishes (e : JetExpr) (depth : ℕ) : Bool :=
  match e.poly with
  | none => false
  | some p => p.num.all fun t => t.2 < 256^12 && depth ≤ digit t.2 0 && 0 < digit t.2 7

theorem vanishes_sound {R : Type*} [CommRing R] [Algebra ℚ R] (x : ℕ → R)
    (hx : ∀ ab ∈ collisionPairs, x ab.1*x ab.2 = 1) (e : JetExpr) (n : ℕ)
    (he : e.vanishes n = true) (hn : x 0^n*x 7 = 0) : e.value x = 0 := by
  obtain ⟨p,hp⟩ : ∃ p, e.poly = some p := by
    cases h : e.poly with
    | none => simp [vanishes,h] at he
    | some p => exact ⟨_,rfl⟩
  have hv := (poly_sound x hx e _ hp).2
  rw [← hv,Cert.Place.Poly.qeval]
  apply mul_eq_zero_of_right
  rw [vanishes,hp,List.all_eq_true] at he
  unfold Cert.eval
  apply List.sum_eq_zero
  intro a ha
  obtain ⟨t,ht,rfl⟩ := List.mem_map.mp ha
  have H := he t ht
  simp only [Bool.and_eq_true,decide_eq_true_eq] at H
  rw [mono_fin x H.1.1]
  apply mul_eq_zero_of_right
  have hp0 : x 0^digit t.2 0 = x 0^n * x 0^(digit t.2 0-n) := by rw [← pow_add,Nat.add_sub_of_le H.1.2]
  have hp7 : x 7^digit t.2 7 = x 7 * x 7^(digit t.2 7-1) := by
    rw [← pow_succ',Nat.sub_add_cancel H.2]
  simp only [Fin.prod_univ_succ,Fin.prod_univ_zero,mul_one]
  simp only [Fin.val_zero,Fin.val_succ]
  rw [hp0,hp7]
  linear_combination (norm := ring) (x 0^(digit t.2 0-n) * x 1^digit t.2 1 * x 2^digit t.2 2 *
    x 3^digit t.2 3 * x 4^digit t.2 4 * x 5^digit t.2 5 * x 6^digit t.2 6 *
    x 7^(digit t.2 7-1) * x 8^digit t.2 8 * x 9^digit t.2 9 * x 10^digit t.2 10 * x 11^digit t.2 11) * hn

end JetExpr
end QS.TStar.Grading
