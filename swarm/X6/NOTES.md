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
