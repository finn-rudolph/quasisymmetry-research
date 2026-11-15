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
