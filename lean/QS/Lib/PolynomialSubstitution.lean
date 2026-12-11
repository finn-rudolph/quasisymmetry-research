module

public import QS.Lib.ChartExpressions

/-! Substitution of already checked sparse Laurent fractions in a polynomial expression. -/

@[expose] public section
namespace QS.ChartCalc.Expr

open Cert
noncomputable section

def substitute (z : ℕ → Expr) : Expr → Expr
  | .var i => z i
  | .invVar i => .invVar i
  | .rat q => .rat q
  | .add a b => (substitute z a).add (substitute z b)
  | .mul a b => (substitute z a).mul (substitute z b)
  | .neg a => (substitute z a).neg
  | .pow a n => (substitute z a).pow n

/-- A polynomial has no inverse letters. All denominators are carried by its arguments. -/
def polynomial : Expr → Bool
  | .invVar _ => false
  | .add a b | .mul a b => polynomial a && polynomial b
  | .neg a | .pow a _ => polynomial a
  | _ => true

theorem substitute_value {F : Type*} [Field F] [CharZero F] (x : ℕ → F) (z : ℕ → Expr)
    (e : Expr) (h : polynomial e = true) :
    (substitute z e).value x = e.value (fun i => (z i).value x) := by
  induction e <;> simp_all [substitute, polynomial, value]

def specialize (B : ℕ) (z : ℕ → Option Frac) : Expr → Option Frac
  | .var i => z i
  | .invVar _ => none
  | .rat q => (rat q).compile B
  | .add a b => do Frac.add B (← specialize B z a) (← specialize B z b)
  | .mul a b => do Frac.mul (← specialize B z a) (← specialize B z b)
  | .neg a => do return (← specialize B z a).neg
  | .pow a n => do (← specialize B z a).pow n

theorem specialize_spec {F : Type*} [Field F] [CharZero F] {x y : ℕ → F} {B : ℕ}
    (hB : mono x B ≠ 0) {z : ℕ → Option Frac}
    (hz : ∀ i p, z i = some p → p.Represents x B (y i))
    (e : Expr) {p : Frac} (hp : specialize B z e = some p) :
    p.Represents x B (e.value y) := by
  induction e generalizing p with
  | var i => exact hz i p hp
  | invVar i => contradiction
  | rat q => exact compile_spec x hB (.rat q) hp
  | add a b ha hb =>
    obtain ⟨_,h₁,h₂⟩ := Option.bind_eq_some_iff.mp hp
    obtain ⟨_,h₂,h₃⟩ := Option.bind_eq_some_iff.mp h₂
    exact (ha h₁).add (hb h₂) h₃
  | mul a b ha hb =>
    obtain ⟨_,h₁,h₂⟩ := Option.bind_eq_some_iff.mp hp
    obtain ⟨_,h₂,h₃⟩ := Option.bind_eq_some_iff.mp h₂
    exact (ha h₁).mul (hb h₂) h₃
  | neg a ha =>
    obtain ⟨_,h₁,h₂⟩ := Option.bind_eq_some_iff.mp hp
    cases Option.some.inj h₂
    exact (ha h₁).neg
  | pow a n ha =>
    obtain ⟨_,h₁,h₂⟩ := Option.bind_eq_some_iff.mp hp
    exact (ha h₁).pow n h₂

end
end QS.ChartCalc.Expr
