module

public import Mathlib.Algebra.MvPolynomial.Derivation
public import Mathlib.Algebra.MvPolynomial.Eval

/-! Evaluation at a family satisfying polynomial differential equations commutes with derivation. -/

public section

namespace MvPolynomial

variable {R B F ι : Type*} [CommRing R] [CommRing B] [CommRing F] [Algebra B F]

theorem eval₂_mkDerivation (c : R →+* F) (x : ι → F) (v : ι → MvPolynomial ι R)
    (d : Derivation B F F) (hc : ∀ a, d (c a) = 0)
    (hx : ∀ i, d (x i) = eval₂ c x (v i)) (P : MvPolynomial ι R) :
    eval₂ c x (mkDerivation R v P) = d (eval₂ c x P) := by
  induction P using MvPolynomial.induction_on with
  | C a => simp [hc]
  | add p q hp hq => simp [map_add, eval₂_add, hp, hq]
  | mul_X p i hp =>
    simp [Derivation.leibniz, smul_eq_mul, eval₂_add, eval₂_mul, hp, hx]

end MvPolynomial
