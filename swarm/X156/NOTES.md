STATUS 04:20 | now: DONE, circle for every zero-Hessian core and global symmetry CLAIM | since last: polished proof and reproduced exact checks | next: referee review, no pending runs
# X156 lane notes

Start 2026-12-13 03:57 EST. Finish by 08:57 EST. Solved the assigned problem with a written proof and internal checks. No active runs or cluster requests. A read-only branch status check preceded reading the lane rules. All changes were under X156 with swarm/sw sync.

## Result and files

[Final result](result.md) answers [the brief](BRIEF.md) yes, **CLAIM pending independent review**. Start at [moments.md](moments.md) from [Q5](../../rounds/R22/strategy/REVIEW.md), then [rigidity.md](rigidity.md). They contain the full proof for the intrinsic data. Now x=y=0 makes curvature positive constant and torsion constant λ/2, so Euclidean closure forces a circle by the fixed vector τT+kL. [X154](../X154/REVIEW.md#relation-to-the-graph) gives actual rotation on the adjoining A≠0 component and roundness of the nonzero quartic. The 04:08 inbox reports [X155](../X155/REVIEW.md#relation-to-the-graph) ACCEPTED, so this gives global symmetry on the filling through the regular zero set of A.

## Decisions, limitations and checks

* I rederived the companion with the pilot signs. Its profile argument and sign exclusions are unnecessary. Both mean constants can be arbitrary. Dropping either can reject an actual control. For (c4,d4,e4) nonzero as a triple, even a local moving solution of the intrinsic equations is excluded. For the remaining case use periodicity and Q5, with the argument written out in rigidity §5.
* Extend [X62](../X62/lane/result.md#algebraic-dimension-of-the-fixed-moment-equations). The two leading monomials of (6) suffice for the first Puiseux comparison. Instead of factoring a shifted Y into two affine pieces, use the direct derivative identity (12) which needs no product guard. In the square-root case the old double-pole argument alone fails at a possible current cancellation. Then (15) gives 2/7 versus 2 or an unbounded term at infinity. At higher poles of arclength, differentiate the polynomial combination (17) to avoid splitting multiple roots.
* [check_geometry.py](check_geometry.py) and [check_rigidity.py](check_rigidity.py) passed in exact arithmetic. The two replay commands in result.md matched the committed .txt files byte for byte. I reviewed the proofs for transverse orders, zero denominator, degree-one leading coefficient, ramification and stops. No independent review yet. For follow-up I would first audit (4)–(8) of moments and (6), (12)–(17) of rigidity from the original equations. Rank one requires different inputs and is outside this assignment.
