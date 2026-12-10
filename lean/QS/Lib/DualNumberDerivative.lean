module

public import Mathlib.Algebra.DualNumber
public import Mathlib.Algebra.MvPolynomial.Derivation
import Mathlib.Tactic.Ring

/-! A polynomial and its derivative can be evaluated together over any algebra.
Iterating this lemma evaluates higher derivatives using nested dual numbers. -/

public section
namespace QS
open MvPolynomial

@[expose] def tangentPair {A : Type*} (a b : A) : DualNumber A := (a,b)

theorem aeval_derivation_jet {σ R A : Type*} [CommRing R] [CommRing A] [Algebra R A]
    (v : σ → A) (F : σ → MvPolynomial σ R) (p : MvPolynomial σ R) :
    aeval (fun i => tangentPair (v i) (aeval v (F i))) p =
      tangentPair (aeval v p) (aeval v (mkDerivation R F p)) := by
  induction p using MvPolynomial.induction_on with
  | C r =>
    rw [aeval_C, aeval_C, derivation_C, map_zero]
    rfl
  | add p q hp hq =>
    rw [map_add, hp, hq, map_add, map_add, map_add]
    rfl
  | mul_X p i hp =>
    rw [map_mul, hp, aeval_X, map_mul, aeval_X, Derivation.leibniz, map_add, mkDerivation_X]
    simp only [smul_eq_mul, map_mul, aeval_X]
    apply TrivSqZeroExt.ext
    · rfl
    · first | rfl | change aeval v p * aeval v (F i) + aeval v (mkDerivation R F p) * v i = _; simp only [tangentPair, TrivSqZeroExt.snd_mk]; ring

end QS
