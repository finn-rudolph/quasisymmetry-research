module

public import QS.Statements.PlaceGraded
import QS.Lib.GradedDerivation

namespace QS
open TStar

public theorem PlaceGraded.proof : PlaceGraded := by
  intro _ _ _ _ F _ _ _ _ _ D _ ν hp s z hz
  refine ⟨exists_graded_of_hasShift D hz, ?_, ?_⟩
  · constructor
    · intro ht
      have hs := ht.hasShift (map_zero D)
      obtain ⟨d, φ, h⟩ := exists_graded_of_hasShift D hz hs
      exact ⟨hs, d, φ, h, (isTransversal_iff_graded hp hz hs h).mp ht⟩
    · rintro ⟨hs, d, φ, h, hd, hφ⟩
      exact (isTransversal_iff_graded hp hz hs h).mpr ⟨hd, hφ⟩
  · intro E he hr ⟨g, hg, hunit⟩
    have hscale (x : F) : z ^ (-s) * D x = E x := by
      rw [he, ← mul_assoc, ← zpow_add₀ (uniformizer_ne_zero hz)]
      simp
    have hs : HasShift ν D s := (hasShift_iff_regular_scaled D hz).mpr (by
      change IsDRegular ν (fun x => z ^ (-s) * D x)
      simpa only [hscale] using hr)
    refine ⟨hs, fun d φ h => ?_⟩
    have aux (a b : valRing ν) (H : (b : F) = E a) : d (resMap ν a) = resMap ν b :=
      h.1 a b (H.trans (hscale a).symm)
    refine ⟨?_, aux⟩
    let a : valRing ν := ⟨g, (mem_valRing _ _).mpr hg⟩
    let b : valRing ν := ⟨E g, (mem_valRing _ _).mpr hunit.ge⟩
    have hne := (resMap_ne_zero_iff b).mpr hunit
    intro hzero
    exact hne ((aux a b rfl).symm.trans (by simp [hzero]))

end QS
