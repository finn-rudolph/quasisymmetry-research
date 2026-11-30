STATUS 08:58 | ended (wrap-up on the orchestrator's request): result.md final | since last: EXACT lines (3,6,s), (3,-12,s), (3,-7,s) (cluster); local s-line run stopped at 8000 steps, resumable | next: none; cluster jobs and their reading in result.md section 8

# M123 notes

(memory for a fresh agent: brief `BRIEF.md`, the brief writer's test `BRIEF_NOTES.md`; my work below. Scratch data in
`scratch/lane/` (git-ignored). Residuals: `scratch/brief/m119/full_residuals.txt`, sha256 f75c7748...)

## Results so far

1. **Hidden grading** (exact, `lane/grading.py`, output in this file's history): with weights nu = (5,4,3,3,2) on
   w = (A,B,C,Y,Z) (M119's weights + 1) and 1 on h, g, s, every term of numerator i has weight rho_i - 2k,
   rho = (14,12,20,18,22,20,18,26,24,28). So the numerators are the slice eps = 1 of quasi-homogeneous
   P^_i(w; h, g, s, eps), eps of weight 2:  P^_i(lam^nu w; lam p, lam^2 eps) = lam^rho_i P^_i(w; p, eps).
   - What is not trivial here (any system can be homogenised by a new variable): (a) every defect is EVEN, which is
     the known z-parity (z -> -z, h, g, s odd; M121 BRIEF_NOTES), so eps = kappa^2 is a variable; (b) the weights
     nu = wt + 1 (the parabolic scaling below) keep eps's degree low (<= 9) and never above M119's weighted degree
     (item 16); with weight 0 on w, the same homogenisation gives a parameter of degree up to 28. The grading
     lattice: no grading without eps (the term-difference lattice has rank 8 of 8), exactly one with eps (rank 8 of 9):
     no second symmetry, the parameter space is genuinely 3-dimensional. M121's dilation weights with kappa of
     weight 1 (raw Cauchy system) are a different homogenisation.
   - Consequence: the parameter space is the weighted projective space P(1,1,1,2); the chart eps = 1 is R^3.
     The zero set at (p, eps), eps != 0, is that of the chart point p/sqrt(eps) (w -> lam^nu w): complex jets
     always, real chart point when eps > 0.
   - Every line P + tQ of the chart meets eps = 0 at t = infinity, at the point (Q : 0).
   - A ray tQ is the eps-line (Q, eps), eps = 1/t^2 (both signs of t). On it the guards hgs are constant.
   - Reading (from M119's coordinates, AX_COMPUTATION.md: a_kj = coefficient of x^p y^j z^(n-j)):
     nu(a_kj) = 2 (x-exponent) + (z-exponent): the coefficient of x^a y^b z^c has weight 2a + c (x: -2, y: 0,
     z: -1 as coordinates, chi of weight 0). Consistent with the normal form: y (weight 0), the xy-coefficient = eps
     (weight 2), the xz-coefficient = -eps h (weight 3), a33 = -1/3 (weight 0), a32 = h - g/4 (weight 1). So the
     grading is the PARABOLIC scaling (x, y, z) -> (mu^2 x, y, mu z) (field direction y fixed, x ~ z^2), with eps
     the normalisation of the quadratic part; the determinant conditions are invariant under linear coordinate
     changes up to a constant factor, which is why the scaling maps jets to jets. Presumably every stage has it.
   - Cost model (lane/param_system.py; joint weights (4,3,2,2,1 | parameter 1)): the generators' weighted degrees on a
     family are  eps-line: 7,6,9,8,10,9,8,11,10,12 (= M119's generic degrees: eps never raises the weight);
     g- or s-line (1,t,1), (1,-2,t), (3,t,2): 7..17; h-line (t,-7,2): 10..24; general line: 12..28 (= rho_i).
     The cone h = s, (1, a, 1, eps): 7..16; the chart h = 1, (1, a, b, eps): 10..23.
2. **eps = 0 is regular** (mod 2^31-1, `lane/pointrank.c`): at (Q, 0) for Q = (-1,2,-1/2), (2,-1,3), (1,1,1) the
   degree-18 matrix has rank 1402 and e_0 in its row span. So the point at infinity of a line with non-guard
   direction is a regular point; the brief writer's lines' cost is not an annihilator at infinity.
3. **The degree-18 family certificate is expensive even where nothing is exceptional** (mod p, `lane/graded_capped.c`):
   - the natural shape is graded: row (i, mu) has degree R = rho_i + nu.mu (12..40), so cofactor degree <= N - R;
     the brief writer's uniform cap K <= 6 is the graded cap N <= 18 at best.
   - On M112's eps-line (Q = (-1,2,-1/2), eps = t), target 1 (no exceptional point anywhere): no certificate up to
     N = 40 (kernel dims 82, 321, 607 at N = 32, 36, 40); N = 44 needs > 3 GB with FLINT's LU (2.9x the matrix).
   - Theory (H^1 on P^1): N* <= max degree of the left kernel's minimal basis - 1; the kernel has 158 generators,
     about 143 of degree <= 40.
4. **The Groebner route in (w, family parameter) jointly is cheap** (mod p, CLAIM):
   - msolve on P^_i(w; (-1,2,-1/2), eps) in (A,B,C,Y,Z,eps): [1] in 1.4 s mod 65521 (F4 degrees <= 9;
     P^_9 of degree 11 never selected). So the whole eps-line, eps = 0 included, has no jet: M112's whole ray.
   - A single Macaulay matrix in (w, eps) needs a high degree: standard degree D <= 11 no; weights (5,4,3,3,2,2)
     D = 30, 32, 34 no (rank deficits 199, 488, 1086).

5. **Exact route that works: a Macaulay matrix in ALL variables (w and the family parameter), weights
   (4,3,2,2,1 | parameter 1)**, mod-p probe and Dixon lifting with M120's `lane/dixon_abcd.c` (`lane/affcert.py`).
   - On M112's eps-line: 1 lies in the row span at D = 22 mod 2^31-1 (rank 15311 of 18513 rows; triangular 5711),
     not at D = 21 (rank 11843 of 13605). Other weightings fail at the sizes tried: standard degree D <= 14;
     (5,4,3,3,2|2) D <= 34; (4,3,2,2,1|2) D = 24; (2,2,1,1,1|1) D = 16; (3,2,2,2,1|1) D = 18.
   - With eps of weight 1 the generators keep M119's generic weighted degrees 7..12: the family costs 4 degrees
     over M119's point certificate (D = 18).
   - Singular std+lift mod 32003 on the same system: no answer in 1100 s (1 GB). msolve: [1] in 1.4 s.

6. **Point certificate at (-1, 2, -1/2)** (exact, both checkers): pipeline test, D = 18, DEN 12772 bits, 1395 rows,
   19 s (`scratch/lane/cert/pt112test_D18.cert`, sha256 464847fd...).
7. **M119's numerators carry monomial factors** (exact, from the residual file): numerators 1, 2, 3, 6, 7, 8 are
   divisible by gs, hs, hgs, gs, hs, hgs; the true Laurent shifts are (-3,-2,-1), (-2,-1,0), (-4,-3,-1), (-3,-2,-1),
   (-5,-4,-2), (-5,-3,-2), (-4,-2,-1), (-6,-4,-2), (-5,-3,-2), (-7,-5,-3). Units off the guards, so dividing them
   out is free (affcert --divide-guards); it lowers the parameter degrees on lines and spurious guard structure.
8. **Coordinate lines are dearer than rays** (mod 2^31-1, `scratch/lane/probes_*.txt`): (1, g, 1), targets g^k
   (k <= 16), weights (4,3,2,2,1|1): nothing at D = 24, 25 (raw) and D = 24, 25, 26 (divided; cokernel 4682, 4316,
   3745, shrinking); half weight for g (8,6,4,4,2|1) D' = 46 raw: nothing. Extrapolation: D about 29-31, 80-130k
   rows: cluster scale. General lines: generator excess up to 16 (weights 1) or 6 (half weight) over M119's
   degrees: D' >= 56, beyond reach with this method (matrices of 10^5-10^6).

9. **EXACT: (AX)(i) at stage 10 on the whole ray t (-1, 2, -1/2), t != 0 (M112's point), complex jets included.**
   Certificate DEN = sum NUM * m * P^_j(w; (-1,2,-1/2), eps) over Z (1 = DEN/DEN on the eps-line; P^ the
   quasi-homogeneous numerators), Macaulay degree 22 in weights (4,3,2,2,1|eps 1), 14961 rows used, DEN 109375 bits,
   numerators up to 109460 bits, 410 MB (hex), 30 min on 8 cores (probe 76 s, lifting 7200 steps of p = 2^31-1).
   Checked by affcert.py (python-flint) and certcheck.py (standard library, own parser, generators recomputed from
   the residual file). Evidence `lane/evidence/ray112_D22.txt`; the certificate `scratch/lane/cert/ray112_D22.cert`,
   sha256 54cbd95795075544252c934839a993b22e795331553d01caa06e7b52b07b293c. Regenerate:
   `bash swarm/M123/lane/run_family.sh ray112 22 "e (-1) 2 (-1)/2 e" --weights 4,3,2,2,1,1 --solve --s32 --batch 400`.
   Why it proves the ray: if w' were a common zero of the numerators at tQ (t != 0), then w = t^(-nu) w' is a common
   zero of P^_j(.; Q, 1/t^2) (quasi-homogeneity), and the identity gives DEN = 0. Relative to M119's presentation
   (residuals necessary where h g s != 0: M119 REVIEW verdicts 1, 4).
10. **EXACT points** (both checkers): J_10(3, -7, 2) = {} (M60's four lines meet there; DEN 19805 bits, wide solver;
    `lane/evidence/ptM60_D18.txt`); J_10(-1, 2, -1/2) = {} (DEN 12772 bits; `pt112test_D18.txt`).
11. **Lines, mod 2^31-1, with the line parameter at half weight (8,6,4,4,2|t 1) and the guard factors divided out:**
    - (1, g, 1): at D' = 48 the lowest d(g) in the row span is g^6 (and g^6..g^24 all lie in it); rank 39360 of
      47151 rows; nothing at D' = 46 (raw). `lane/evidence/probe_1g1div_w864421_D48.txt`.
    - (1, -2, s): at D' = 46 the lowest d(s) is s^5; rank 31361 of 36421 rows. `probe_1m2sdiv_w864421_D46.txt`.
    - So the price rule observed: D' = 2 * 22 + (max excess of the generators in half units): 44 + 4 = 48 for the
      g-line, 44 + 3 = 47 >= 46 for the s-line (one less than the rule).
    - The exact solves need 4-6 GB of dense LU: cluster (LINES).
12. **Wide coefficients**: on lines with base point (3, ., .) the generators' integers reach 80-127 bits; M120's
    dixon_abcd.c takes < 2^78. `lane/dixon_wide.c` (a copy with two-limb entries and a 256-bit residual) handles
    < 2^127; tested on the point (3,-7,2) (item 10). affcert.py picks it automatically; its probe now feeds residues.

13. **Solver improvements** (tested on the point certificate, identical DEN): dixon_wide.c reads a wide right-hand
    side (guard-product targets above 2^63) and has a 32-bit LU in the solve mode (ABCD_S32=1; affcert --s32 now
    uses it): half the dense memory. Still beyond the workstation for lines: the digit bookkeeping (r x steps x 31
    bits, about 2 GB for the s-line) and the exact check need several GB; lines stay on the cluster.

14. **msolve on the six coordinate lines of the graph (guard t by a Rabinowitsch row), at 65521 and 65519: all
    [1]** (CLAIM, two primes; 27-76 s, 0.8-1.3 GB each): (1, g, 1), (1, -2, s), (3, 6, s), (3, -12, s), (3, g, 2),
    (3, -7, s). `lane/evidence/msolve_lines.txt`. Engine: M119's presentation (independent of the graph's CLAIMs,
    which come from qexp/CORE10/M25/M60 engines).
15. **Cluster, FAMILIES (msolve, -l 44, guards at weight 4):** cone_hs = the plane h0 = s0 through the origin,
    (1, a, 1, eps), guards a, eps: [1] at 65521 in 226 s, 32 GB (job 31049916): no exceptional point on the whole plane
    mod p (CLAIM, one prime; the second prime is in CONES). **plane1gs = the brief's plane (1, g, s), guards g, s: [1]
    at 65521 in 3 h 07, 386 GB, F4 up to degree 18 (job 31049915)**: the plane h0 = 1 has no exceptional point mod p.
    Note the cost ratio: the cone (one direction parameter + eps) 226 s / 32 GB against the affine plane (two
    direction parameters) 3 h / 386 GB: the eps-direction is cheap for msolve too. chart_h1 (both primes): running.

16. In the joint weights (4,3,2,2,1 | eps 1) the maximum of (M119 weight + eps-power) over the terms of each
    numerator is exactly M119's generic degree, and eps-terms attain it (36..2053 terms per numerator): eps acts as
    one more weight-1 variable that never raises a degree. Proof write-up for rays: `lane/RAYS.md`.

17. **EXACT: the ray through (3, -7, 2)** (M60's four lines meet there): DEN 168744 bits, 14963 rows, 632 MB, 41 min
    (wide solver), both checkers. `lane/evidence/ray3m72_D22.txt`, sha256 c49edd97...; `lane/RAYS.md`.
18. **Idea (not pursued): all of h0 != 0 from one rank statement.** Let M(a, b) be the degree-22 joint matrix of the
    eps-line of the direction (1, a, b) (constant in eps-structure, polynomial in a, b). Generically 1 is in its row
    span (rank 15311 at the directions tried). If rank M(a, b) = 15311 at EVERY (a, b) with a b != 0, then by the
    saturation argument (right kernel saturated, all its elements vanish on the constant column) 1 is in the row span
    at every such direction, so every ray with h0 g0 s0 != 0 has a degree-22 certificate: (i) at stage 10 on all of
    h0 != 0. Exactness would need the 15311-minors' common zeros (huge); mod p the rank-drop locus could be searched
    on lines of directions. Cheaper in mod-p evidence than in proof.

19. Heights: a ray certificate has about 8.5x the bits of the point certificate in the same direction (109375 vs
    12772 at (-1,2,-1/2); 168744 vs 19805 at (3,-7,2)), at 3.35x the rank (15311 vs 4571): about 7 bits per rank
    unit on rays against 3 at points. Lifting steps = 2 x bits / 31 (7200 and 11000 steps).

## Tools (lane/)
- `grading.py` (the hidden grading), `curve_matrix.py` (degree-18 matrix along a curve (P + tQ, E(t)), with .deg),
  `pointrank.c`, `graded_capped.c` (graded capped certificate mod p, LU in place, solution checked on all equations),
  `curve_system.py`, `param_system.py` (the system on any polynomial family; msolve input with guards),
  `macaulay.py` (Macaulay matrices in all variables), `singular_lift.py` (Singular std + lift),
  `affcert.py` (probe + Dixon + exact check; --tvar t --tmax K for targets t^k), `certcheck.py` (independent checker,
  standard library only), `gen_cluster.sh` (cluster generator: residuals + msolve inputs of planes/charts).

20. On M112's eps-line no target eps^b (b <= 12) lies in the row span at D = 20 or 21 either (mod 2^31-1): the
    degree 22 does not come from the point eps = 0 (which is regular); it is the regularity of the family.

21. Third reader (probabilistic, `lane/spotcheck.py`): the M112 ray certificate's identity vanishes at random points
    modulo 10^9+7, 998244353 and 2^61-1 (generators as listed in the file).

23. **Resumable exact certificates on the workstation** (`lane/chain_cert.sh`, affcert `--budget`, `--resume`,
    `--stop-at-sample`, `--finish`): the lifting stops cleanly at a time budget with the residual and digits on disk;
    a resumed run recomputes the LU and lifts on into a new digit file; the reconstruction reads all segments; a final
    `--finish` run reconstructs, checks and writes. Tested on the point certificate (three segments; identical DEN).
    This removes the one-hour limit's block on exact line certificates (item 13).

24. **Local exact certificate for the line (1, -2, s)** (`lane/chain_cert.sh 1m2s 46 ...`, started 07:49): probe
    348 s (d(t) = t^5), solve setup 387 s, 32-bit LU done at 651 s, lifting about 0.5 s per step (memory-bound sweeps
    over the 18762-wide LU). The first run died at 08:03 after 400 steps (the state file could not take a FLINT
    integer from the guard target; fixed: explicit ints) and was resumed from its digits and residual (state.json
    written by hand); the resumed run continues into abcd_1.out. Stopped cleanly at 08:50 (orchestrator: wrap up) after 8000 steps
    (abcd.out 400 + abcd_1.out 7600; state.json current); resume as below or by chain_cert.sh; result.md section 7. Runs of 45 min with resumes; state in `scratch/lane/cert/1m2s_D46.cert.work/state.json`.
    To continue by hand if the chain stops: `SW_MEM_GB=5 SW_TIMEOUT=3600 swarm/sw run M123 swarm/M123/lane/affcert.py
    swarm/M123/scratch/brief/m119/full_residuals.txt t 1 "(-2)" t 1 46 swarm/M123/scratch/lane/cert/1m2s_D46.cert
    --weights 8,6,4,4,2,1 --tvar t --tmax 24 --guard-target t --divide-guards t --threads 8 --solve --s32 --lean
    --batch 400 --resume --budget 2700 --stop-at-sample` (exit 4: resume again; exit 5: run the same with `--finish`
    in place of `--resume --budget 2700 --stop-at-sample`; then certcheck.py on the certificate).

25. **EXACT LINES on the cluster (both checkers inside the jobs; OUT 08:29, `rounds/R13/cluster_out/M123_LINES/`):**
    - (3, 6, s0), s0 != 0: D' = 46, d(s) = s^5, 29926 rows, DEN 230267 bits, 1723.6 MB, sha256 0ec2a7a2.., 3 h 19.
    - (3, -12, s0): D' = 46, s^5, 29888 rows, DEN 268918 bits, 2010.1 MB, sha256 6f0b4c50.., 2 h 45.
    - (3, -7, s0): D' = 46, s^5, 29964 rows, DEN 306829 bits, 2299.2 MB, sha256 c5ba1950.., 2 h 48.
    So [7773d0ac] (both lines) and M60's line (3, -7, t) of [1de2d8ff] are exact (relative to M119's presentation).
    - M60's general line (3+5t, -7+2t, 2+11t): the probe found D' = 55 with d(t) = (3+5t)^5 (2t-7)^6 (2+11t)^5, a
      guard product (the predicted 2 x 22 + 12 = 56, one less); exact lifting running (about 2.4 s per step).
    Certificates are kept on the cluster (../out/M123/LINES/TAG/).

## Cluster requests (cluster/README.md; job IDs in rounds/R13/JOBS.md)
- FAMILIES (msolve mod p): cone_hs [1] at 65521 (done); chart_h1 at 65521 and 65519 (all h0 != 0; if both [1]: (i) at
  stage 10 for every h0 g0 s0 != 0 mod p, a strong CLAIM); plane1gs (the plane h0 = 1).
- LINES (exact, auto_cert.sh): six coordinate lines running from bd5099c; hm72, M60gen, lineA waiting. A job prints
  `RESULT: CERTIFICATE VERIFIED` and `CERTIFICATE OK` and a sha256 when it succeeds: then the line is exact.
- CONES (msolve mod p, both primes): ten planes through the origin (gen_cones.sh); EPS0: eps = 0, all directions.
- Expected LINES timing (estimate): probe 5-10 min, 64-bit LU 10-20 min, lifting 15-20k steps (1-2 h), checks
  30-60 min (certcheck is pure Python): the six coordinate lines should end about 2-4 h after their start (04:16).
- If a fresh agent continues: read the OUT rows, record each result in result.md (the tables there), and for each
  exact line propose the graph change (result.md, "Relation to the graph").

22. **Ray sample (msolve, mod 65521): 100 of 100 random rational directions (1, a, b) give [1] on their eps-lines**
    (about 3 s each; `lane/evidence/ray_sample_p65521.txt`): no ray with a stage-10 jet in the sample (CLAIM).

## Found outside the task (for the final message)
- M119's numerators carry monomial factors (item 7): any multiplicity count at the guards from them (e.g. the brief
  writer's (7, 7, 6)) includes spurious factors.
- lane/dixon_wide.c: wide entries (< 2^127), a wide right-hand side, and a 32-bit LU in the SOLVE mode
  (ABCD_S32=1): half the dense memory of M120/M122/M124's Dixon solves (CERT21D holds 1 TB). Tested on point and ray
  certificates (identical DEN; the exact checks guard correctness).
- swarm/sw run: a non-integer SW_MEM_GB (4.5) makes the "capped at the RAM available" test fail with a bash error and
  skips it (systemd still gets MemoryMax=4.5G). The one-hour limit of sw run blocks local exact line certificates
  (they need about 1.5-2 h of LU and lifting); a resumable mode would fix it (dixon resume + digits on disk).
- The brief's premise "M119's system has no grading" (from M121) holds for the raw Cauchy system without a
  homogenising variable; the eliminated numerators have the parabolic grading with eps of weight 2 (item 1), which
  is what makes rays cheap.

## Pitfall met
- `pgrep -f`/`pkill -f` with a pattern that also occurs in the calling shell's command line kills that shell (exit
  144). Kill only by explicit PID.

## Dead ends
- The degree-18 Macaulay family certificate (the brief's form) on rays: graded degree > 40 even with no exceptional
  point (item 3). Not pursued further: the joint Groebner route is far cheaper.
