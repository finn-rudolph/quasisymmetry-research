# X14 memory

Status: ACTIVE. Read protocol, SEARCH_INSTRUCTIONS, mission, X1 result/reproduction guide and relevant notes, L2 closed-line equations, and ORCH referee M7/X1. No active computation yet.

Scope: reflection-planar S5 (map through radial order 5 plus Phi6), regular generic axis point with varying B0, weak QS (W). Prior accepted certificates reach K15; K30 is open. Finite Taylor jets are not fields or periodic tori. Do not infer obstruction from generic off-solution rank or failed Newton runs.

Plan and reasoning:
1. Audit the differential/algebraic freedom and exact highest-coefficient elimination. The prior arbitrary-coefficient Newton path stalled at K16; examine an equation-by-equation quotient rather than repeat it.
2. Test structured lower-data families and/or a coefficientwise differential reduction. Use X1 modules by read-only import with PYTHONDONTWRITEBYTECODE via sw. Every new output is inside X14.
3. If a new zero is found, independently evaluate general equations and certify all retained rows with Arb. Otherwise document a precise obstruction or the remaining unsolved algebraic conditions.

Reusable facts (proved by X1): order4 block affine, with g4(0)=lam4=0 gauges; g4 above K-8 unused; c5/j5 do not enter Phi6. Order2 local gauges also allow g2(0)=lam2=0. Reflection embeds every planar zero in general system. Certified S4 lower-data neighborhood cannot extend to S5, so its extension is not a promising fixed-data search.

No result claimed yet. No new packages, network, or direct git commands used.

Round 1: exact modular audit complete (runs/structure.json/.txt).
At both primes 65537/786433, K30 sampled planar S5 Jacobian has 124 rows, 138 columns, rank114 and 18 unused columns. Thus 6 effective kernel directions remain; 10 excess rows are not a solution-set obstruction. The six Phi components have differential orders (sig,kap,g2,g4): (5,4,3,-), (7,6,5,-), twice(9,8,7,3), twice(11,10,9,5). Fixed-profile functional correction is inconsistent at the random K24/K30 points (augmented rank rises), confirming constants cannot be frozen without loss.
Next: a fresh K16 start with all physical parameters free (unlike the inherited positive-pressure path), 120 digits, at most45 iterations; sole heavy process. Copied numerical driver writes exclusively to X14, imports X1 read-only. Independently examine a differential-order reduction and coordinate gauges; no exact zero claimed.

Round 2 underway: fresh K16 seed101 initially took full steps, then slowed (iteration32 raw~1.22e9, scaled~7.43e-5, all guards inactive). Physical P1 changed sign twice; this is not a negative-pressure constrained run. Stop after its configured45 iterations unless convergence warrants refinement; a failed run is no obstruction.
Derived radial gauge r_old=r+a*r^3, setting j3=0 when j1!=0. Written proof radial_gauge.md; exact implementation check queued behind the sole heavy search. This preserves zeros by triangular covariance, not arbitrary off-solution residuals.
Next new structural test: self-similar circle-segment data sigma=(1+s)^(-1), kap=constant, g2=a(1+s)^2, g4=b(1+s)^4, other higher profiles zero except P1 and j1. This is a deliberately restricted family; an obstruction there would not settle general S5.

Round 2 completed: fresh K16 search ended594s,45 iterations, raw9.97755e8, scaled6.99073e-5, all guards inactive. No zero or floor. Process polled to completion. Exact radial-gauge map/Phi covariance PASSED K16/K30 at both primes (0.25s); proof and test are ready.
Self-similar exact Laurent/Fourier reconstruction completed0.57s after correcting a variable-name collision; all map-construction identities pass. Phi3 eliminates g, then Phi4 has coefficient -3 P1(kap^2+1)t^2/kap^2, so the REAL restricted ansatz with P1!=0 is excluded. Written formulas/scope: selfsimilar_obstruction.md. Independent modular comparison remains queued before stronger labeling. This restriction is not the general S5 problem.
Next: independently validate symbolic circuit; inspect the general g2 linear ODE on the same axis rather than assume g2=g*t^2. No heavy run currently active.

