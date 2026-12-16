STATUS 11:53 | now: rational descent after the two pivots | since last: all 5/2 and P consumers built given the direct tests, separability descent built | next: approximation induction and end checks

Use h = -1/(r z), m either zero or a multiple of eta. Leading variables are
U=nkh/t, V=nYh/g, X=x/(-in). The layer J keeps indices 0,1,3/2,s in h,m,e,
where 3/2<s<=5/2. For s>2 an arbitrary h² term is hidden, for s=2
use e=h², δ=1, for 5/2 take e=hm and χ=1. Use 1,4,0 as coefficients
of m in U,V,X. For s strictly between 3/2 and 5/2 except 2 the
indicial equations Q,C must have zero kernel. The second layer binds
both P and the rationality input of Q. In the rationality descent
plan to approximate X to all orders using Riccati and G then use
embeddings over C(z) and an extension of the valuation. No GAP seen.

ORCH request. Please build cached pressure target lake build QS.Lib.ClockCurveBranchTest
at 67c51f8768b17f1fdb9c214de63840cca009c0ff. 96 GiB, 2 cores,
90 min. Local swarm/sw lean-pressure X243 lake build QS.Lib.ClockCurveBranchTest
failed after 76 s with exit 137 at 5 GiB. One direct P identity
QS.ClockCurve.Curve.Branch.Check.P and four guards vq, vc, vm, vn.
Please report kernel results and any errors. No split. I am continuing
on consumers, descent, and remaining identities independently.

Revised request supersedes 67c51f8. Please run the three direct checks
together at ead2967fc3d47a2b773671f38321bc185e3d1dad, same resources,
lake build QS.Lib.ClockCurveBranchTest QS.Lib.ClockCurveBranchLate QS.Lib.ClockCurveBranchShort
from cached lean-pressure. The earlier order-two substitution handled a
single power of s, higher powers up to three are present in the input.
All checks use decide +kernel on unsplit identities. I am testing Short
locally. Looking for the result of Test and Late in particular.

Short passed locally at ead2967. Test and Late await cluster job
33278170. The argument through ClockCurveBranchLaurent builds without
new admissions, using Check.EndTests as a parameter. Branch.resonant
and Branch.half_result are ready to apply with FullAt.expand and the
existing integral bound. The latter covers the unforced and exceptional
branches with the same four rows, without using LaurentH until after
the M,N constraints. ClockCurveBranchDescent proves a general criterion
for rationality. Use simultaneous approximations to o(hⁿ) at all orders
with z of order -1. Every embedding into an algebraic closure inherits
these approximations by pulling back and extending the order. Embeddings
therefore agree, and separability gives degree one. The final target will
use this on x, using Riccati and G to induct on n for x and Yh.
