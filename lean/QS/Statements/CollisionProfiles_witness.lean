module

public import QS.Defs.TStarGradings

@[expose] public section

namespace QS

open TStar TStar.Grading

/-- Witness for M165 n0.tex Lemma 12 and M162 q.md §6. On the normalized guarded slice
the two collision parameters g and k take every prescribed pair of complex values. -/
def CollisionProfiles_witness : Prop :=
  ∀ g K : ℂ, ∃ p : Constants ℂ, p.dl = 1 ∧ p.hF = 1 ∧ profileG p = g ∧ profileK p = K

end QS
