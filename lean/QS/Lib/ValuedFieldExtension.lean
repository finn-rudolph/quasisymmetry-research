module

public import QS.Lib.DiscretePlace
public import Mathlib.FieldTheory.Separable
import Mathlib.Algebra.Polynomial.Lifts
import Mathlib.FieldTheory.Perfect
import Mathlib.RingTheory.Derivation.Basic

/-! Residues in an algebraic extension of discretely valued fields. -/

public section

namespace QS.TStar

variable {F L : Type} [Field F] [Field L] [Algebra F L]
  {ν : AddValuation F (WithTop ℤ)} {μ : AddValuation L (WithTop ℤ)} {e : ℕ}

theorem exists_polynomial_integral_coeff_one (x : L) (hx : IsAlgebraic F x) :
    ∃ q : Polynomial (valRing ν), (∃ n, q.coeff n = 1) ∧
      q.eval₂ ((algebraMap F L).comp (valRing ν).subtype) x = 0 := by
  classical
  obtain ⟨p,hp,hx⟩ := hx
  obtain ⟨n,hn,hmin⟩ := p.support.exists_min_image (fun j => ν (p.coeff j))
    (Polynomial.support_nonempty.mpr hp)
  have hc := Polynomial.mem_support_iff.mp hn
  let Q := Polynomial.C (p.coeff n)⁻¹ * p
  have hQ (j : ℕ) : (Q.coeff j) ∈ valRing ν := by
    rw [mem_valRing]
    change 0 ≤ ν ((Polynomial.C _ * p).coeff j)
    rw [Polynomial.coeff_C_mul, mul_comm, ← div_eq_mul_inv, ν.map_div]
    by_cases hj : j ∈ p.support
    · obtain ⟨m,hm⟩ := WithTop.ne_top_iff_exists.mp (ν.ne_top_iff.mpr hc)
      obtain ⟨k,hk⟩ := WithTop.ne_top_iff_exists.mp (ν.ne_top_iff.mpr (Polynomial.mem_support_iff.mp hj))
      have H := hmin j hj
      rw [← hm, ← hk, WithTop.coe_le_coe] at H
      rw [← hm, ← hk]
      change ((0 : ℤ) : WithTop ℤ) ≤ ((k - m : ℤ) : WithTop ℤ)
      exact WithTop.coe_le_coe.mpr (sub_nonneg.mpr H)
    · simp [Polynomial.notMem_support_iff.mp hj]
  obtain ⟨q,hq⟩ := (Polynomial.lifts_iff_set_range Q).mp
    ((Polynomial.lifts_iff_coeff_lifts (f := (valRing ν).subtype) Q).mpr
      fun j => ⟨⟨_, hQ j⟩, rfl⟩)
  refine ⟨q, ⟨n, Subtype.ext ?_⟩, ?_⟩
  · have H := congrArg (fun p : Polynomial F => p.coeff n) hq
    simpa [Q, hc] using H
  · rw [← Polynomial.eval₂_map, hq]
    change Polynomial.aeval x Q = 0
    simp [Q, hx]

/-- The homomorphism of valuation rings for an extension with positive ramification index. -/
@[expose] noncomputable def LiesOver.valRingMap (h : LiesOver μ ν e) : valRing ν →+* valRing μ :=
  ((algebraMap F L).comp (valRing ν).subtype).codRestrict (valRing μ).toSubring
    fun u => (mem_valRing _ _).mpr ((h.2 u).symm ▸ nsmul_nonneg ((mem_valRing _ _).mp u.2) e)

theorem LiesOver.isLocalHom_valRingMap (h : LiesOver μ ν e) : IsLocalHom h.valRingMap := by
  constructor
  intro u hu
  apply (IsLocalRing.residue_ne_zero_iff_isUnit u).mp
  apply (resMap_ne_zero_iff _).mpr
  have H := (resMap_ne_zero_iff (h.valRingMap u)).mp
    ((IsLocalRing.residue_ne_zero_iff_isUnit _).mpr hu)
  change μ (algebraMap F L (u : F)) = 0 at H
  rw [h.2] at H
  by_contra hn
  have hp : 0 < ν (u : F) := lt_of_le_of_ne ((mem_valRing _ _).mp u.2) (Ne.symm hn)
  exact (ne_of_gt (nsmul_pos hp h.1.ne')) H

@[expose] noncomputable def LiesOver.resFieldMap (h : LiesOver μ ν e) : ResField ν →+* ResField μ :=
  let := h.isLocalHom_valRingMap
  IsLocalRing.ResidueField.map h.valRingMap

theorem LiesOver.resFieldMap_resMap (h : LiesOver μ ν e) (u : valRing ν) :
    h.resFieldMap (resMap ν u) = resMap μ (h.valRingMap u) := rfl

theorem LiesOver.isAlgebraic_resField (h : LiesOver μ ν e) [Algebra.IsAlgebraic F L] :
    let := h.resFieldMap.toAlgebra
    Algebra.IsAlgebraic (ResField ν) (ResField μ) := by
  let := h.resFieldMap.toAlgebra
  constructor
  intro y
  obtain ⟨u,rfl⟩ := IsLocalRing.residue_surjective (R := valRing μ) y
  obtain ⟨q,⟨n,hn⟩,hq⟩ := exists_polynomial_integral_coeff_one (ν := ν) (u : L)
    (Algebra.IsAlgebraic.isAlgebraic _)
  refine ⟨q.map (resMap ν), ?_, ?_⟩
  · intro he
    have H := congrArg (fun p : Polynomial (ResField ν) => p.coeff n) he
    simp [hn] at H
  · have hq' : q.eval₂ h.valRingMap u = 0 := by
      apply Subtype.ext
      exact (Polynomial.hom_eval₂ q h.valRingMap (valRing μ).subtype u).trans hq
    change (q.map (resMap ν)).eval₂ h.resFieldMap (resMap μ u) = 0
    rw [Polynomial.eval₂_map]
    exact (Polynomial.hom_eval₂ q h.valRingMap (resMap μ) u).symm.trans (by rw [hq',map_zero])

/-- A derivation killing the coefficient field kills its separable algebraic extension. -/
theorem derivation_eq_zero_of_separable {R k E : Type*} [CommRing R] [Field k] [Field E]
    [Algebra k E] [Algebra R E] [Algebra.IsSeparable k E]
    (D : Derivation R E E) (h : ∀ c : k, D (algebraMap k E c) = 0) : D = 0 := by
  let d : Derivation k E E :=
    { toFun := D
      map_add' := D.map_add
      map_smul' := fun c x => by
        simp only [RingHom.id_apply, Algebra.smul_def, D.leibniz, h, mul_zero, add_zero, Algebra.algebraMap_self, RingHom.id_apply]
      map_one_eq_zero' := D.map_one_eq_zero
      leibniz' := D.leibniz }
  ext x
  have H := d.map_aeval (minpoly k x) x
  rw [minpoly.aeval, map_zero, smul_eq_mul] at H
  have hn := Polynomial.Separable.aeval_derivative_ne_zero
    (Algebra.IsSeparable.isSeparable k x) (minpoly.aeval k x)
  exact (mul_eq_zero.mp H.symm).resolve_left hn

end QS.TStar
