module

public import Mathlib.RingTheory.Polynomial.GaussLemma
public import Mathlib.Algebra.Polynomial.SpecificDegree
public import Mathlib.Algebra.Field.ZMod

public section
namespace QS.Cert
open Polynomial

/-- A primitive factor which becomes constant in a degree-preserving reduction is a unit. -/
private theorem unit_factor {S : Type*} [CommRing S] [IsDomain S] (φ : ℤ →+* S)
    {a : Polynomial ℤ} (ha : a.IsPrimitive) (hl : φ a.leadingCoeff ≠ 0)
    (hu : IsUnit (a.map φ)) : IsUnit a := by
  have hd := natDegree_eq_zero_of_isUnit hu
  rw [natDegree_map_of_leadingCoeff_ne_zero φ hl] at hd
  have he := eq_C_of_natDegree_eq_zero hd
  rw [he]
  exact isUnit_C.mpr (isPrimitive_iff_isUnit_of_C_dvd.mp ha _ (he ▸ dvd_rfl))

/-- Degree-preserving irreducibility modulo a prime lifts to the rational polynomial,
also for a numerator with nontrivial content. -/
theorem rat_irreducible_of_reduction {p : ℕ} [Fact p.Prime] (f : Polynomial ℤ)
    (hl : (f.leadingCoeff : ZMod p) ≠ 0)
    (hi : Irreducible (f.map (Int.castRingHom (ZMod p)))) :
    Irreducible (f.map (Int.castRingHom ℚ)) := by
  let φ := Int.castRingHom (ZMod p)
  have hl' : φ f.leadingCoeff ≠ 0 := hl
  have he := f.eq_C_content_mul_primPart
  rw [he, leadingCoeff_mul, leadingCoeff_C, map_mul] at hl'
  have hc := left_ne_zero_of_mul hl'
  have hpart := right_ne_zero_of_mul hl'
  have hmod : Irreducible (f.primPart.map φ) := by
    change Irreducible (f.map φ) at hi
    rw [he, Polynomial.map_mul, map_C, mul_comm, irreducible_mul_isUnit
      (isUnit_C.mpr (isUnit_iff_ne_zero.mpr hc))] at hi
    exact hi
  have hirr : Irreducible f.primPart := by
    refine ⟨fun h => hmod.not_isUnit (h.map (mapRingHom φ)), fun a b hab => ?_⟩
    rw [hab, leadingCoeff_mul, map_mul] at hpart
    exact (hmod.isUnit_or_isUnit (by rw [hab, Polynomial.map_mul])).imp
      (unit_factor φ (isPrimitive_of_dvd f.isPrimitive_primPart ⟨b,hab⟩) (left_ne_zero_of_mul hpart))
      (unit_factor φ (isPrimitive_of_dvd f.isPrimitive_primPart (Dvd.intro_left a hab.symm))
        (right_ne_zero_of_mul hpart))
  have hcQ : Int.castRingHom ℚ f.content ≠ 0 := by
    change (f.content : ℚ) ≠ 0
    exact_mod_cast (fun h => hc (by rw [h, map_zero]) : f.content ≠ 0)
  rw [he, Polynomial.map_mul, map_C, mul_comm,
    irreducible_mul_isUnit (isUnit_C.mpr (isUnit_iff_ne_zero.mpr hcQ))]
  exact (IsPrimitive.Int.irreducible_iff_irreducible_map_cast f.isPrimitive_primPart).mp hirr

end QS.Cert
