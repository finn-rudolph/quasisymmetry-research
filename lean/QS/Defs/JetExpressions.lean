module

public import Mathlib.Data.Rat.Defs

/-! Differential-polynomial syntax for arclength jets and scalar field equations in a
Bishop frame. The calculus and field equations are proved in their respective modules. -/

@[expose] public section

namespace QS.DirectionalJets

inductive JetPoly (α : Type*) where
  | coeff (c : ℚ)
  | atom (i : α)
  | add (a b : JetPoly α)
  | mul (a b : JetPoly α)
  | neg (a : JetPoly α)

namespace JetPoly

variable {α : Type*}

instance : Add (JetPoly α) := ⟨.add⟩
instance : Mul (JetPoly α) := ⟨.mul⟩
instance : Neg (JetPoly α) := ⟨.neg⟩
instance : Sub (JetPoly α) := ⟨fun a b => a + -b⟩
instance (n : ℕ) : OfNat (JetPoly α) n := ⟨.coeff n⟩

end JetPoly
end QS.DirectionalJets

namespace QS.BishopTube

inductive Formula (A : Type*) where
  | atom (v : A)
  | sub (f g : Formula A)
  | add (f g : Formula A)
  | mul (f g : Formula A)
  | ds (f : Formula A)
  | dx (f : Formula A)
  | dy (f : Formula A)

namespace Formula

variable {A : Type*}

instance : Add (Formula A) := ⟨.add⟩
instance : Sub (Formula A) := ⟨.sub⟩
instance : Mul (Formula A) := ⟨.mul⟩

end Formula
end QS.BishopTube
