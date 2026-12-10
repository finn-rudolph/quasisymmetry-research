module

public import QS.Lib.VelocityBoundaryRoots
public import Mathlib.Algebra.CharP.Algebra
public import Mathlib.RingTheory.Ideal.GoingUp
public import Mathlib.RingTheory.Ideal.Quotient.Operations
import Mathlib.RingTheory.Adjoin.Basic
import Mathlib.Tactic.FinCases

/-! An affine alternative to properness for the tangent-plane argument.
If the rescaled eta is integral over K[h], the integral algebra has a point
over h=0 in some extension field of K. -/

public section
namespace QS
open Polynomial
open scoped Polynomial

theorem exists_field_specialization_at_zero (K S : Type) [Field K] [CommRing S]
    [Algebra K S] [Algebra K[X] S] [Algebra.IsIntegral K[X] S] [FaithfulSMul K[X] S] :
    ∃ (L : Type) (_ : Field L) (_ : Algebra K L) (f : S →ₐ[K] L), f (algebraMap K[X] S X) = 0 := by
  classical
  let p : Ideal K[X] := RingHom.ker (evalRingHom (0 : K))
  letI : p.IsMaximal := RingHom.ker_isMaximal_of_surjective _ fun x => ⟨C x, eval_C⟩
  obtain ⟨Q,hQ,hp⟩ := Ideal.exists_maximal_ideal_liesOver_of_isIntegral (S := S) p
  letI : Q.IsMaximal := hQ
  letI : Field (S ⧸ Q) := Ideal.Quotient.field Q
  refine ⟨S ⧸ Q, inferInstance, inferInstance, Ideal.Quotient.mkₐ K Q, ?_⟩
  apply Ideal.Quotient.eq_zero_iff_mem.mpr
  change X ∈ Q.under K[X]
  rw [← (Ideal.liesOver_iff Q p).mp hp]
  exact eval_X

namespace TStar.Grading
open MvPolynomial

/-- If the position and velocity slopes are fixed in the residue field's base,
the three-generator chart forces the slopes already in that base. -/
theorem slopes_of_integral_boundary_family (hv : QS.VelocityBoundary)
    {K S : Type} [Field K] [CharZero K] [CommRing S] [Algebra ℚ S] [Algebra K S]
    [Algebra K[X] S] [Algebra.IsIntegral K[X] S] [FaithfulSMul K[X] S]
    (u v G : K) (e : S)
    (hr : ∀ i : Fin 9, MvPolynomial.aeval ![1,algebraMap K S u,algebraMap K S v,e,algebraMap K S G]
      (boundaryForm i) ∈ Ideal.span {algebraMap K[X] S Polynomial.X}) :
    (u = 0 ∧ v = 4*G/3) ∨ (u = 4*G/3 ∧ v = 0) := by
  obtain ⟨L, hL, hKL, f, hf⟩ := exists_field_specialization_at_zero K S
  letI : CharZero L := charZero_of_injective_algebraMap (algebraMap K L).injective
  have hker : Ideal.span {algebraMap K[X] S Polynomial.X} ≤ RingHom.ker f.toRingHom := by
    apply Ideal.span_le.mpr
    apply Set.singleton_subset_iff.mpr
    exact hf
  let g := f.restrictScalars ℚ
  let φ : MvPolynomial (Fin 5) ℚ →ₐ[ℚ] S :=
    MvPolynomial.aeval ![1,algebraMap K S u,algebraMap K S v,e,algebraMap K S G]
  have comp : g.comp φ = MvPolynomial.aeval ![1,algebraMap K L u,algebraMap K L v,f e,algebraMap K L G] := by
    ext j
    fin_cases j <;> simp [g,φ]
  have he (i : Fin 9) : (g.comp φ) (boundaryForm i) = 0 := hker (hr i)
  simp only [comp] at he
  have h := velocity_face_roots hv _ _ _ _ he
  have rat : 4*algebraMap K L G/3 = algebraMap K L (4*G/3) := by simp only [map_div₀,map_mul,map_ofNat]
  rwa [rat, ← map_zero (algebraMap K L), (algebraMap K L).injective.eq_iff,
    (algebraMap K L).injective.eq_iff, (algebraMap K L).injective.eq_iff,
    (algebraMap K L).injective.eq_iff] at h

end TStar.Grading
end QS
