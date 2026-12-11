module

public import QS.Lib.GroupedLaurentPolynomial
public import QS.Lib.PolynomialSubstitution

@[expose] public section
namespace QS.GermPole

/-- Degrees of a group in the mean jets, slope jets, primary jets and t. -/
structure PoleKey where
  x : ℕ
  l : ℕ
  p : ℕ
  t : ℕ
  deriving DecidableEq, Inhabited

abbrev PoleRow := List (PoleKey × GermCell.Terms)
inductive Equation | S | F | W | A | B deriving DecidableEq, Inhabited

end QS.GermPole
