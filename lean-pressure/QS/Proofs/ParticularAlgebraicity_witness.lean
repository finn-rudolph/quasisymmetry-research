module

public import QS.Statements.ParticularAlgebraicity_witness
import QS.Proofs.QuarticExampleMoving
import QS.Proofs.CubicExample
import QS.Proofs.CubicExampleRows
import QS.Proofs.DiskRowsIncrements
import QS.Proofs.CubicFirstExclusionArc

namespace QS

open CubicExample

/-- At full speed all pairs through four vanish. At half speed the
residual left by deleting degree three is a nonconstant first harmonic. -/
public theorem ParticularAlgebraicity_witness.proof : ParticularAlgebraicity_witness := by
  constructor
  · obtain ⟨d, _, _, hr, hm, hp, h5, hc, _, hs, _⟩ := QuarticExample.fullSpeed
    refine ⟨d, hr, analytic hr hc, hm, fun j m hj => hp j m (by omega), h5.1, hs,
      fun l => ⟨full_zero hc l, ?_⟩⟩
    have hz (m : ℕ) (h : TransportPairs.slot 3 m) :=
      (hp 3 m (by decide) h l (Set.mem_univ _)).1
    rw [h5.cubic_residual (DiskRows.increments hr) l (Set.mem_univ _),
      hz 1 (by unfold TransportPairs.slot; decide), hz 3 (by unfold TransportPairs.slot; decide)]
    simp
  · obtain ⟨d,h⟩ := halfSpeed inverse rows
    exact ⟨d, h.regular, h.analytic, h.moves, h.particular, h.p5, h.positive, h.pressure, h.gc,
      h.present, h.absent, h.trig, h.residual, h.varies⟩

end QS