Round 3: independent self-similar comparison PASSED every general Phi2..Phi6 at K16/K30 and both primes (runs/check_selfsimilar.txt).
Broadened structural route: on sigma=1/t,kappa=k, the arbitrary-g2 Phi3 equation is a third-order linear ODE, with complete solution G*t^2+A*t+B/t+C*Z(t), Z=-1/2+(a/(2t)+t/(2a))*atan(t/a), a=j1*k^2. The two monomial operator powers must be kept separate; the initial exploratory summed "indicial" label was misleading and euler_g2.py has been corrected (rerun queued).
Full rational/Fourier check circular_order3.py (session76881, timeout600) passed exact construction at orders2 and3 and Phi3=0 for arbitrary A,C,c2,P1,k,j1. It is computing Phi4. SymPy QQ_I FracElement.diff rejects its own unit denominator (library quirk); direct quotient-rule polynomial differentiation fixes that, documented in source. No installation or package modification.
Draft circular_profile_obstruction.md gives a proof for ALL smooth g2 and all order2/3 constants on this fixed axis profile: homogeneous g2 corrections are O(t), so the Phi4 leading term remains -3P1(k^2+1)t^2/k^2; analytic continuation on t>0 forces P1=0. This is not an exclusion of finite K30 jets or arbitrary axes. Final operator/asymptotic audit pending; do not overstate.
Next pending after the sole heavy symbolic run: corrected operator test, independently normalized five-gauge K14 negative-pressure seed, then one bounded degree15/16 continuation to test the newly proved radial gauge.
Full symbolic Phi4 remains slow after exact order3 construction (170s) and checks (249s); timeout600 is in force. Its incomplete JSON is NOT a completed Phi4 certificate. A compact independent leading-term test (circular_leading.py) avoids expanding the arctangent rational expression and directly allows g2 perturbations A*t+B plus arbitrary c2. It is queued, not yet run.

Round 3 completed: symbolic full Phi4 expansion timed out at600s; session76881 ended/polled. Exact order2/3 map checks and Phi3 general solution passed before timeout, but no full Phi4 certificate was produced. The targeted exact leading-term test PASSED (circular_leading.py/.txt,0.05s), with arbitrary A*t+B perturbation and c2. Corrected two-part Phi3 operator test PASSED (euler_g2.py/.txt).
Five-gauge normalization of certified negative-P1 K14 source PASSED the independent GENERAL77-row260-digit check, raw3.46e-111; source runs/normalized_K14_negative.json. No zero is newly claimed from that coordinate change.
Next sole heavy run: K15 from normalized K14,120digits,20steps,all physical units free, all five gauges fixed. Continue to K16 only after independent convergence. This is a bounded test of the genuinely new radial gauge and seed path, not a claim that gauge removes any compatibility condition.

Round 4 notable result: five-gauge continuation reached a NEW numerical planar S5 K15 zero in157s/14 corrections; raw1.38e-107 at120digits. Independent260-digit GENERAL92-row check PASSED, raw3.42e-108 (runs/verify_K15.txt). P1~12.554,j1~.804,sig1~.982,kap0~1.053; all guards inactive. This is a numerical CLAIM, not yet a contraction certificate; it is distinct data from X1's K15 center. No K16 conclusion follows.
Exact K30 order4 quotient tool reduced_chart.py PASSED both primes on the same small-integer datum/row chart;25 affine variables,99 remaining conditions,48 original lower conditions,51 new compatibility conditions. All reconstructed residuals agree exactly. This makes the remaining nonlinear problem explicit but does not solve it. Proof/scope reduced_chart.md; witness runs/reduced_chart.json.
Next sole heavy process: K16 from this new K15 zero,120digits,40steps,all physical units free, all five coordinate gauges fixed. Retain general checks/certification if it converges; no further run is currently active.
