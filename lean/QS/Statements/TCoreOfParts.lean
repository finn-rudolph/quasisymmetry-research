module

public import QS.Statements.TConstCurv
public import QS.Statements.ThreefoldDimension
public import QS.Statements.ThreefoldDominance
public import QS.Statements.NineRowsGenericFibre
public import QS.Statements.NoSurface
public import QS.Statements.TCore

@[expose] public section

namespace QS

/-- (T) at `δ h_F ≠ 0`, graph a282cf5c, by the composition in `rounds/R19/RESULTS.md` §2
item 1 with the constant-curvature case (P5) of `statements/N_proof_nodes.md` §5.
A moving prime has varying `t` by (P5) and dimension at most three. The nonzero position
equation excludes a dominant threefold, and the surface exclusion leaves dimension below two. -/
def TCoreOfParts : Prop :=
  TConstCurv → ThreefoldDimension → ThreefoldDominance → NineRowsGenericFibre → NoSurface → TCore

end QS
