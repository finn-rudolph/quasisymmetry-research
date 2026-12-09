module

public import QS.Statements.ProfileRelation
public import QS.Statements.LevelTwo
public import QS.Statements.Level2

@[expose] public section

namespace QS

/-- The frozen `QS.Level2` from the hierarchy (`rounds/R19/formalization_plan/plan.md`, track H, H2): a profile
around the arc satisfies the profile relation (`ProfileRelation`) and makes every level hold, and level 2 in the
tube is (L2) (`LevelTwo`). -/
def Level2OfLevels : Prop := ProfileRelation → LevelTwo → Level2

end QS
