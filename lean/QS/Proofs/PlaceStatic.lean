module

public import QS.Statements.PlaceStatic
import QS.Lib.WeightedPlaceEvaluation

namespace QS
open TStar MvPolynomial

public theorem PlaceStatic.proof : PlaceStatic := by
  intro _ _ _ _ F _ _ _ _ _ ν _ z hz r y η w hy hη C hc P N hN
  let c := integralCoefficients C hc
  have hscale (i) : 0 ≤ ν (z ^ w i * y i) := (val_uniformizer_mul_le hz 0 _ _).mpr
    (by simpa using hy i)
  let l (i) : valRing ν := ⟨z ^ w i * y i, (mem_valRing _ _).mpr (hscale i)⟩
  let e (i) : valRing ν := ⟨η i, (mem_valRing _ _).mpr <| by
    simpa using ν.map_le_sub (hscale i) (hη i).le⟩
  have he (i) : resMap ν (l i) = resMap ν (e i) := by
    rw [← sub_eq_zero, ← map_sub]
    exact (resMap_eq_zero_iff _).mpr (hη i)
  obtain ⟨g, hg, hres⟩ := weighted_evaluation_residue hz c y w l (fun _ => rfl) P N hN
  let Q := weightedHomogeneousComponent w N P
  let b := eval₂ c e Q
  have hb : (b : F) = eval₂ C.subtype η Q := hom_eval₂ Q c (valRing ν).subtype e
  change (g : F) = z ^ N * eval₂ C.subtype y P at hg
  refine ⟨hg ▸ (mem_valRing _ _).mp g.2, ?_⟩
  have hzero : resMap ν (g-b) = 0 := by
    rw [map_sub, sub_eq_zero, hres]
    simp only [b, Q, hom_eval₂, he]
  change 0 < ν (z ^ N * eval₂ C.subtype y P - eval₂ C.subtype η Q)
  rw [← hg, ← hb]
  exact (resMap_eq_zero_iff _).mp hzero

end QS
