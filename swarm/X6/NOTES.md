# X6 notes

Status: active; reading completed for the protocol, search brief, mission, M11 theorem, M6 statements, M8 dictionary, and relevant referee entries. No result claimed yet.

Scope: only swarm/X6 is writable. Python only via swarm/sw run X6; no network or packages. Target: the degenerate top-block limits at curvature/shear zero and the deep-event part of weak G1.

Round 1 plan:
- Reuse the Cartesian V(B) matrix and inspect the small frozen-operator reduction rather than the full adapted-coordinate matrix.
- Check the precise scope of M11's proposed curve-independent limit: generic critical/shear-zero jets versus all such jets, including intersections and paths inside the accident locus.
- Seek an explicit rational normal form/fixed quotient image, then compare its intersection with the lower-degree obstruction image.
- If a universal statement fails, give exact hypotheses and a counterexample; finite-field samples remain CLAIMs, never an identity proof.

Read-only sources: swarm/M11/theorem.md, zgp0.py, pwave3.py; swarm/M6/theorem.md; swarm/M8/result.md; swarm/ORCH/referee_round3.md (M6, M8, M11); swarm/X2/theorem.md.

Next: reduce the top block using L0 and K and reproduce M11's exact critical/shear samples before symbolic specialization.

Round 1 progress:
- Derived a 26 x 21 polynomial top-block matrix at N=6 (reduced_top.py). Frozen-operator pseudo-lift verified symbolically for all 18 normalized direction 2-jet coefficients. Exact rational sample nullities: 5 generic, 11 curvature-zero, 7 shear-zero, matching M11.
- A graph representation is promising: after saturating the six z-free lower rows, the remaining image is a 10-dimensional graph from (first compatibility, z^1 compatibility) to z^2 compatibility. At a rational background with only curvature (a,b) symbolic, the graph entries simplify to polynomials in (a,b), with denominators dividing transverse-shear norm squared. This would extend the image across curvature zero; full symbolic identity not yet established.
- Full/reduced matrix calibration at two primes planned/running (check_reduced.py). No long job beyond 900 s started.

Notable result (19:39): PROVED the curve-limit containment gap for both separate degeneracies. Theorem.md Lemmas X6.1–2 give an analytic rank-16 saturated image of the reduced top block wherever curvature and shear do not BOTH vanish. All 18 background 2-jet coefficients symbolic. Critical chart: graph with only shear-norm denominator. Shear chart: polynomial four-row annihilator, rank-four minor a^2/4. Corollary X6.3 proves every curve-limit is contained in one fixed E, equality for generic-rank curves (lower-rank curves need only inclusion). Files: saturate_top.py, shear_saturation.py, runs/saturate_top.txt, runs/shear_saturation.txt. Still open: E intersect im O and weak G1. Next: certify transversality on exact GS strata and determine generic versus universal scope.

Round 2:
- Both-prime full/reduced matrix checks completed (15 jets per prime).
- Critical rank upper bound proved: the two harmonic chi leading modes extend; together with 9 terminal modes this forces reduced nullity >=11. Shear-zero analogue gives >=7. Symbolic certificates critical_rank.py, shear_rank.py.
- Exact full-matrix certificates: critical seeds 21/22 at primes 67108859/33554393 have rank A8=466, rank Q=304, E dimension6, augmented [A8,E] rank472. Shear seed23 at first prime: A8=470,Q=308,E dimension2, same augmented rank472. These certify local regularity on nonempty relatively Zariski-open parts of the respective GS strata once the saturated image theorem is used. Checking denominator/Hessian conditions and second shear prime.
- Universal critical regularity needs hypotheses: B=(0,1+x,1), p=-((1+x)^2+1)/2 has C=-1,D=0,u=-ez, critical total pressure identically, shear nonzero, and a non-Killing exact V(B) witness. This is isodynamic and has degenerate critical orbits, so it does not contradict B2' with nondegeneracy. Proof to be added.
- Weak G1: no symbolic codimension argument yet. Preparing an exact two-parameter scan of low GS Cauchy data to look for deep events outside curvature/shear/accident strata; this will be evidence only.

Notable negative evidence (19:52): critical-stratum scan at p=19 finds E cap im O dimension 1 at f3=0,g2=6, while rank A8=466,Q=304, R1 holds and transverse Hessian det(P)=18!=0. Other 18 values on the line are transverse. This is exact mod p only, not yet a real counterexample. New priority: identify the algebraic condition and seek a rational lift; do not assume nondegenerate Hessian alone makes E cap im O vanish. File runs/critical_scan_p19_control.txt.

Round 3 (19:59): full critical f3,g2 scan over F19 completed: 343/361 transverse; 17 nontransverse with nonzero Hessian determinant, plus one deeper critical degeneration with Hessian zero. R1 holds throughout. Original full output is runs/critical_scan_p19.txt. At (0,6), an independent direct saturated-source construction in an orthonormal normalized frame gives the same augmented rank471; the extra lower vector starts at zeta-degree5, with projections [3,6,6,6,6,7]. This makes an exact rational lift tractable: only the direction 3-jet and the fourth free GS coefficient f4 enter. rational_pencil.py now targets this 30x9 affine obstruction map, with f3=0,g2=6,g3=18 and exact critical data f2=1/20,g1=1/10.

MAIN NEGATIVE RESULT (20:01): universal critical transversality is FALSE over Q/R, not just modulo a prime. rational_pencil.py finds the exact f4 root 41281519/5854950 for f2=1/20,g1=1/10,f3=0,g2=6,g3=18, p'=1+Phi, FF'=1+2Phi,F0=2. Exact rational 30x9 quotient rank drops9->8; its witness has zero saturated obstruction and NONZERO original-Q obstruction. Thus E cap im O has a nonzero real vector. Physical total-pressure Hessian [[361/5,96],[96,-323/5]], det=-347003/25, so critical orbit is nondegenerate; field is not locally isodynamic. R1 holds by the full F19 rank466 certificate + structural upper bound; intersection exactly1. Complete proof theorem.md Proposition X6.6, witness runs/rational_counterexample.json, output runs/rational_pencil.txt. This defeats the requested universal E cap im O step, NOT Theorem B or local regularity at this jet. Checking full jet at two large primes next, then final audit and result.
