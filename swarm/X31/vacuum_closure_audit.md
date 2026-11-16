# Independent read-only audit of X31 closure, embeddedness and new pressure family

Auditor: X31 vacuum subagent. This is a mathematical/source audit; I did not rerun the heavy closure or embedding integration. No substantive error was found in the reviewed arguments. Completion flags and numerical interval outputs remain the parent lane's run evidence.

## Validated closure

Reviewed `closure_arb.py`, `closure_proof.md`, `closure_checks.py`, and the saved multiprecision centers.

* The scaling `t=nu*s`, `X=nu*x`, `nu=1/sqrt(ab)` gives `kappa^2=(a/b)cos^2(t)+(b/a)sin^2(t)` and `tau=rho*nu-nu/kappa^2`, agreeing with the stated class.
* At zero the normal line is E1; at t=pi/2 it is the line spanned by `-sin(rho*pi/2)E1+cos(rho*pi/2)E2`. The normal itself is the negative of this vector, which does not change the half-turn axis. The scalar triple product in f1 has the stated zero set. `d_x=1/2` makes the lines nonparallel with angle pi/3; coplanarity therefore gives intersection. Their two half-turns compose to a 2pi/3 rotation, and curvature/torsion reflection symmetry plus Frenet uniqueness proves translation of the curve parameter by pi under that rotation. Three compositions give exact closure and frame return.
* The trigonometric recurrence and all 24 parameter sensitivity equations are correct. In the complex disk of radius 1/2, the base coefficient row sum is bounded by `8 exp(3/4)`. Each sensitivity row adds at most one source contribution `2 exp(3/4)`, not two, because each derivative block differentiates one parameter. Thus the claimed augmented infinity norm bound `<24` is valid.
* Gronwall along each straight complex radial segment gives `B exp(12)`. Cauchy's coefficient bound and h/R<1/5 give precisely the retained tail majorant. Adding that radius componentwise after evaluating the Taylor polynomial propagates previous uncertainty and truncation error rigorously.
* `Y=[[z.mid()...]]` makes the preconditioner a fixed dyadic matrix, rather than an uncertain or parameter-dependent inverse. The two printed interval inequalities prove self-mapping and contraction of the declared square. Decimal input centers are enclosed by Arb, so their conversion uncertainty does not invalidate the contraction test.
* Positive, unequal a,b in the displayed boxes imply regularity and nonplanarity. The F4 ball exclusions are a correct conditional consequence of the certified parameter boxes and M23's exact necessary fourth-order equation.

## Embeddedness implementation

Reviewed `embedding_arb.py` before its heavy run.

The base Taylor integration has the same valid analytic bound, and its chosen `h<1/25` and degree64 tail use the valid ratio `h/R<2/25`. Its centers lie at `(i+1/2)h`. Exact unit speed encloses the entire ith parameter cell in a Euclidean ball of radius h/2 about the exact center. Therefore every checked inequality `distance(center_i,center_j)^2>h^2` separates all non-neighboring cells.

For the omitted same/neighboring cells, the certified closed curve has cyclic arclength separation less than 2h and curvature less than3. Along the short connecting parameter arc, the tangent differs from its initial unit tangent by less than6h. Its projection on that fixed tangent is at least `1-(6h)^2/2>0`; integrating the projection proves injectivity on that arc. This also covers the periodic seam because closure and tangent return are already proved. These arguments establish global embeddedness if every inequality in the script passes.

Minor diagnostic issue reported to the parent: the original `minratio` update uses interval `<`, a partial order. Overlapping candidate intervals need not cause an update, so the retained interval is not necessarily an enclosure of the exact minimum. This does not affect embeddedness, which tests every pair separately. A minimum of the candidate lower bounds, or a diagnostic label, avoids overinterpreting that reported number.

## New pressure family

Reviewed `pressure_new_family.md`, `pressure_ellipse_class.py`, `pressure_frequency_solve.py`, `pressure_point_audit.py`, `pressure_closed_arb.py`, and their displayed algebraic outputs.

* Direct substitution verifies the first-order equation: with `sigma=kappa'/(omega*kappa)`, one has `sigma'=2omega(kappa^-4-A*kappa^-2)` and `1+sigma^2+kappa^-4=2A*kappa^-2`. The stated `I2=J+(nu-omega)A` makes their Riccati sum zero. The formulas for P,T follow immediately.
* Although the specialized engine inherits `EngineG0`, its terminal routine recomputes `2(-kappa'/kappa+nu*sigma)` from the actual sigma; it does not silently set this coefficient to zero. Thus the nonzero-P frequency family is not accidentally evaluated as G0.
* After energy reduction, the two signs of kappa' on a nonconstant periodic orbit justify coefficientwise Laurent-polynomial elimination. The Q2 odd coefficient is `-2*b11*nu^2/omega`, so b11=0. The even 3x3 determinant is, up to row sign, `(32/9)*nu^3*(nu-omega)`, nonzero on the stated domain. The displayed C3 coefficient at `(kappa^1,kappa'^1)` is `3nu(c03-c21)/(2omega)`, justifying c21=c03.
* The saved third-order pivot determinant `48nu^3(nu-omega)` and sole remaining equation `nu*H/2` give the claimed iff condition within this ansatz. No additional division is concealed in the stated real domain A>1,omega>0,nu!=0,omega. X28's formal completion theorem is the correct sufficiency input; no convergence follows.
* At nu=omega, the displayed H reduces term by term to M23's F4. The A=2,omega=2,nu=1,J=0 example satisfies H=0 directly; its independent general-jet substitution is a useful audit of the specialization.
* The closed-family Arb script first verifies the exact symbolic identity H=2*residual/nu. Uniform opposite endpoint signs and nonzero H_nu over the full geometry/root box rigorously give one real simple nu root for every geometry in the certified square, including the exact closed geometry. The exclusions nu=0,omega are checked. This establishes finite formal third-order expansions on those closed axes, conditional only on the reviewed recurrence/completion framework.

The scope qualifications in the pressure proof are appropriate: these are finite formal expansions, not exact magnetic equilibria. Embeddedness can be upgraded separately once its own certificate finishes.
