Last updated 2026-11-26 23:46 by X47

Active. Rebuild M107's exact and finite-field inputs into this lane, then study initial forms at the parameter corners and test whether a chart adapted to the raw stage-9 equations settles the native h = 0 piece. Compare exact boundary calculations against the recorded 65521 UNIT. No cluster request.

T1/T3/T7 reproduced with the original generators and private output paths. corep.txt, coreq.txt, xinf.txt give the 17-row comparison, three chart answers, reconstruction and exact Singular G'' check. Native stage 9 at h=0 (native.py, native.txt) has first row s*g1=2*z*(1-8*z), z=k3v3. Eliminate g1 and use z-dependent pivots, checking every new divisor.

faces.py computed all two-parameter Newton cones/rays for integral core coordinates and the third parameter a unit. Both-pole h,g1 and s,g1 cases are empty throughout. Both-pole h,s has one surviving ray v(s)=4v(h). All three positive corners survive this initial test (faces.txt). Native B's only additional z-guards are 1/32 and 1/24. Both fixed z charts give exact UNIT over Q at stage 9 (plane_special.txt). The generic narrowed stage-9 Singular test mod p at 150 s timed out. Next test full native mod p and an economical degree/rank certificate using the extra stage-10 rows. Examine the h-adapted chart A=s*g1+16z²-2z.
