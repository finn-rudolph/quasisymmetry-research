module

public import QS.Statements.CollisionProfiles_witness

public theorem QS.CollisionProfiles_witness.proof : QS.CollisionProfiles_witness := by
  intro g K
  refine ⟨⟨1, 1, 0, 0, 0, 4+g, 0, 0, K/2, 0, 0, 0, 0, 0⟩, rfl, rfl, ?_, ?_⟩
  · unfold TStar.Grading.profileG
    dsimp
    ring
  · unfold TStar.Grading.profileK
    dsimp
    ring
