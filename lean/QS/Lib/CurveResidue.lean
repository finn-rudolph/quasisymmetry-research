module

public import QS.Lib.DivisorialCoefficientField
public import QS.Lib.IntegralDerivationTaylor
public import QS.Lib.PlaceShiftBounds
import Mathlib.Analysis.Complex.Polynomial.Basic

/-! Residues and transversal derivations at complex curve places. -/

public section

namespace QS.TStar

variable {F : Type} [Field F] [Algebra ℂ F] {ν : AddValuation F (WithTop ℤ)}

/-- Residual independence can equivalently be tested using polynomial evaluation in the
ordinary residue field. -/
theorem residueIndep_iff (hp : IsPlace ν) {ι : Type} (g : ι → valRing ν) :
    let := ((resMap ν).comp (placeConstants hp)).toAlgebra
    ResidueIndep ν (fun i => (g i : F)) ↔ AlgebraicIndependent ℂ (fun i => resMap ν (g i)) := by
  let := (placeConstants hp).toAlgebra
  let := ((resMap ν).comp (placeConstants hp)).toAlgebra
  have hval (p : MvPolynomial ι ℂ) :
      (MvPolynomial.aeval g p : valRing ν).val = MvPolynomial.aeval (fun i => (g i : F)) p :=
    MvPolynomial.map_aeval g (valRing ν).subtype p
  have hres (p : MvPolynomial ι ℂ) : resMap ν (MvPolynomial.aeval g p) =
      MvPolynomial.aeval (fun i => resMap ν (g i)) p :=
    MvPolynomial.map_aeval g (resMap ν) p
  dsimp only
  rw [algebraicIndependent_iff]
  constructor
  · intro h p hz
    by_contra hn
    exact ((resMap_ne_zero_iff _).mpr (hval p ▸ h.2 p hn)) ((hres p).trans hz)
  · refine fun h => ⟨fun i => (mem_valRing _ _).mp (g i).2, fun p hn => ?_⟩
    rw [← hval, ← resMap_ne_zero_iff, hres]
    exact fun H => hn (h p H)

theorem residueConstants_bijective (hp : IsPlace ν) (htr : Algebra.trdeg ℂ F = 1) :
    Function.Bijective ((resMap ν).comp (placeConstants hp)) := by
  let i := (resMap ν).comp (placeConstants hp)
  let := i.toAlgebra
  obtain ⟨r,hr,_,hmax⟩ := hp.divisorial
  have hr0 : r = 0 := by
    rw [htr] at hr
    exact_mod_cast ((Cardinal.add_one_inj.mp (show (0 : Cardinal)+1 = r+1 by simpa using hr)).symm)
  subst r
  let : Algebra.IsAlgebraic ℂ (ResField ν) := ⟨fun x => by
    by_contra h
    obtain ⟨u,rfl⟩ := IsLocalRing.residue_surjective (R := valRing ν) x
    apply hmax
    refine ⟨fun _ => (u : F), (residueIndep_iff hp (fun _ => u)).mpr ?_⟩
    exact (algebraicIndependent_unique_type_iff (ι := Fin 1)).mpr h⟩
  exact IsAlgClosed.algebraMap_bijective_of_isIntegral

/-- In residue transcendence degree zero the graded derivation is zero. -/
theorem curve_transversal_of_exact (hp : IsPlace ν) (htr : Algebra.trdeg ℂ F = 1)
    (D : Derivation ℂ F F) {s : ℤ} (hs : IsExactShift ν D s) : IsTransversal ν D s := by
  obtain ⟨z,hz⟩ := hp.normalized
  obtain ⟨d,φ,hg⟩ := exists_graded_of_hasShift D hz hs.1
  have hd : d = 0 := by
    ext x
    obtain ⟨c,rfl⟩ := (residueConstants_bijective hp htr).surjective x
    change d (resMap ν (placeConstants hp c)) = 0
    rw [hg.1 _ 0 (by change (0 : F) = z ^ (-s) * D (algebraMap ℂ F c); simp),map_zero]
  exact (isTransversal_iff_graded hp hz hs.1 hg).mpr
    ⟨hd,fun hφ => hs.2 (HasShift.succ_of_zero_graded D hs.1 hz (hφ ▸ hd ▸ hg))⟩

/-- Division by the derivative of a uniformizer gives an integral derivation sending it to one. -/
theorem transversal_parameter_derivation {D : Derivation ℂ F F} {p : F}
    (hz : ν p = 1) {s : ℤ} (hs : IsTransversal ν D s) :
    ∃ d : Derivation ℂ F F, d p = 1 ∧ (∀ x, 0 ≤ ν x → 0 ≤ ν (d x)) ∧
      ∀ x, D x = D p * d x := by
  have hv : ν (D p) = ((1+s : ℤ) : WithTop ℤ) := by
    simpa only [hz, WithTop.coe_add, WithTop.coe_one] using hs.1 p (by simp [hz]) (by simp [hz])
  have hn : D p ≠ 0 := ν.ne_top_iff.mp (by simp [hv])
  let d := (D p)⁻¹ • D
  refine ⟨d, by simp [d,hn], ?_, fun x => by simp [d,hn]⟩
  intro x hx
  change 0 ≤ ν ((D p)⁻¹ * D x)
  rw [ν.map_mul,ν.map_inv,hv]
  by_cases hx0 : x = 0
  · simp [hx0]
  have hbound : ((1+s : ℤ) : WithTop ℤ) ≤ ν (D x) := by
    by_cases hu : ν x = 0
    · have H := hs.2 x hu
      cases hv' : ν (D x) using WithTop.recTopCoe with
      | top => exact le_top
      | coe n => rw [hv',WithTop.coe_lt_coe] at H; exact WithTop.coe_le_coe.mpr (by omega)
    · obtain ⟨n,hn⟩ := WithTop.ne_top_iff_exists.mp (ν.ne_top_iff.mpr hx0)
      have hpos : (0 : ℤ) < n := WithTop.coe_lt_coe.mp (hn ▸ lt_of_le_of_ne hx (Ne.symm hu))
      rw [hs.1 x hu (ν.ne_top_iff.mpr hx0), ← hn, ← WithTop.coe_add]
      exact WithTop.coe_le_coe.mpr (by omega)
  exact (show (0 : WithTop ℤ) = -((1+s : ℤ) : WithTop ℤ) + ((1+s : ℤ) : WithTop ℤ) from
    congrArg (fun i : ℤ => (i : WithTop ℤ)) (neg_add_cancel (1+s)).symm).le.trans
    (add_le_add le_rfl hbound)

end QS.TStar
