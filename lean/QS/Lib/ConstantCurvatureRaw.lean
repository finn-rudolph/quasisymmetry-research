module

public import QS.Proofs.ChartRowSpecialization
public import QS.Proofs.TStarPrimes
import Mathlib.RingTheory.Jacobson.Ring
import Mathlib.Analysis.Complex.Polynomial.Basic

/-! Reverse transport of the mixed Bishop rows to a prime chart at frame scale one.
The packed division identities apply at every complex point. Closed points detect
membership in the prime since the Laurent chart is of finite type. -/

@[expose] public section
namespace QS.TStar.FixedCurvature
open Cert Cert.ChartRowCert ChartRows

noncomputable section

/-- The raw Bishop alphabet in the Laurent chart with K = 1. -/
def rawLetter (k : Constants ℂ) : ℕ → ChartRing
  | 0 => algebraMap ℂ _ Complex.I
  | 1 => 1
  | 2 => proj (xi 0)
  | 3 => 1
  | 4 => coord .t
  | 5 => coord .a
  | 6 => coord .a * proj (xi 0) + algebraMap ℂ _ k.dl
  | n+7 =>
    if n < 13 then chartVal k (n+8) else
      let j := n-13
      if j%2 = 0 then coord .t * coord .c * ringJet k false (j/2)
      else coord .d * proj (xi 0) * ringJet k true (j/2)

theorem mem_prime_of_complex_points (I : Ideal ChartRing) [I.IsPrime] (f : ChartRing)
    (h : ∀ φ : ChartRing →ₐ[ℂ] ℂ, I ≤ RingHom.ker φ.toRingHom → φ f = 0) : f ∈ I := by
  classical
  let e : Fin 7 → Coord := ![.t,.c,.d,.a,.u,.v,.eta]
  let : Finite Coord := Finite.of_surjective e (fun i => by
    cases i <;> first | exact ⟨0,rfl⟩ | exact ⟨1,rfl⟩ | exact ⟨2,rfl⟩ | exact ⟨3,rfl⟩ | exact ⟨4,rfl⟩ | exact ⟨5,rfl⟩ | exact ⟨6,rfl⟩)
  let : Algebra.FiniteType ℂ ChartRing :=
    Algebra.FiniteType.of_surjective proj (Ideal.Quotient.mkₐ_surjective ℂ relations)
  let : IsJacobsonRing ChartRing := isJacobsonRing_of_finiteType (A := ℂ)
  rw [← Ideal.IsPrime.radical (I := I) inferInstance, I.radical_eq_jacobson]
  apply Ideal.mem_sInf.mpr
  rintro M ⟨hle,hm⟩
  letI : M.IsMaximal := hm
  letI := Ideal.Quotient.field M
  let : Algebra.FiniteType ℂ (ChartRing ⧸ M) :=
    Algebra.FiniteType.of_surjective _ (Ideal.Quotient.mkₐ_surjective ℂ M)
  let : Module.Finite ℂ (ChartRing ⧸ M) := finite_of_finite_type_of_isJacobsonRing _ _
  let iso := AlgEquiv.ofBijective (Algebra.ofId ℂ (ChartRing ⧸ M))
    (IsAlgClosed.algebraMap_bijective_of_isIntegral (k := ℂ) (K := ChartRing ⧸ M))
  let φ := iso.symm.toAlgHom.comp (Ideal.Quotient.mkₐ ℂ M)
  have ker (g : ChartRing) : φ g = 0 ↔ g ∈ M := by
    change iso.symm (Ideal.Quotient.mk M g) = 0 ↔ _
    rw [map_eq_zero_iff _ iso.symm.injective, Ideal.Quotient.eq_zero_iff_mem]
  exact (ker f).mp (h φ (fun g hg => (ker g).mpr (hle hg)))

theorem map_raw (k : Constants ℂ) (φ : ChartRing →ₐ[ℂ] ℂ) (i : ℕ) :
    φ (rawLetter k i) = rawAt (fun j => φ (chartVal k j)) 1 Complex.I
      (fun b n => φ (ringJet k b n)) i := by
  have ht := congrArg φ coord_t_mul_inv
  rw [map_mul,map_one] at ht
  have hi := eq_inv_of_mul_eq_one_right ht
  match i with
  | 0 | 1 | 2 | 3 | 4 | 5 | 6 =>
    simp [rawLetter,rawAt,chartVal,hi,div_eq_mul_inv]
  | n+7 =>
    simp only [rawLetter,rawAt]
    split <;> rename_i hn
    · rfl
    · split <;> simp [chartVal,hi,div_eq_mul_inv]

theorem mixed_raw_mem (k : Constants ℂ) (I : Ideal ChartRing) [I.IsPrime]
    (hs : IsDStable k I) (hj : J k ≤ I) (j : Fin 4) :
    eval (rawLetter k) (rawTarget j) ∈ I := by
  apply mem_prime_of_complex_points
  intro φ hφ
  let v := fun i => φ (chartVal k i)
  let jet := fun b n => φ (ringJet k b n)
  let X := ambient v 1 Complex.I jet
  have ht : v 0 ≠ 0 := (isUnit_coord_t.map φ).ne_zero
  have hc : v 1 ≠ 0 := (isUnit_coord_c.map φ).ne_zero
  have hd : v 2 ≠ 0 := (isUnit_coord_d.map φ).ne_zero
  have hr : ∀ i, eval X (rel i) = 0 := relations_at k φ 1 Complex.I ht one_ne_zero
  have trans : 1048576 * mono X 5986310706507378352962293074805895248510699698135072 *
      eval (fun i => X (23+i)) (rawTarget j) = (scale j : ℂ) * mono X (shift j) * eval X (target j) := by
    fin_cases j
    · exact H03Transfer X hr
    · exact W12Transfer X hr
    · exact W21Transfer X hr
    · exact H04Transfer X hr
  have htable : checkTable x91Alph 1052688 1 (rowTable j) (target j) = true := by
    fin_cases j
    · exact H03Table
    · exact W12Table
    · exact W21Table
    · exact H04Table
  have hbound : (target j).all (fun t => t.2 < 256^21) = true := by fin_cases j <;> decide +kernel
  have hscale : (rowTable j).scale ≠ 0 := by fin_cases j <;> decide +kernel
  have hrow : φ (row k j) = 0 := hφ ((J_le_iff_rows hs).mp hj j)
  rw [row,proj_specialize,map_mul] at hrow
  have hnum := (mul_eq_zero.mp hrow).resolve_left (by
    change φ.toRingHom _ ≠ 0
    rw [RingHom.map_rat_algebraMap φ.toRingHom]
    exact (map_ne_zero_iff _ (algebraMap ℚ ℂ).injective).mpr hscale)
  have htab := congrArg φ.toRingHom (chart_table k htable)
  simp only [Int.cast_one,one_mul,map_eval,map_mul,map_mono,AlgHom.toRingHom_eq_coe,
    RingHom.coe_coe,hnum,mul_zero] at htab
  rw [eval_ambient _ _ _ _ _ hbound,htab,mul_zero] at trans
  have hp : mono X 5986310706507378352962293074805895248510699698135072 ≠ 0 := by
    rw [mon5986310706507378352962293074805895248510699698135072]
    simp [X,ambient,ht,hc,hd]
  have hzero := (mul_eq_zero.mp trans).resolve_left (mul_ne_zero (by norm_num) hp)
  change φ.toRingHom (eval _ _) = 0
  rw [map_eval]
  convert hzero using 2
  funext i
  exact (map_raw k φ i).trans (raw_ambient _ _ _ _ _).symm

end
end QS.TStar.FixedCurvature
