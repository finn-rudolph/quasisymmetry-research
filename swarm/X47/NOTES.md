Last updated 2026-11-27 02:22 by X47

Active after HSTRICT3. Piece B closes over Q relative to model J. Piece A lies over an explicit determinantal curve. HSTRICT3 returned D1=0, size(rem3)=1, so the whole order-3 membership is false and rem3 is exactly one nonzero term. The actual term and its annihilator need the stored basis.

## RESUME HERE

Read the HSTRICT3 output via swarm/sw jobs X47. The submitted cluster job is 30679652. This is the one outstanding request. It tests h³ modulo the strict ideal plus h⁴ at 65521, on the whole bounded ratio chart including z=1/24 and 1/32. The complementary unbounded ratio chart is already closed. If D1=1, use the basis size to choose the exact T2 check for the thick ideal, preferably the pruning/Buchberger test that settled the s-edge. If D1=0, obtain its saved basis or the normal form and locate the annihilator of the h³ class. Intersect the resulting condition with the determinantal restriction before any order increase. If unfinished, compare the reason and the line price to the determinant route. The cluster input, hashes and resource assumptions are in cluster/README.md. No local run remains active. A pause is not an end and has no result.md.

## Piece B and the model inputs

BPLANE 30677661 returned two exact polynomial identities D_j(z)s² in the stage-10 normalized native ideal. Their gcd has exactly six linear factors. Two are impossible by sg=2z(1-8z), two fixed fibres have exact UNIT already at stage 9 and the other two give exact t² and t membership (t=s²). See theorem.md, Piece B, and rounds/R11/cluster_out/X47_BPLANE/BPLANE_30677661.txt. Both large certificates were archived by the orchestrator. The normalized native STAGE 9 itself has UNIT on all charts at 65521 and 65519. baudit.py regenerated the native modular cores, compared them to the exact Q rows and checked scalar normalizations. See baudit.txt and baudit19.txt. The unsplit stage-9 modular run failed at its resource cap, and the first unnormalized chart timed out. The normalized proofs supersede both negative measurements.

For A, rebuild the p and Q core with swarm/M107/prior/core107.py and coreq107.py: private paths scratch/corep.pkl and scratch/coreq.pkl, coreq.txt records coefficientwise reduction. theorem.md records the hashes and the earlier split UNIT inputs. All local Python commands must run through swarm/sw run X47.

## New characteristic-zero route for A

Use g² instead of a unit with a Rabinowitsch variable. At h=3 this reduces K65 from 10471 to 2336 cofactor monomials. The 1846-by-2336 polynomial multiplication matrix has a 1769-square nonzero minor. Verify 77 sparse LEFT row identities over Q[s] rather than reconstructing all right coefficients. The adjugate of the minor and the exact row identities give the requested K65 line certificate. The same 77 identities were then rebuilt and checked in Q[h,s] from the full input. The determinant specializes to the line coefficientwise. The exact cofactor circuit gives D(h,s)g² in the original ideal. At h=5,s=191 direct solves at 65519 and 65521 pass on all 1846 coefficients and detect a corrupted cofactor. The determinant is also a nonzero modular order-2 certificate for the g-edge. The entire possible parameter set lies on D=0. No minimal jump curve, complete divisor factorization or proof of emptiness on D=0 is claimed.

Reproduce with K=swarm/X47, T=swarm/X47/scratch, prefix each command with swarm/sw run X47. Output logs are a2sup.txt, aprice.txt, aleft.txt, aleftq.txt, aplane.txt and acontrol*.txt.

    K/supp.py A T/coreq.pkl T/A2sup.json --power 2
    K/aline.py T/coreq.pkl T/A2sup.json T/aprice
    K/aleft.py T/aprice T/aleft.json
    K/aleftq.py T/aprice T/aleft.json T/leftq.json
    K/aplane.py T/coreq.pkl T/aprice T/aleft.json
    K/acontrol.py T/coreq.pkl T/aprice 65521

