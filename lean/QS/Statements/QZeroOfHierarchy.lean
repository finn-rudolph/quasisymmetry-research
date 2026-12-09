module

public import QS.Statements.ProfileRelation
public import QS.Statements.LevelTwo
public import QS.Statements.Hierarchy
public import QS.Statements.QZeroJets
public import QS.Statements.QZero

@[expose] public section

namespace QS

/-- The frozen `QS.QZero` from the hierarchy (`rounds/R19/formalization_plan/plan.md`, track H, H4;
`swarm/M156/composition.tex` §4, Lemma `lem:orbit` (b), and §5): a profile around the arc satisfies the profile
relation and makes every level hold; level 2 gives (L2) and `Im(K̄ g) ≠ 0`; the rows of levels 3 and 4 vanish along
the arc (`Hierarchy`), at `Q ≡ 0`; and `QZeroJets` makes `K K̄` and `g / K` constant. -/
def QZeroOfHierarchy : Prop := ProfileRelation → LevelTwo → Hierarchy → QZeroJets → QZero

end QS
