module

public import QS.Data.MovingWallGProjection

/-! Two exact Bézout identities in the moving G chart, checked over the integers. -/

namespace QS.TStar.MovingWall.G
open IntegerPolynomialIdentity

@[expose] public noncomputable def projected (p : List (List ℤ)) : Expr 3 := Expr.dense2 (.var 0) (.var 1) p
@[expose] public noncomputable def g : Expr 3 := common.subst ![.var 0,.var 1]

@[expose] public noncomputable def projection (u v j : Expr 3) (p : List (List ℤ)) : Expr 3 :=
  ((u.mul eq0).add (v.mul j)).sub (g.mul (projected p))

public theorem firstCheck : (projection left1 right1 eq1 proj1).test = true := by decide +kernel

public theorem secondCheck : (projection left2 right2 eq2 proj2).test = true := by decide +kernel

end QS.TStar.MovingWall.G