For these schematic commands replace K and T by their directory paths. The leftq JSON is about 8.5 MB and regenerates in seconds. Only its digest and the generators are committed. A remaining research decision is how to restrict D=0 cost-effectively, e.g. a second independent minor or a smaller residual polynomial by exploiting the bivariate matrix, if uniform lifting on guard walls is unsuitable.

## Valuation cover and residuals

The jet infinity cover above three unit parameters was reproduced with M107's three weighted charts and the exact G'' check (xinf.txt). The whole finite s-edge, h,g units, is now excluded: s⁴ belongs to the modular ideal modulo s⁵, and all exact G'' hypotheses for the 62-element basis of the thick ideal were checked by sverify.py. Singular verifies Buchberger directly and catches a corrupt basis. Pruning by pure monomial basis elements makes generator inclusion cheap (sverify.txt).

At the h-edge with s,g units, b=sg+16z²−2z must have positive valuation. The chart v(b)<v(h) forces z=1/24 in the residue field and gives a two-by-two normal matrix with unit determinant, then b=0 exactly, a contradiction. Thus a=b/h is integral. The remaining divisor, linear in w off two z values, gives a common h² condition linear in x (hnormal.txt, implicit.txt). The simple exact combinations through h-order five still have a nonunit 483-element modular basis (hr5.txt). Four point tests on the complete strict chart, including exact z=1/24 and 1/32, have order 3 (hthick.txt). HSTRICT3 decides the next branch.

At the g-edge h,s units the z=0 residue must have w=h³s (goff.txt). All homogeneous leading normal forms along that sheet vanish identically on an explicit primitive V. The next correction gives 39 equations. On rank-two strata the candidate centres are confined to finite schemes of lengths 22,16,22, plus separate lower-rank loci including a curve (gsecond.txt). On the z-unit chart absorb the common x coefficient and use the unit leading w² coefficient to reduce modulo a monic quadratic. Nineteen necessary equations and the quadratic yield a one-dimensional projection in the remaining coordinates (greduce.txt). Extracting its explicit (h,s) eliminant by an msolve block run failed with signal 11 (gproject.txt). None of these nonempty initial schemes gives an actual jet.

With bounded jets, mixed.txt rules out each lone parameter pole uniformly, faces.txt covers all pair fans, and triple.txt enumerates the full sign fan for three moving parameters. Forty-five of 110 relatively open cones close in the triple fan; all 29 of the all-positive cones retain an initial divisor. With a jet pole, mixed.txt tests all 18 projective-chart/sign/parameter fans when exactly one parameter moves. Further mixed charts, higher transforms at nonempty corner divisors, the h finite-ratio obstruction and the residual g-edge centres are still open. See theorem.md for the table and exact qualifications.

After HSTRICT3: the g² colon on the earlier 646-element basis did not finish in 80s (gcolon.txt). It supplied no closure. At the finite h,s positive corner and g unit, hscorner.py uses exact pair cancellations with h,s guard monomials removed. The complete subdivided fan now excludes every residue except z=0 or z=1/8 (hscorner.txt). The new first fans in h,s,z−centre close 50 of 115 and 25 of 35 cones, respectively (hszfan.txt). The exact-centre sections in the same log are representative checks pending complete refinement. The h³ basis was requested on the bulletin for local postprocessing at 02:06.

HANN3 prepared to consume the stored HSTRICT3 basis if the local copy is too large or delayed. It returns the nonzero monomial, probes both z pivot loci, and obtains Ann(h³) if its Singular computation finishes. First pass supplies a certified subideal of Ann(h³) even if the full colon fails.

New exact g-edge valuation closure: at z=W=g=0 and rank 2, choose a unit component of V and expand n=tV+t²E with that E component zero. In each chart retain the full seventeen affine-linear equations in the two remaining components of E. The three residues are all UNIT at 65521 when combined with the earlier verified syzygies. Thus the finite h,s-unit g-edge sheet is completely closed wherever its normal matrix has rank 2. gthird.py and gthird_all.txt. A full rankless colon is unnecessary here. Lower-rank centre charts and the z-unit component are next. gpure.txt shows the original modulus g³ basis has g² as its one-term normal form and g²*z, g²*(w−h³s) vanish in that quotient by Kummer descent.
