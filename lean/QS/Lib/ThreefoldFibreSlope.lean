module

public import QS.Lib.ThreefoldFibreCubic
public import QS.Lib.ThreefoldFibreLogarithmic
public import Mathlib.Analysis.Complex.Polynomial.Basic
import QS.Proofs.SurfaceParameters
import Mathlib.FieldTheory.IsAlgClosed.AlgebraicClosure
import Mathlib.RingTheory.PrincipalIdealDomain
import Mathlib.Tactic.ComputeDegree
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum

/-! M148 Prop. 3. At a nonconstant slope the cubic differential equation
forces rational logarithmic residues. A quadratic over ℚ cannot vanish at
a root of the irreducible cubic. -/

public section
namespace QS.ThreefoldFibreProof
open Polynomial
open scoped Polynomial IntermediateField

@[expose] noncomputable def odeDen : ℚ[X] := 16*(32*X+41)

private theorem cubic_residue_impossible {a : ℂ} (ha : aeval a cubic = 0)
    (m : ℤ) (n : ℕ) (hn : 0 < n) :
    (m : ℂ)*aeval a cubic.derivative ≠ (n : ℂ)*aeval a odeDen := by
  intro h
  let R := C (m : ℚ)*cubic.derivative - C (n : ℚ)*odeDen
  have he : aeval a R = 0 := by simpa [R,sub_eq_zero] using h
  have hd : cubic ∣ R := by
    apply cubic_irreducible.dvd_iff_not_isCoprime.mpr
    rintro ⟨u,v,huv⟩
    have H := congrArg (aeval a) huv
    apply zero_ne_one (α := ℂ)
    simpa only [map_add,map_mul,map_one,ha,he,mul_zero,add_zero] using H
  have hdeg : R.natDegree ≤ 2 := by
    unfold R
    apply (natDegree_sub_le ..).trans
    apply max_le
    · apply (natDegree_C_mul_le ..).trans
      rw [natDegree_derivative,cubic_natDegree]
    · apply (natDegree_C_mul_le ..).trans
      unfold odeDen
      compute_degree!
  have hzero : R = 0 := by
    by_contra H
    have H' := natDegree_le_of_dvd hd H
    rw [cubic_natDegree] at H'
    omega
  have h2 := congrArg (fun f : ℚ[X] => f.coeff 2) hzero
  norm_num [R,cubic,odeDen,coeff_derivative,coeff_X_pow,coeff_X] at h2
  have hm : (m : ℚ) = 0 := by exact_mod_cast h2
  have h1 := congrArg (fun f : ℚ[X] => f.coeff 1) hzero
  norm_num [R,hm,odeDen] at h1
  exact (Nat.ne_of_gt hn) (by exact_mod_cast h1)

theorem no_transcendental_cubic_slope {F : Type*} [Field F] [Algebra ℂ F]
    (D : Derivation ℂ F F) (t u : F) (ht : t ≠ 0) (hDt : D t = t)
    (hu : Transcendental ℂ u) (ha : IsAlgebraic ℂ⟮u⟯ t)
    (hode : 16*(32*u+41)*D u = 96*u^3-632*u^2-1293*u-288) : False := by
  let P := cubic.map (algebraMap ℚ ℂ)
  let Q := odeDen.map (algebraMap ℚ ℂ)
  have hQ : Q ≠ 0 := by
    intro h
    have hc := congrArg (eval (0 : ℂ)) h
    norm_num [Q,odeDen] at hc
  have hq : aeval u Q ≠ 0 := fun h => hQ ((transcendental_iff_injective.mp hu) (h.trans (map_zero _).symm))
  have hdx : aeval u Q * D u = aeval u P := by simpa [P,Q,cubic,odeDen,map_ofNat] using hode
  obtain ⟨n,r,s,hn,hr,hs,H⟩ := rational_log_identity D u t 1 P Q hu ht ha hq hdx (by simpa using hDt)
  obtain ⟨a,ha'⟩ := IsAlgClosed.exists_aeval_eq_zero ℂ cubic (by
    rw [degree_eq_natDegree cubic_irreducible.ne_zero,cubic_natDegree]; decide)
  have hroot : P.IsRoot a := by simpa [Polynomial.IsRoot,P,eval_map_algebraMap] using ha'
  obtain ⟨m,hm⟩ := rational_log_residue a ((n : ℂ)*1) hr hs hroot H
  apply cubic_residue_impossible ha' m n hn
  simpa [P,Q,derivative_map,eval_map_algebraMap] using hm

private theorem algebraic_over_parameter {F : Type} [Field F] [Algebra ℂ F]
    (hdim : Algebra.trdeg ℂ F ≤ 1) (t : F) (ht : Transcendental ℂ t) (x : F) :
    IsAlgebraic ℂ⟮t⟯ x := by
  by_contra hx
  have H := (TStar.independent_pair_of_transcendental x t ht hx).cardinalMk_le_trdeg.trans hdim
  rw [Cardinal.mk_fin] at H
  norm_num at H

