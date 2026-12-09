module

public import QS.Statements.ProfileRelation
public import QS.Statements.LevelTwo
public import QS.Statements.Hierarchy
public import QS.Statements.ChartIdentities
public import QS.Statements.Bridge

@[expose] public section

namespace QS

/-- The frozen `QS.Bridge` from the hierarchy (`rounds/R19/formalization_plan/plan.md`, track H, H3;
`swarm/M156/composition.tex` §4, Lemma `lem:orbit` (a)): a profile around the arc satisfies the profile relation and
makes every level hold; level 2 gives (L2) and `K ≠ 0`; the rows of levels 3 to 5 vanish along the arc
(`Hierarchy`); and the chart identities turn (L2), C3, `W₁₁` into `P' = D(P)` and the rows `H₀₃, W₁₂, W₂₁, H₀₄`
into `R₀ = R₁ = R₂ = R₃ = 0` at `P`. -/
def BridgeOfHierarchy : Prop := ProfileRelation → LevelTwo → Hierarchy → ChartIdentities → Bridge

end QS
