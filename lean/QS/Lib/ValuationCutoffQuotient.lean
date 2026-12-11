module

public import QS.Lib.GradedDerivation
public import Mathlib.RingTheory.Ideal.Quotient.Operations
import Mathlib.Tactic

/-! A derivation preserving every order induces a derivation on each truncated
valuation ring. Its further reduction to the residue field detects units. -/

public section
namespace QS.TStar
variable {F : Type} [Field F] {ν : AddValuation F (WithTop ℤ)}

@[expose] def cutoffIdeal (ν : AddValuation F (WithTop ℤ)) (n : ℤ) : Ideal (valRing ν) where
  carrier := {x | (n : WithTop ℤ) < ν (x : F)}
  zero_mem' := by simp
  add_mem' := fun ha hb => (lt_min ha hb).trans_le (ν.map_add _ _)
  smul_mem' := by
    intro x y hy
    change (n : WithTop ℤ) < ν ((x:F)*(y:F))
    rw [ν.map_mul]
    exact hy.trans_le (le_add_of_nonneg_left ((mem_valRing _ _).mp x.2))

@[expose] noncomputable def cutoffResidue {n : ℤ} (hn : 0 ≤ n) :
    ((valRing ν) ⧸ cutoffIdeal ν n) →+* ResField ν :=
  Ideal.Quotient.lift _ (resMap ν) fun x hx => (resMap_eq_zero_iff x).mpr
    ((WithTop.coe_nonneg.mpr hn).trans_lt hx)

theorem cutoff_isUnit_iff {n : ℤ} (hn : 0 ≤ n) (x : (valRing ν) ⧸ cutoffIdeal ν n) :
    IsUnit x ↔ cutoffResidue hn x ≠ 0 := by
  obtain ⟨a,rfl⟩ := Ideal.Quotient.mk_surjective x
  constructor
  · intro h
    exact (h.map (cutoffResidue hn)).ne_zero
  · intro h
    change resMap ν a ≠ 0 at h
    exact ((IsLocalRing.residue_ne_zero_iff_isUnit a).mp h).map _

variable [Algebra ℂ F]

theorem cutoff_derivation (hν : IsPlace ν) (E : Derivation ℂ F F)
    (hr : ∀ z, ν z ≤ ν (E z)) (n : ℤ) :
    letI := ((placeConstants hν).comp (algebraMap ℚ ℂ)).toAlgebra
    ∃ (d : Derivation ℚ (valRing ν) (valRing ν))
      (d' : Derivation ℚ ((valRing ν) ⧸ cutoffIdeal ν n) ((valRing ν) ⧸ cutoffIdeal ν n)),
      (∀ x : valRing ν, (d x:F) = E (x:F)) ∧
      ∀ x : valRing ν, d' (Ideal.Quotient.mk _ x) = Ideal.Quotient.mk _ (d x) := by
  letI := ((placeConstants hν).comp (algebraMap ℚ ℂ)).toAlgebra
  let d : Derivation ℚ (valRing ν) (valRing ν) := {
    toFun := fun z => ⟨E (z:F),(mem_valRing _ _).mpr (((mem_valRing _ _).mp z.2).trans (hr _))⟩
    map_add' := fun _ _ => Subtype.ext (map_add E _ _)
    map_smul' := by
      intro q z
      apply Subtype.ext
      change E (algebraMap ℂ F (algebraMap ℚ ℂ q)*(z:F)) = _ * _
      rw [E.leibniz,E.map_algebraMap,smul_eq_mul,smul_eq_mul,mul_zero,add_zero]
      rfl
    map_one_eq_zero' := Subtype.ext E.map_one_eq_zero
    leibniz' := fun _ _ => Subtype.ext (E.leibniz _ _) }
  let π := Ideal.Quotient.mkₐ ℚ (cutoffIdeal ν n)
  have hπ : Function.Surjective π := Ideal.Quotient.mk_surjective
  have hk (x : valRing ν) (hx : π x = 0) : π (d x) = 0 :=
    Ideal.Quotient.eq_zero_iff_mem.mpr (((Ideal.Quotient.eq_zero_iff_mem.mp hx :
      (n : WithTop ℤ) < ν (x:F))).trans_le (hr _))
  exact ⟨d,Derivation.liftOfSurjective hπ hk,fun _ => rfl,Derivation.liftOfSurjective_apply hπ hk⟩

end QS.TStar
