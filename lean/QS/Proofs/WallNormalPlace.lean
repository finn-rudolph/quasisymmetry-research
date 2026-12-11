module

public import QS.Proofs.WallNormalSystem
public import QS.Lib.RegularPlaceResidue
public import Mathlib.RingTheory.Ideal.Cotangent
public import Mathlib.RingTheory.Nakayama
import Mathlib.Analysis.Complex.Polynomial.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! Passing from the linearized rows to the original regular valuation ring. -/
namespace QS.TStar.WallNormal
open IntegerPolynomialIdentity Polynomial

variable {F : Type} [Field F] [Algebra ℂ F] {ν : AddValuation F (WithTop ℤ)}
    {δ : Derivation ℂ F F}

/-- At a regular place, every ideal of the valuation ring is differential:
each derivative is an integral multiple of the original element. -/
public theorem deriv_mem (hp : IsPlace ν) (hr : IsDRegular ν δ) (I : Ideal (valRing ν))
    (v : valRing ν) (hv : v ∈ I) : derivValRing δ hr v ∈ I := by
  let c : valRing ν := ⟨δ (v:F)/(v:F),(mem_valRing _ _).mpr (regular_log_derivative hp δ hr _)⟩
  have e : derivValRing δ hr v = c*v := by
    apply Subtype.ext
    change δ (v:F) = δ (v:F)/(v:F)*(v:F)
    by_cases h : (v:F) = 0
    · simp [h]
    · rw [div_mul_cancel₀ _ h]
  rw [e]; exact I.mul_mem_left _ hv

public theorem quotient_derivation (hp : IsPlace ν) (hr : IsDRegular ν δ) (I : Ideal (valRing ν)) :
    let q := Ideal.Quotient.mk I
    ∃ D : Derivation ℤ ((valRing ν) ⧸ I) ((valRing ν) ⧸ I),
      ∀ v, D (q v) = q (derivValRing δ hr v) := by
  let q := Ideal.Quotient.mk I
  let f := q.toIntAlgHom
  have surj : Function.Surjective f := Ideal.Quotient.mk_surjective
  have stab (v : valRing ν) (hv : q v=0) : q (derivValRing δ hr v) = 0 :=
    Ideal.Quotient.eq_zero_iff_mem.mpr (deriv_mem hp hr I v (Ideal.Quotient.eq_zero_iff_mem.mp hv))
  exact ⟨Derivation.liftOfSurjective surj (d := derivValRing δ hr) stab,
    Derivation.liftOfSurjective_apply surj stab⟩

public theorem cotangent_mul_zero {R : Type} [CommRing R] (I : Ideal R) {u v : R ⧸ I^2}
    (hu : u ∈ I.cotangentIdeal) (hv : v ∈ I.cotangentIdeal) : u*v=0 := by
  have he : u*v ∈ I.cotangentIdeal^2 := by rw [pow_two I.cotangentIdeal]; exact Ideal.mul_mem_mul hu hv
  simpa only [Ideal.cotangentIdeal_square,Submodule.mem_bot] using he

/-- Generators in the maximal ideal cannot all vanish in their conormal module
unless they already vanish in the original ring. -/
public theorem generators_zero {R : Type} [CommRing R] [IsLocalRing R] (v : Fin 4 → R)
    (hm : ∀ i, v i ∈ IsLocalRing.maximalIdeal R)
    (hv : ∀ i, Ideal.Quotient.mk (Ideal.span (Set.range v)^2) (v i)=0) : ∀ i, v i=0 := by
  let I := Ideal.span (Set.range v)
  have le : I ≤ I^2 := Ideal.span_le.mpr (by rintro _ ⟨i,rfl⟩; exact Ideal.Quotient.eq_zero_iff_mem.mp (hv i))
  have hj : I ≤ Ring.jacobson R := by
    rw [IsLocalRing.ringJacobson_eq_maximalIdeal]
    exact Ideal.span_le.mpr (Set.range_subset_iff.mpr hm)
  have hi := Submodule.eq_bot_of_le_smul_of_le_jacobson I I (Submodule.fg_span (Set.finite_range v))
    (by simpa only [pow_two,Ideal.smul_eq_mul] using le) hj
  intro i
  have h : v i ∈ I := Ideal.subset_span ⟨i,rfl⟩
  simpa only [hi,Submodule.mem_bot] using h

private theorem scalar_formula {R : Type} [CommRing R] (x h : R) :
    scalar.eval ![x,h] = 6140344320*x^9 - 3718863360*h*x^7 + 154183680*h^2*x^5 +
      205983360*h^3*x^3 - 23863680*h^4*x := by
  simp [scalar,Expr.dense2,Expr.dense1,Expr.horner,Expr.eval]
  ring

public theorem scalar_ne {K : Type} [Field K] [Algebra ℂ K] (x : K) (h : ℂ)
    (ht : Transcendental ℂ x) : scalar.eval ![x,algebraMap ℂ K h] ≠ 0 := by
  let q : Polynomial ℂ := C 6140344320*X^9 - C (3718863360*h)*X^7 +
    C (154183680*h^2)*X^5 + C (205983360*h^3)*X^3 - C (23863680*h^4)*X^1
  have hq : q ≠ 0 := by
    intro e
    have E := congrArg (fun f : Polynomial ℂ => f.coeff 9) e
    simp only [q,coeff_sub,coeff_add,coeff_C_mul_X_pow,coeff_zero] at E
    norm_num at E
  intro e
  apply ht
  refine ⟨q,hq,?_⟩
  simpa only [q,map_sub,map_add,map_mul,map_pow,aeval_C,aeval_X,map_ofNat,pow_one,scalar_formula] using e

end QS.TStar.WallNormal
