module

public import QS.Statements.PlaceLemma_witness
import QS.Lib.ChartCoordinatePlace
import QS.Lib.MovingDerivation
import QS.Proofs.PlaceInduced
import QS.Proofs.PlaceShift
import QS.Proofs.TStar4RowsOnly

open QS.TStar in
public theorem QS.PlaceLemma_witness.proof : QS.PlaceLemma_witness := by
  obtain ⟨k,hk,P,_,i,hi⟩ := TStar4RowsOnly.proof
  let : IsDomain ChartRing := isDomain_chartRing
  have hst : IsDStable k ⊥ := fun x hx => by
    rw [Ideal.mem_bot] at hx ⊢
    simp [hx]
  have hm : Moving k ⊥ := ⟨i,fun h => hi (by rw [Ideal.mem_bot.mp h,map_zero])⟩
  obtain ⟨D,hD,_⟩ := PlaceInduced.proof k ⊥ inferInstance hst ChartField
  obtain ⟨ν,hp,hz,_,_⟩ := chart_coordinate_place .t
  refine ⟨k,hk,inferInstance,hst,hm,D,hD,hm.exists_induced_ne_zero hD,ν,hp,?_,?_⟩
  · change 0 < ν (fieldCoord .t)
    simp [hz]
  · exact (PlaceShift.proof k ⊥ inferInstance hst ChartField D hD ν hp).1