private theorem complex_constant_of_algebraic {F : Type} [Field F] [Algebra ℂ F] {u : F}
    (hu : IsAlgebraic ℂ u) : ∃ z : ℂ, algebraMap ℂ F z = u := by
  have hm := mem_algebraicClosure_iff.mpr hu
  rw [IntermediateField.eq_bot_of_isAlgClosed_of_isAlgebraic (algebraicClosure ℂ F)] at hm
  exact IntermediateField.mem_bot.mp hm

/-- In the constant-slope branch, dlog(c) = l dlog(t) forces l rational.
The order is computed on the rational parameter line, after descent. -/
theorem rational_euler_weight {F : Type} [Field F] [Algebra ℂ F] (D : Derivation ℂ F F)
    (t c : F) (l : ℂ) (ht : Transcendental ℂ t) (hc : c ≠ 0)
    (ha : IsAlgebraic ℂ⟮t⟯ c) (hDt : D t = t) (hDc : D c = algebraMap ℂ F l*c) :
    ∃ q : ℚ, (q : ℂ) = l := by
  obtain ⟨n,r,s,hn,hr,hs,H⟩ := rational_log_identity D t c l X 1 ht hc ha
    (by simp) (by simpa using hDt) hDc
  obtain ⟨m,hm⟩ := rational_log_residue 0 ((n : ℂ)*l) hr hs (by simp [IsRoot]) H
  refine ⟨(m : ℚ)/n,?_⟩
  push_cast
  apply (div_eq_iff (Nat.cast_ne_zero.mpr hn.ne')).mpr
  simpa [mul_comm] using hm

theorem rational_constant_slope {F : Type} [Field F] [CharZero F] [Algebra ℂ F]
    (D : Derivation ℂ F F) (t c u : F) (ht : Transcendental ℂ t) (hc : c ≠ 0)
    (hdim : Algebra.trdeg ℂ F ≤ 1) (hDt : D t = t) (hDc : D c = (-u/2)*c)
    (hu : IsAlgebraic ℂ u) : ∃ q : ℚ, algebraMap ℚ F q = u := by
  obtain ⟨v,rfl⟩ := complex_constant_of_algebraic hu
  obtain ⟨w,hw⟩ := rational_euler_weight D t c (-v/2) ht hc (algebraic_over_parameter hdim t ht c)
    hDt (by simpa [map_ofNat] using hDc)
  refine ⟨-2*w,?_⟩
  rw [IsScalarTower.algebraMap_apply ℚ ℂ F]
  apply congrArg (algebraMap ℂ F)
  change ((-2*w : ℚ) : ℂ) = v
  push_cast
  linear_combination -2*hw

/-- M148 (3.7), including its constant solutions, cannot occur together
with the position logarithmic derivative on an algebraic curve. -/
theorem cubic_slope_excluded {F : Type} [Field F] [CharZero F] [Algebra ℂ F] (D : Derivation ℂ F F)
    (t c u : F) (ht : Transcendental ℂ t) (hc : c ≠ 0) (hdim : Algebra.trdeg ℂ F ≤ 1)
    (hDt : D t = t) (hDc : D c = (-u/2)*c)
    (hode : 16*(32*u+41)*D u = 96*u^3-632*u^2-1293*u-288) : False := by
  by_cases hu : IsAlgebraic ℂ u
  · obtain ⟨w,hw⟩ := rational_constant_slope D t c u ht hc hdim hDt hDc hu
    obtain ⟨v,hv⟩ := complex_constant_of_algebraic hu
    rw [← hv,Derivation.map_algebraMap,mul_zero,hv,← hw] at hode
    apply cubic_no_rat_root w
    apply (algebraMap ℚ F).injective
    simpa only [map_sub,map_mul,map_pow,map_ofNat,map_zero] using hode.symm
  · exact no_transcendental_cubic_slope D t u ht.ne_zero hDt hu (algebraic_over_parameter hdim u hu t) hode

theorem quadratic_slope_excluded {F : Type} [Field F] [CharZero F] [Algebra ℂ F] (D : Derivation ℂ F F)
    (t c u : F) (ht : Transcendental ℂ t) (hc : c ≠ 0) (hdim : Algebra.trdeg ℂ F ≤ 1)
    (hDt : D t = t) (hDc : D c = (-u/2)*c) (heq : 96*u^2+104*u-81 = 0) : False := by
  have hu : IsAlgebraic ℂ u := ⟨quadratic.map (algebraMap ℚ ℂ),
    Polynomial.map_ne_zero quadratic_irreducible.ne_zero,by simpa [quadratic,map_ofNat] using heq⟩
  obtain ⟨w,hw⟩ := rational_constant_slope D t c u ht hc hdim hDt hDc hu
  apply quadratic_no_rat_root w
  apply (algebraMap ℚ F).injective
  simpa only [map_sub,map_add,map_mul,map_pow,map_ofNat,map_zero,hw] using heq

end QS.ThreefoldFibreProof
