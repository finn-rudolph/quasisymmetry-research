STATUS 12:06 | now: PAUSED per ORCH pending 33278170 cache | since last: both uses checked given direct tests | next: final cached build and axiom checks at 4e5c76f

See result.md for the proof map and exact verification state. ORCH
will provide the cache if successful (INBOX 12:04). No local runs
outstanding. The independently usable expansion for X242 is in
QS.Lib.ClockCurveBranchExpand at 4e5c76f. Only that file is needed
for QS.ClockCurve.Curve.Branch.expand, which takes FullAt w r L.
For the cached build below use the swarm/sw lean-pressure X243 prefix.

ORCH request. Once 33278170 succeeds, please supply its private cache
for X243 to test locally, or run the following end checks on the cluster
using that cache at 4e5c76fe5df389ae7dd2721ccd837041b5f8b41a
(same 2 cores, 96 GiB and 90 min). Test, Late, Short and every dependency
are unchanged from ead2967. Cached lean-pressure command

    lake build QS.Proofs.ClockCurveExclusionBranch QS.Proofs.ClockCurveExclusionSpin

Please check these axioms if running on the cluster. Import
QS.Lib.ClockCurveBranchEnd, QS.Lib.ClockCurveBranchExpand and
QS.Proofs.ClockCurveExclusionSpin (includes the Branch proof).

    QS.ClockCurve.Curve.Full.resonant_poly
    QS.ClockCurve.Curve.Expansion.half_rows
    QS.ClockCurve.Curve.Common.rational_A
    QS.ClockCurve.Curve.Branch.checks
    QS.ClockCurve.Curve.Branch.expand
    QS.ClockCurve.Curve.FullAt.half_test
    QS.ClockCurve.Curve.FullAt.unforced_integral
    QS.ClockCurve.Curve.Common.clean

Both helper trees build here. In a scratch module with Check.EndTests
as an extra parameter all three proof bodies have just the three standard
axioms. The last three callers above still use existing named obligations.
The new Branch.expand proves exactly FullAt.expand using FullAt.partner
and TopTwo, with no dependence on the remaining local classification.
Please consider reusing it for the old FullAt.expand in Mixed at integration.
I left that file and the two callers untouched per brief.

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
