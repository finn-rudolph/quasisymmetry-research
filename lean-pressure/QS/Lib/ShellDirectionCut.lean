module

public import QS.Lib.IndependentClockDimensionLie
public import Mathlib.RingTheory.MvPolynomial.WeightedHomogeneous

/-! The finite calculation for the eight-point section proposed by X250.
Use the ten jets of X153 (quartic through ninth derivative), with the
doubled vector field. Only after differentiation impose b = x + v.
The five remaining slots in order are x, u, v, a, s. -/

@[expose] public section

namespace QS.IndependentClock.Shell.Direction

open MvPolynomial Pole.Formula

noncomputable section

def slots {R : Type*} [CommRing R] (x u v a b s : R) : ℕ → R
  | 4 => x
  | 5 => u
  | 12 => v
  | 40 => a
  | 41 => b
  | 42 => s
  | _ => 0

abbrev Cut := MvPolynomial (Fin 5) ℚ

def weight (i : Fin 5) : ℕ := if i = 4 then 2 else 1

def cutJet (n : Fin 10) : Cut :=
  value (slots (X 0) (X 1) (X 2) (X 3) (X 0 + X 2) (X 4)) (Lie.jet n.val)

def rest {R : Type*} [CommRing R] [Algebra ℚ R] (c : Fin 8 → ℚ) (x u v a s : R) : R :=
  algebraMap ℚ R (c 0) * a^15 + algebraMap ℚ R (c 1) * a^13 * s +
  algebraMap ℚ R (c 2) * u^15 + algebraMap ℚ R (c 3) * u^14 * v +
  algebraMap ℚ R (c 4) * x^15 + algebraMap ℚ R (c 5) * x^14 * u +
  algebraMap ℚ R (c 6) * x^14 * a + algebraMap ℚ R (c 7) * x^13 * u^2

/-- X251 certificate target. In weight 15 the ten restricted jets and
the eight displayed monomials span. Equivalently, once their independence
on the section is proved, the jet multiples have rank at least 2152
over ℚ. A nonzero minor after reduction modulo one prime suffices. -/
theorem cut_span (d : Fin 5 →₀ ℕ) (hd : Finsupp.weight weight d = 15) :
    ∃ c : Fin 8 → ℚ, monomial d (1 : ℚ) - rest c (X 0) (X 1) (X 2) (X 3) (X 4) ∈
      Ideal.span (Set.range cutJet) := sorry

end
end QS.IndependentClock.Shell.Direction
