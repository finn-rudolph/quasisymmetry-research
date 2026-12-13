STATUS 04:07 | now: full written circle CLAIM for every quartic | since last: moments.md and rigidity.md extend X62 with arbitrary means and current | next: exact checks of frame, chart and poles, then end-to-end audit
# X156 lane notes

Start 2026-12-13 03:57 EST. Finish by 08:57 EST. No cluster requests. Use SW_MEM_GB=2 via swarm/sw run X156. Work only here. Initial branch check was made before reading the lane rules. All syncs use swarm/sw.

The goal is circularity in [BRIEF.md](BRIEF.md). My answer is **yes, CLAIM pending review**. Start at [moments.md](moments.md) from [Q5](../../rounds/R22/strategy/REVIEW.md) and then [rigidity.md](rigidity.md). They contain the full proof for the intrinsic data. Now x=y=0 makes curvature positive constant and torsion constant λ/2, so Euclidean closure forces a circle by the fixed vector τT+kL. [X154](../X154/REVIEW.md#relation-to-the-graph) then gives actual rotation on the adjoining A≠0 component and roundness of the quartic. Include this step in the final result.

## Decisions and checks still to do

* Use the pilot signs, but bypass the profile argument and all sign assumptions. Both mean constants are allowed to be arbitrary. Dropping either is unwarranted. For (c4,d4,e4) nonzero as a triple, even a local moving solution of the intrinsic equations is excluded. For the remaining case use periodicity and Q5, with the argument written out in rigidity §5.
* Extend [X62](../X62/lane/result.md#algebraic-dimension-of-the-fixed-moment-equations). The first Puiseux comparison survives. Instead of factoring a shifted Y into two affine pieces I found the direct derivative identity in (12), which also handles zero product. In the square-root case the old double-pole argument alone fails at a possible current cancellation. Then (15) gives 2/7 versus 2 with at most a nonconstant term. At higher poles of arclength, differentiate the polynomial combination (17) to avoid splitting multiple roots.
* Verify the full geometric and algebraic identities in exact arithmetic, especially (5)–(8) of moments, the edge balance, (8),(12),(13),(15)–(17) of rigidity. Then reread the entire proof looking for loss of order, unguarded divisions or missed place types. No assertion of independent review. Write result.md, check inbox and sync before ending.
