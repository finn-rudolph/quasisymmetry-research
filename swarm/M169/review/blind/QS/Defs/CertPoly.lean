module

public import Mathlib.Algebra.BigOperators.Group.Finset.Basic
public import Mathlib.Algebra.BigOperators.Group.List.Basic
public import Mathlib.Algebra.Ring.Int.Defs

@[expose] public section

namespace QS.Cert

abbrev CPoly := List (ℤ × ℕ)

def digit (m i : ℕ) : ℕ := m / 256 ^ i % 256

def mono {A : Type*} [CommMonoid A] (x : ℕ → A) (m : ℕ) : A :=
  ∏ i ∈ Finset.range m, x i ^ digit m i

def eval {A : Type*} [CommRing A] (x : ℕ → A) (p : CPoly) : A :=
  (p.map fun t => (t.1 : A) * mono x t.2).sum

def dropVar (B j : ℕ) : ℕ := if digit B j = 0 then B else B - 256 ^ j

end QS.Cert
