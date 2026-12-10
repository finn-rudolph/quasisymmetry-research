module

public import Mathlib.RingTheory.Derivation.Basic
public import Mathlib.FieldTheory.IntermediateField.Adjoin.Algebra
import Mathlib.FieldTheory.IntermediateField.Adjoin.Basic
import Mathlib.FieldTheory.Separable
import Mathlib.Algebra.Polynomial.Derivative

namespace QS

/-- Implicit differentiation in a separable extension. If the derivatives of coefficients
land in a field containing an algebraic root, the derivative of the root lands there too. -/
public theorem derivative_mem_of_algebraic {C F R : Type*} [CommRing R] [Field C] [CharZero C]
    [Field F] [Algebra R F] [Algebra C F] (d : Derivation R F F)
    (K : Subfield F) (hC : ∀ c : C, algebraMap C F c ∈ K)
    (hd : ∀ c : C, d (algebraMap C F c) ∈ K) {y : F} (hy : y ∈ K) (ha : IsAlgebraic C y) :
    d y ∈ K := by
  have eval_mem (p : Polynomial C) : Polynomial.aeval y p ∈ K := by
    induction p using Polynomial.induction_on' with
    | add p q hp hq => simpa using K.add_mem hp hq
    | monomial n a => simpa using K.mul_mem (hC a) (K.pow_mem hy n)
  have chain (p : Polynomial C) :
      d (Polynomial.aeval y p) - Polynomial.aeval y p.derivative * d y ∈ K := by
    induction p using Polynomial.induction_on' with
    | add p q hp hq =>
      convert K.add_mem hp hq using 1
      rw [map_add, map_add, Polynomial.derivative_add, map_add]
      ring
    | monomial n a =>
      rw [Polynomial.aeval_monomial, d.leibniz, d.leibniz_pow, Polynomial.derivative_monomial,
        Polynomial.aeval_monomial]
      convert K.mul_mem (K.pow_mem hy n) (hd a) using 1
      simp only [smul_eq_mul, nsmul_eq_mul, map_mul, map_natCast]
      ring
  let p := minpoly C y
  have hp : Polynomial.aeval y p = 0 := minpoly.aeval C y
  have hn := (minpoly.irreducible ha.isIntegral).separable.aeval_derivative_ne_zero hp
  have hprod := chain p
  rw [hp, map_zero, zero_sub] at hprod
  have hne : Polynomial.aeval y p.derivative ≠ 0 := hn
  simpa only [neg_neg, mul_comm _ (d y), mul_div_cancel_right₀ _ hne] using
    K.div_mem (K.neg_mem hprod) (eval_mem p.derivative)

/-- Differentiate rational functions in generators whose derivatives lie in an intermediate
field containing the generators. -/
public theorem derivative_mem_adjoin {C F : Type*} [Field C] [Field F] [Algebra C F]
    (d : Derivation C F F) (K : IntermediateField C F) {ι : Type*} (f : ι → F)
    (hf : ∀ i, f i ∈ K) (hd : ∀ i, d (f i) ∈ K) (z : IntermediateField.adjoin C (Set.range f)) :
    d (z : F) ∈ K := by
  have mem (P : MvPolynomial ι C) : MvPolynomial.aeval f P ∈ K ∧ d (MvPolynomial.aeval f P) ∈ K := by
    induction P using MvPolynomial.induction_on with
    | C r => simp [K.algebraMap_mem]
    | add p q hp hq => simpa using And.intro (K.add_mem hp.1 hq.1) (K.add_mem hp.2 hq.2)
    | mul_X p i hp =>
      simpa [Derivation.leibniz, smul_eq_mul] using
        And.intro (K.mul_mem hp.1 (hf i)) (K.add_mem (K.mul_mem hp.1 (hd i)) (K.mul_mem (hf i) hp.2))
  obtain ⟨a, b, he⟩ := (IntermediateField.mem_adjoin_range_iff C f _).mp z.property
  rw [he, d.leibniz_div, smul_eq_mul, smul_eq_mul, smul_eq_mul]
  exact K.mul_mem (pow_mem (K.inv_mem (mem b).1) 2) (K.sub_mem (K.mul_mem (mem b).1 (mem a).2)
    (K.mul_mem (mem a).1 (mem b).2))

end QS
