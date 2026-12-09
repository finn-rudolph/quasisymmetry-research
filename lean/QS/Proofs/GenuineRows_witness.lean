module

public import QS.Statements.GenuineRows_witness
public import QS.Proofs.GenuineRows_witness_levels
public import QS.Proofs.ProfileRelation

/-! The witness `QS.GenuineRows_witness`, from the profile relation `QS.ProfileRelation` (not yet proved): the arc,
frame and profile of `QS.GenuineRows_witness_levels`; the profile relation to infinite order at `(1, 0)` is what
`QS.ProfileRelation` says of this profile. -/

@[expose] public section

namespace QS

open NWitness AxisWitness

/-- The hypotheses of `GenuineRows` are met together, with level 5, if the profile relation holds for profiles. -/
theorem GenuineRows_witness_of_profileRelation (hD : ProfileRelation) : GenuineRows_witness := by
  obtain ⟨U, h, w, hprof, hU⟩ := exists_profile_B1
  have hI : circle '' Set.Ioo (0 : ℝ) 1 ⊆ U := (Set.image_subset_range _ _).trans hU
  exact ⟨offAxis, Bnu 1, circle, 0, 1, inward, fun _ => ez, h, w, zero_lt_one, isVacuumArc_B1,
    isBishopFrameOn_circle.mono (Set.subset_univ _),
    hD offAxis (Bnu 1) circle 0 1 isVacuumArc_B1 zero_lt_one U h w hprof hI,
    fun s _ => by rw [complexCurvature_circle]; exact one_ne_zero, isLevel_of_isProfile hprof hI 5⟩

theorem GenuineRows_witness.proof : GenuineRows_witness :=
  GenuineRows_witness_of_profileRelation ProfileRelation.proof

end QS
