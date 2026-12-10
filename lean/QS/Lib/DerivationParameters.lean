module

public import Mathlib.RingTheory.Derivation.Basic
public import Mathlib.RingTheory.AlgebraicIndependent.Transcendental
import Mathlib.RingTheory.AlgebraicIndependent.AlgebraicClosure
import Mathlib.Algebra.Polynomial.Derivation
import Mathlib.FieldTheory.Separable

namespace QS

/-- If a derivation kills the coefficients and parameters, any element it moves is
transcendental over the algebra they generate. -/
public theorem transcendental_of_derivation_ne_zero {C F : Type*} [Field C] [CharZero C]
    [Field F] [Algebra C F] (d : Derivation ℤ F F) (hc : ∀ c : C, d (algebraMap C F c) = 0)
    {ι : Type*} (f : ι → F) (hf : ∀ i, d (f i) = 0) {y : F} (hy : d y ≠ 0) :
    Transcendental (Algebra.adjoin C (Set.range f)) y := by
  intro h
  let L := IntermediateField.adjoin C (Set.range f)
  have hL : IsAlgebraic L y := IntermediateField.isAlgebraic_adjoin_iff.mpr h
  have hpoly (p : MvPolynomial ι C) : d (MvPolynomial.aeval f p) = 0 := by
    induction p using MvPolynomial.induction_on with
    | C c => simpa using hc c
    | add p q hp hq => simp [hp, hq]
    | mul_X p i hp => simp [Derivation.leibniz, hp, hf]
  have kill (z : L) : d (z : F) = 0 := by
    obtain ⟨a, b, he⟩ := (IntermediateField.mem_adjoin_range_iff C f _).mp z.property
    rw [he, d.leibniz_div, hpoly, hpoly]
    simp
  let dL : Derivation L F F :=
    { toFun := d
      map_add' := map_add d
      map_smul' := fun r a => by
        change d ((r : F) * a) = (r : F) * d a
        rw [Derivation.leibniz, smul_eq_mul, smul_eq_mul, kill, mul_zero, add_zero]
      map_one_eq_zero' := d.map_one_eq_zero
      leibniz' := d.leibniz }
  let : CharZero L := charZero_of_injective_algebraMap (algebraMap C L).injective
  have sep := (minpoly.irreducible hL.isIntegral).separable
  have hn := sep.aeval_derivative_ne_zero (minpoly.aeval L y)
  have he := dL.comp_aeval_eq y (minpoly L y)
  rw [minpoly.aeval, map_zero, smul_eq_mul] at he
  exact hy ((mul_eq_zero.mp he.symm).resolve_left hn)

end QS
