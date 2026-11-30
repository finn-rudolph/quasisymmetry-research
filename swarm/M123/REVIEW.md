Last updated 2026-11-30 10:45 by the referee of M123 (Claude Opus 5.5)

# M123 REVIEW: (AX)(i) at stage 10 on whole lines and rays, by exact family certificates

Object: `swarm/M123/result.md` (final, a315064), `NOTES.md`, `lane/RAYS.md`, `lane/` (scripts, `evidence/`),
`cluster/README.md`, the OUT rows of `rounds/R13/JOBS.md` and the logs in `rounds/R13/cluster_out/M123_*`. The lane's
certificates: rays and points in `swarm/M123/scratch/lane/cert/` (workstation, not in git), lines on the cluster
(`../out/M123/LINES/TAG/`). The referee's scripts and logs: `swarm/M123/review/` (`logs/`); scratch data in
`swarm/M123/scratch/review/`. Every run went through `swarm/sw run M123` (cores 0-7, at most 6 GB).

## Short answer

- **Sound.** Every decisive result I could check holds:
  - all eight ray certificates and both point certificates pass the referee's own checker `review/refcheck.py`
    (own parser, own grading, own generators on a family the referee names, own identity check; no code shared with
    the lane), 54-97 s and 0.5 GB per ray; their sha256 are the logged ones;
  - the four exact line certificates (on the cluster) pass the same checker in the referee's cluster job REFCHK
    (31074269, 10:15; 252-443 s and at most 2.6 GB each), with the logged sha256. The cluster-result checks pass
    (input hash, pinned commit, log read correctly), and the lane's generators on all nine LINES families agree with
    mine, guard divisions included;
  - a ray certificate regenerated from scratch with the lane's documented command is bit-identical (20 min);
  - a second derivation of the equations, M119's referee's direct engine (T and D from AX.md), certifies stage 10
    exactly at 14 sample points spread over all eight rays and four lines;
  - the hidden grading reproduces exactly from the residual file, with the lane's rho, its rank statement and its
    degree statement;
  - the inputs of the plane runs (cone h = s, plane h = 1, chart h = 1) are reproduced byte for byte by the
    referee's own exporter.
- **What is new.** The first exact (i) statements at stage 10 on whole one-parameter families:
  - eight lines through the origin: five in D_ell, two on its boundary v = 0, one on s = -2h;
  - four affine lines: (3, 6, s0), (3, -12, s0), (3, -7, s0), (1, -2, s0).

  The CLAIM facts [7773d0ac] and [0ffe66e9] become proved, and one of M60's four lines [1de2d8ff] is exact. Two
  planes are decided mod one prime; the graph said no plane was decided at stage 10.
- **The mechanism is not new in principle.** M120 already made its stage-15/17 equations weighted-homogeneous with an
  extra variable kappa, and certified lines through the origin. M123 found the analogous weights for M119's
  stage-10 numerators: eps = kappa^2 of weight 2, jets of weights 2a + c, and eps never raises M119's degree.
  M121 had found no such weighting with the dilation weights.
- **What the project needs is not reached, and the lane says so.** Theorem 1 needs (i) on the open set D_ell. Lines
  are measure zero; exact planes or volumes are out of reach in this form (single Macaulay matrices of about
  200k x 200k). The decisive pending run is FAMILIES chart_h1, mod p: all of h0 g0 s0 != 0 at stage 10.
- **Answer to the brief's decision question.** Family certificates are a working exact route for one-parameter
  families: a ray costs 20-60 min on the workstation, a coordinate line about 3 h on 32 cluster cores. In this form
  they are not a route for two parameters.

## Verdicts

Notation: P^_i(w; h, g, s, eps) = sum_k eps^k N_i^(k), with N_i M119's numerators (`full_residuals.txt`, sha256
f75c7748.., written by `swarm/M119/review/gen_full.py`), N_i^(k) their parts of weight rho_i - 2k (weights
(5, 4, 3, 3, 2) on w = (A, B, C, Y, Z) = (a40, a41, a42, a30, a31), 1 on h, g, s).

"Relative to M119's presentation" means the following:
- the N_i are necessary conditions for a complex stage-10 jet at every complex (h, g, s) with h g s != 0;
- M119 REVIEW verdicts 1 and 4, ACCEPTED;
- I re-read `gen_full.py`'s elimination: every pivot is a non-zero constant times h/g, and every paired determinant
  is a constant times h s / g^2. So only monomials in h, g, s are inverted, and the specialisation at any point with
  h g s != 0 is legitimate, s = -2h included;
- M119's (h, g, s) are the graph's (h0, g0, s0), and its stage is the nominal stage (M119 REVIEW, "Statement and
  dictionary").

1. **Rays: J_10(t Q) = {} for every complex t != 0, complex jets included**, for Q = (-1, 2, -1/2), (3, -7, 2),
   (1, 1, 1), (1, -2, 3/2), (1, 1, 3/4), (1, 1, -2), (1, 3, 2), (-2, 5, 1) (result.md 1b, `lane/RAYS.md`).
   **ACCEPTED (exact, computer-assisted), relative to M119's presentation.**
   - Proof read line by line (`RAYS.md` Sections 1-3). The scaling identity (*) holds term by term once the grading
     holds. With lam = 1/t, a common zero w' at t Q gives the common zero t^(-nu) w' of P^_i(.; Q, eps) at
     eps = t^(-2). The identity DEN = sum NUM m F_j in Z[w, eps] excludes common zeros at every eps. Since
     Q_h Q_g Q_s != 0, the guards are non-zero on the whole ray.
   - The referee's check (`review/refcheck.py`, logs `review/logs/refcheck_ray*_D22.txt`), for each certificate:
     - the sha256 is as logged;
     - the grading holds;
     - each listed generator is a positive integer multiple of the referee's G_i on (Q, e);
     - the target is 1, DEN != 0;
     - the identity holds coefficient by coefficient over Z (14960-14963 rows, DEN 109-169 kbit).
   - Negative controls: rejected with one changed numerator digit, a changed direction, a changed target, and
     eps = 1 in place of e (`review/refcheck.py` runs on `scratch/review/pt_corrupt.cert` and the point
     certificate).
   - Reproduction: the ray (1, 1, 1) was regenerated from scratch with the lane's `affcert.py` at HEAD (the
     command of `RAYS.md`, output to the referee's scratch), in 20 min on 8 cores. The certificate is
     **bit-identical** (sha256 9cdf50c6.., `review/logs/regen_ray111_D22.txt`).
   - Cross-engine consistency, not proof:
     - (-1, 2, -1/2) is M112's line. M120's ILINE7 (ACCEPTED, M120 REVIEW verdict 9) has J_17 = {} there, in
       M112's presentation. J_10 = {} implies J_17 = {} (AX.md 4.5-4.6: the conditions of stage <= 10 are among
       those of stage <= 17). So two independent engines agree, and M123's statement is the stronger one;
     - (1, 1, 1), (1, 1, -2), (1, 1, 3/4) are exact points of M119's referee's direct engine;
     - (1, -2, 3/2) is X29's exact point [73f54d5f];
     - **a second derivation of the equations at points of every family**: M119's referee's direct engine builds T
       and D from AX.md's definitions, with no use of M119's elimination. It gives an exact unit-ideal certificate
       at stage 10 (degree 18, 11-20 s each) at the following points
       (`review/direct_points.sh`, `review/logs/direct_points.txt`):
       - one or two points on each ray: t = 2 and t = -1/2 on M112's, (6, -14, 4), (-3, -3, -3), (2, -4, 3),
         (2, 2, 3/2), (-1, -1, 2), (2, 6, 4), (2, -5, -1);
       - on each line: (3, 6, 1), (3, 6, 2), (3, -12, 1), (3, -7, 1), (1, -2, 1).

       (-1, -1, 2) has the denominator of M119's (1, 1, -2), 12433 bits, as the sign symmetry (h, g, s) -> -(h, g, s)
       predicts.
2. **Lines: J_10(3, 6, s0) = J_10(3, -12, s0) = J_10(3, -7, s0) = J_10(1, -2, s0) = {} for every complex
   s0 != 0**, complex jets included (result.md 1a; the last one finished at 09:12 after the lane, OUT row 09:19).
   **ACCEPTED (exact, computer-assisted), relative to M119's presentation.** Certificates checked by the lane's two
   programs inside the cluster jobs and by the referee's refcheck.py in REFCHK.
   - Proof: an identity DEN * t^5 = sum NUM m F_j over Z, with F_j = c_j G_j / t^(e_j), c_j > 0. At t = s0 != 0
     the F_j have the zeros of the N_j, and the identity gives DEN s0^5 = 0. Each line lies in h0 g0 s0 != 0
     except at s0 = 0.
   - Cluster-result check (`rounds/R13/cluster_out/M123_LINES/`):
     - each job regenerated the residuals and checked sha256 f75c7748.. (`full_residuals.txt: OK`);
     - each ran checkout bd5099c8, the pinned commit of the SUB rows. Its `certcheck.py` and `param_system.py`
       equal HEAD's. Its certificate writer has HEAD's format (`git show bd5099c8:swarm/M123/lane/affcert.py`);
     - each log reads `RESULT: CERTIFICATE VERIFIED`, then `CERTIFICATE OK: ... DEN * (1*(0, 0, 0, 0, 0, 5))`, then
       the sha256;
     - 1m2s was restarted once (preempted 06:01); the restart ran from scratch at the same commit.
   - The referee's checks:
     - `review/make_tests.py lines` writes the generator blocks of all nine LINES families with the lane's own
       code;
     - refcheck finds each equal to its recomputed G_j up to positive constants. The guard powers it reports are the
       largest possible, e.g. t^1 on numerators 1, 2, 3, 6, 7, 8 of the s-lines;
     - the target path (t^K) is tested on a shifted ray certificate (`make_tests.py shift`), accepted with e^5 and
       rejected with e^4;
     - REFCHK (job 31074269, checkout 141a1d7c, whose `review/refcheck.py` has sha256 372824bb.., the file tested
       here; log `rounds/R13/cluster_out/M123_REFCHK/REFCHK_31074269.txt`):
       - each certificate has the logged sha256: 36s 0ec2a7a2.., 3m12s 6f0b4c50.., 3m7s c5ba1950.., 1m2s d50c7dcd..;
       - the generator check passes with the guard powers listed;
       - the target is t^5;
       - `REFCHECK OK` on 29926, 29888, 29964 and 29990 rows;
       - 309, 375, 443 and 252 s, at most 2.6 GB; exit 0.
   - Second derivation at points (not proof of the lines): the direct engine certifies (3, 6, 1), (3, 6, 2),
     (3, -12, 1), (3, -7, 1), (1, -2, 1). The graph's CLAIM evidence for these lines comes from CORE10 at two
     primes, with M50's core (e50) as well for (1, -2, t), (3, 6, t), (3, -12, t). So each line now rests on at
     least three derivations of the equations.
3. **Points: J_10(3, -7, 2) = J_10(-1, 2, -1/2) = {}** (result.md 1c). **ACCEPTED (exact)**: refcheck passes on
   both (`review/logs/refcheck_ptM60_D18.txt`, `review/logs/refcheck_pt112test_D18.txt`). Not new as statements:
   both points lie on the rays of verdict 1.
4. **The grading** (result.md Section 5, NOTES items 1, 16). **ACCEPTED (exact)**, from the residual file with the
   referee's parser (`review/grading_check.py`, `review/logs/grading_check.txt`):
   - all defects rho_i - wt are even, with rho = (14, 12, 20, 18, 22, 20, 18, 26, 24, 28) and largest eps powers
     (4, 3, 6, 5, 7, 6, 5, 8, 7, 9);
   - the term-difference lattice has rank 8 of 8 without eps and 8 of 9 with eps;
   - in weights (4, 3, 2, 2, 1 | eps 1), the largest degree of each P^_i is M119's generic degree
     (7, 6, 9, 8, 10, 9, 8, 11, 10, 12).

   The reading as the parabolic scaling (x, y, z) -> (mu^2 x, y, mu z) is consistent with the weights 2a + c of the
   five jets (checked against M119's a_kj convention). It is not derived from the statement's definitions: CLAIM
   (heuristic), and nothing depends on it.
5. **Monomial factors** (NOTES item 7). **ACCEPTED (exact).** Numerators 1, 2, 3, 6, 7, 8 are divisible exactly by
   g s, h s, h g s, g s, h s, h g s (`grading_check.txt`). Off the guards this is harmless.
6. **Planes mod p: the plane h0 = s0 (cone (1, a, 1, eps), guards a, eps) and the plane h0 = 1 ((1, a, b, 1),
   guards a, b) have no stage-10 jet with the guards non-zero, mod 65521.** **CLAIM (one prime each).**
   - The logs `rounds/R13/cluster_out/M123_FAMILIES/` read `UNIT`, with `-l 44`, mode g1, guard weight 4, at
     checkout 03b7741.
   - The input hashes cec7636e.., 507371ee.. are reproduced by the referee's exporter (`review/export_ms.py`, then
     `qslib.msolve reweight --guards 4`), and so are those of chart_h1 at 65521 (276e7dee.., zg4 8dd282c0..). So
     the cluster solved exactly the family the referee writes.
   - The reading of the cone is right: (1, a, 1, c) at c = 1/h0^2 is the chart point (h0, g0, h0), so the cone
     covers every point of h0 = s0 with g0 h0 != 0.
   - Second prime: CONES and PLANE2, still waiting.
7. **The six coordinate lines are [1] mod 65521 and 65519** (msolve, guard t; `lane/evidence/msolve_lines.txt`).
   **CLAIM (two primes).**
   - Reproduced for (1, g0, 1) and (3, g0, 2) at both primes with the referee's exporter, `UNIT`, 12 s and 1.2 GB
     each (`review/logs/msolve_lines_referee.txt`).
   - For the four s-lines, this is superseded by verdict 2.
8. **Ray sample: 100 of 100 random directions (1, a, b) give [1] on their eps-lines** (mod 65521;
   `lane/evidence/ray_sample_p65521.txt`). **CLAIM (one prime)**, read, not rerun. eps = 0 regular at three
   directions (NOTES item 2): **CLAIM**, not rerun.
9. **Prices** (result.md Section 3, NOTES items 3, 5, 8, 11, 20, 25). **CLAIM** (mod 2^31-1, one prime, within the
   weightings tried), read against the logs and evidence files:
   - rays first succeed at joint degree 22 (not at 21);
   - s-lines at 46, (1, g, 1) at 48 (raw at 46: none), M60's general line at 55;
   - the brief's form (degree-18 multiplier sets, graded cofactors) fails up to N = 40 on M112's eps-line.

   These are measurements of minimal degree for this method and these weights, not lower bounds for every method.
10. **Tools.** `lane/dixon_wide.c` (entries < 2^127, a wide right-hand side, 32-bit LU in solve mode) and the
    resumable lifting (`--budget/--resume/--finish`, `chain_cert.sh`) are tools, not results. Their output is guarded
    by the exact checks: identical DEN on the point certificate, and every certificate above passes refcheck.

## Errors and overstatements

1. result.md Section 5, last bullet: "(computed, mod p) No exceptional point anywhere". Correct: "no exceptional point
   on any family tested (eight rays and 100 random rays at one prime, six coordinate lines at two primes, M60's
   general line at one prime, two planes at one prime)". The sentence's own "supports" is right; the heading is not.
2. result.md Section 3, "Line annihilator. The brief's 'line annihilator' is the lowest-degree d(t) in the row span of
   the Macaulay matrix in the jets AND the parameter at degree D".
   - That is a different object. The brief's d_l is the generator of {d : d e_0 in the Q[t]-row span of M119's
     degree-18 matrix}, with unbounded t-degree.
   - The lane's d_D(t) depends on D and the weights. Its limit is the generator of I ∩ Q[t], which divides d_l.
   - Say "lowest target at joint degree D". The brief's d_l itself was not computed by the lane; its guard-only
     form is the brief writer's first test (mod p).
3. result.md Section 4, "[7773d0ac] becomes exact ... and so does M60's line (3, -7, t) of [1de2d8ff]".
   - [1de2d8ff] is a fact about four lines. It stays open (CLAIM) with one line exact.
   - The lane rightly made "becomes exact" wait for a referee's check (its next sentence); REFCHK has now passed.
4. result.md 1b, "(i) at stage 10 on M112's ray, and therefore at stages 15 and 17 on M112's line, where M120's
   ILINE6/ILINE7 live (in M112's presentation)".
   - J_10 = {} implies J_L = {} for L >= 10 in the statement's own terms.
   - The stage-15 and stage-17 statements on that line are already ACCEPTED (M120). What is new is a second,
     independent engine and the lower stage, not a statement at 15 or 17.
5. result.md "Most important first" item 3 and Section 12, "a hidden grading"; "The brief's premise 'no grading' holds
   only for the raw system".
   - Weighted homogenisation with a new variable and certificates on lines through the origin are M120's method
     (`swarm/M120/result.md`, "The method": kappa of weight 1, the z-parity, lines (a, b, g) = s (A, B1, B0);
     ILINE7 is M112's ray).
   - New here: the weights for M119's eliminated numerators, eps = kappa^2 of weight 2 by the z-parity, and the
     fact that eps never raises M119's degree.
   - M121's premise was "no grading without a homogenising variable, and no identity up to 22 with the dilation
     weights", and both remain true.
6. `lane/RAYS.md` Section 5, "the converse costs only the factor 4 in degree (22 against M119's 18)". It is 4 more
   degrees, not a factor 4. The regeneration command in `RAYS.md` Section 4 lacks the `--lean` of result.md 1b;
   harmless, since both forms produce a certificate.
7. result.md Section 2, row "Joint Macaulay probes ... (1, g, 1) has lowest d(g) = g^6 at D = 48". Mod one prime,
   with the guard factors divided out. The brief writer's t^7 is with them; not a contradiction, but the two should
   not be compared as the same quantity (see 2).

## Relation to the graph

Proposed texts. "M119's presentation" as in Verdicts.

- **New fact, a part of (AX)(i) [73f54d5f]** (verdict 1):
  > **(AX)(i) at stage 10 on eight lines through the origin (M123).** For Q = (-1, 2, -1/2), (3, -7, 2), (1, 1, 1),
  > (1, 3, 2), (-2, 5, 1) (in D_ell), (1, -2, 3/2), (1, 1, 3/4) (on v = 0) and (1, 1, -2) (on s0 = -2h0, outside
  > D_ell), J_10(t Q) is empty for every t != 0, complex jets included, relative to M119's presentation.
  > Evidence: [exact | ACCEPTED], computer-assisted (M123 REVIEW verdict 1).
  > - The method: M119's numerators are quasi-homogeneous with eps of weight 2, so a line through the origin is
  >   the eps-line of its direction.
  > - Per direction, one identity DEN = sum NUM m P^_j(w; Q, eps) over Z at joint degree 22, 14960-14963 rows, DEN
  >   109-169 kbit.
  > - Checked by the lane's affcert.py and certcheck.py and by the referee's refcheck.py, which recomputes the
  >   generators.
  > - Certificates are not in git (410-632 MB each). Regenerate with the command in `swarm/M123/result.md` 1b,
  >   20-60 min each on 8 cores; sha256 in result.md 1b.
  > - One certificate was regenerated bit for bit by the referee.
  > - Consistent with M120's ILINE7 (stage 17, M112's presentation) on the first line.
  > - M119's referee's direct engine (equations derived from AX.md) has exact stage-10 certificates at points of
  >   every one of the eight lines.
  > Files: `swarm/M123/lane/RAYS.md`, `swarm/M123/lane/evidence/ray*_D22.txt`, `swarm/M123/review/logs/`.
- **[7773d0ac]: proved** (verdict 2). Add the evidence:
  > [exact | ACCEPTED] For every complex s0 != 0, J_10(3, 6, s0) = J_10(3, -12, s0) = {}, complex jets included,
  > relative to M119's presentation (M123 REVIEW verdict 2).
  > - Identity DEN * t^5 = sum NUM m F_j over Z, F_j M119's numerators on the line with the factor t divided out
  >   where it divides.
  > - Joint degree 46 in weights (8, 6, 4, 4, 2 | t 1). 29926 and 29888 rows; DEN 230 and 269 kbit.
  > - Certificates on the cluster, `../out/M123/LINES/{36s,3m12s}/`, sha256 0ec2a7a2.., 6f0b4c50..
  > - Checked by the lane's two programs in the jobs, and by the referee's refcheck.py in REFCHK.
  > Files: `rounds/R13/cluster_out/M123_LINES/`, `rounds/R13/cluster_out/M123_REFCHK/`.

  The existing CLAIM line (CORE10/e50, two primes) stays as a second engine.
- **[0ffe66e9]: proved.** The same text for (1, -2, s0): 29990 rows, DEN 202 kbit, sha256 d50c7dcd..,
  job 31054942 (one restart).
- **[1de2d8ff]: stays open.**
  - Add the evidence line for (3, -7, t): [exact | ACCEPTED], as above; 29964 rows, DEN 307 kbit, sha256
    c5ba1950..
  - Add a CLAIM line for (3, t, 2): msolve on M119's presentation, two primes (lane and referee).
  - Note: (t, -7, 2), (3, t, 2) and the general line have exact runs pending (LINES hm72, 3g2, M60gen).
- **[73f54d5f], Notes.**
  - Replace "No plane is decided at stage 10" with: "The planes h0 = s0 and h0 = 1 are decided at stage 10 mod 65521
    (M123, msolve on M119's presentation, guards at weight 4: 226 s and 32 GB; 3 h 07 and 386 GB; M123 REVIEW
    verdict 6). Direct F4 in CORE10's form decides none in 3 GB (M51, M60)."
  - Add: "M119's line (1, g0, 1): [1] mod 65521 and 65519 (M123, lane and referee); exact run pending (LINES 1g1)."
    This sharpens M119's "off finitely many g0".
- **New structure fact** (verdicts 4, 5), with M119's generic fact [fc3ae9bc] or as a tool fact:
  > **M119's stage-10 numerators are quasi-homogeneous (M123).**
  > - With weights (5, 4, 3, 3, 2) on (a40, a41, a42, a30, a31), 1 on h, g, s and 2 on a new eps, the numerators
  >   are the slice eps = 1 of P^_i with P^_i(lam^nu w; lam h, lam g, lam s, lam^2 eps) = lam^rho_i P^_i, where
  >   rho = (14, 12, 20, 18, 22, 20, 18, 26, 24, 28).
  > - The defects are even (the z-parity). In weights (4, 3, 2, 2, 1 | eps 1), eps never raises M119's degrees.
  > - No other grading exists (difference lattice of rank 8 of 9).
  > - Consequences: J_10 at a chart point depends only on its class in P(1, 1, 1, 2). A line through the origin is
  >   the eps-line of its direction.
  > - Numerators 1, 2, 3, 6, 7, 8 carry the factors g s, h s, h g s, g s, h s, h g s.
  > Evidence: [exact | ACCEPTED] (M123 `lane/grading.py`; the referee's `review/grading_check.py`).

  The same principle in M112's presentation is M120's kappa homogenisation.
- **Not new:** the points (3, -7, 2) and (-1, 2, -1/2) (on the rays). Also the ray sample, the eps = 0 regularity and
  the prices (CLAIM, method measurements): at most a note on [73f54d5f]: "a ray costs joint degree 22 in M119's
  presentation, a coordinate line 46-48 and a general line 55 (M123, mod p)".

## Open questions

1. (Pending FAMILIES chart_h1.) Is (i) at stage 10 true at every complex (h0, g0, s0) with h0 g0 s0 != 0, mod 65521
   and 65519? Stage 11 is known mod two primes [0ff527cf].
2. Does every direction Q with Q_h Q_g Q_s != 0 have a degree-22 ray certificate?
   - Given 3, rank 15311 of the degree-22 ray matrix at Q suffices. Is the rank 15311 at every such direction?
   - If not, where (mod p) does it drop, and how high must the degree go there?
3. Is the generic rank of the degree-22 ray matrix with the row e_0, over Q(a, b) for directions (1, a, b), equal to
   that of the matrix alone (15311)? An identity of this kind, proved once (like M119's 59 functionals at infinity
   for degree 18), would turn rank lower bounds at single directions, or on boxes, into exact (i) statements on
   cones of directions. See Next steps 3.
4. What is the minimal joint degree, and the matrix size, of an exact certificate for one plane through the origin
   (for example the cone h = s)? The lane's estimate, about 200k x 200k at degree 48, is not measured.
5. Do the stage-11 to stage-17 equations of M119's presentation carry the same parabolic grading? Is M120's kappa
   homogenisation the same scaling as M123's eps = kappa^2? If the two agree, a dictionary between M112's lines
   through the origin and M119's eps-lines follows.
6. Why does the brief's form (M119's degree-18 multipliers, cofactors in the parameter) need graded degree > 40 on a
   ray where the joint matrix works at 22? This is the gap between the module span and the ideal at bounded degree.

## What it answers

- **Brief item 1 (exact lines with guard-only d).**
  - M112's line: done, and it is the ray of (-1, 2, -1/2).
  - (3, 6, t), (3, -12, t), (1, -2, t) and (3, -7, t): done, ACCEPTED.
  - (1, g0, 1), (3, t, 2), (t, -7, 2), M60's general line and the random line A through D_ell: running on the
    cluster.
  - Five rays in D_ell: done.
- **Brief item 2 (the price).** Reported per family: joint degree, rows, DEN bits, time. The brief's d_l mod two
  primes was not computed as defined (Errors 2). msolve's `[1]` at two primes on the coordinate lines shows that
  the elimination ideal of each line is supported on its guard, which is what the brief needed.
- **Brief item 3 (two parameters).** Mod p only: two planes at one prime; chart_h1 is pending. Exact planes are not
  reached, with a size estimate.
- **The brief's decision.** "If it fails, the obstacle is the size of the certificate." It did not fail on lines; it
  fails on planes for size. There was no exceptional set to make explicit on any family tested.
- **Premise check.**
  - The brief asked the right first question: the price of a whole line, and whether family certificates are a
    route.
  - Two premises were off:
    - "no grading" (from M121), which held only for the raw system without a homogenising variable;
    - the form "M119's degree-18 multiplier sets with polynomial cofactors", which turned out far dearer than a
      joint Macaulay matrix.
  - The lane found both and switched; that was the right call.
  - What the project needs is (i) on D_ell (Theorem 1 [c288533e], scope [6394de0d]), or over pi(E_T(R)) ∩ D_ell
    in the container form [30948700]. Neither is a union of lines. The lane's exact output upgrades four CLAIM
    facts and gives a reliable one-parameter pipeline; the main open question is unchanged.
- **For the equilibrium problem.** Theorem 1's status does not change.
  - (i) now holds exactly, at stage 10, on whole lines. Five of the eight rays lie in D_ell.
  - Each affine line meets D_ell in an open piece: (3, 6, s0) for s0 > 3/2; (3, -12, s0) for s0 < 6;
    (3, -7, s0) for s0 < 19/4; (1, -2, s0) for s0 < 3/2 (s0 != 0).
  - Remaining: everything two-dimensional exactly; h0 = 0 at stage 10 [344bb284]; chart_h1 mod p.

## Tools and techniques

- **eps-lines (rays).**
  - Any exact point statement in M119's presentation extends to the whole line through the origin, with complex
    t, for 20-60 min of workstation time (joint degree 22, about 15k rows).
  - Where a point is of interest (M112's point, X29's point, M60's meeting point, points of v = 0), the line
    through the origin is now the cheap unit, and the right one to state.
- **The joint Macaulay matrix in (jets, family parameter).**
  - The parameter gets half weight on affine lines. Guard factors are divided out first.
  - The mod-p probe finds the lowest guard-product target.
  - Dixon lifting runs with wide entries and a 32-bit LU, resumable. The cluster pipeline `lane/auto_cert.sh` does
    a coordinate line in about 3 h on 32 cores and under 25 GB.
- **`lane/dixon_wide.c`'s 32-bit LU in solve mode** halves the dense memory of Dixon solves. M120/M122-type solves
  (CERT21D) could use it; the exact checks downstream guard correctness. Worth a test there.
- **The referee's `review/refcheck.py`.** Standard library only, families named by the checker, guard divisions,
  arbitrary univariate targets. It checks any one-parameter affcert certificate without guard rows; a ray takes
  about a minute.
- Not new: weighted homogenisation with an extra variable (M120); unit tests by msolve with guard weights (qslib).

## Important

- **REFCHK passed (10:15).** The four lines are ACCEPTED, so the graph merge can mark [7773d0ac] and [0ffe66e9]
  proved and add the exact line to [1de2d8ff].
- **The large files.**
  - The four line certificates on the cluster (1.5-2.3 GB each, about 7.6 GB in all) are the only copies of
    evidence that is regenerable in about 3 h each. They belong in INDEX.md's "Large files outside git", with
    their sha256.
  - So do the eight ray certificates (3.9 GB in `swarm/M123/scratch/lane/cert/`; regenerable, 20-60 min each).
  - The local 1m2s work directory (`swarm/M123/scratch/lane/cert/1m2s_D46.cert.work/`, 1.4 GB) is superseded by
    the cluster certificate and can be deleted now.
- **Cancellation rules.** The lane's rules for the waiting jobs (result.md Section 8) are right. Every CONES plane
  and PLANE2 lie inside h0 != 0 (M119's residuals divide by h), so chart_h1 at the same prime subsumes them: cancel
  CONES and PLANE2 at a prime once chart_h1 is `[1]` at that prime.
- **No fact is shown wrong.**
  - The new results agree with M120's ILINE7 (stage 17 on M112's line) and with every exact point in the graph.
  - [73f54d5f]'s note "No plane is decided at stage 10" is outdated (mod p).

## Next steps

1. **Addenda** (no lane): LINES 1g1, 3g2, hm72, M60gen, lineA as they finish. Each one is the same
   driver with its sha256 and target (`cluster/README.md`, REFCHK, last paragraph). Also FAMILIES chart_h1 (both
   primes), CONES, PLANE2.
2. **Lane proposal A, "the price of an exact plane"** (cluster, mod p first; 4-6 h).
   - Probe the joint Macaulay degree and rank of the cheapest cone family, (1, a, 1, eps) = the plane h0 = s0, in
     weights (w | a, eps) chosen as for lines.
   - Report the dense block's size and an estimate of DEN and of the lifting time.
   - Decide from the measurement whether one exact plane is within the cluster's 1.5 TB nodes and 48 h jobs.
   - Only if the user wants exact two-parameter statements; it does not by itself approach D_ell.
3. **Lane proposal B, "cones of directions by rank certificates"** (my idea, sharpening result.md Section 10).
   e_0 lies in the row span of the degree-22 ray matrix M(Q) at every direction Q of a set K if two things hold:
   - (A), once and exactly: the generic rank over Q(a, b) of [M; e_0] equals 15311. An identity, proved for
     example by 992 polynomial functionals that annihilate every row and e_0, in the manner of M119 verdict 4.
     Specialisation never raises a rank;
   - (B), for each Q in K: rank M(Q) >= 15311. A lower bound, so certifiable on boxes of directions by verified
     floating-point linear algebra on a 15311-minor (the dense block is about 10k x 10k), or exactly at points.

   Together they give (i) at stage 10 exactly on the whole cone over K, every eps included. K can be any compact
   set of directions in D_ell away from its walls g s = 0 and v = 0, and away from h = 0, where M119's residuals
   are not valid (D_ell contains points with h0 = 0). The walls and h0 = 0 need their own arguments.
   - First a feasibility probe (workstation, 2-3 h): the conditioning of the dense block at a few directions, its
     variation along a short segment of directions, and the dimension of the degree-22 dual at infinity mod p.
   - This is the only route I see to an exact statement on an open subset of D_ell with the present tools.
   - Odds: (A) is a structured algebra problem with a precedent (M119); (B) may fail on conditioning. I would give
     the probe 1-2 days of effort before deciding.
4. **Small check (orchestrator's choice; Open question 5).**
   - Compare M120's weights with the parabolic ones, through the dictionary between M112's and M119's coordinates.
     M120 puts kappa, a, b, g at weight 1 and the unknowns of index j at weight j; the parabolic weights are 2a + c
     per Cauchy coefficient, with eps = kappa^2 at weight 2.
   - A one-hour script on the existing exports would do it.
   - If the weights differ, probe M120's universal (ii-a)(b) problem in the parabolic weights mod p before more is
     invested in degree 21 (CERT21D).
5. The h0 = 0 plane at stage 10 [344bb284] needs a presentation that does not divide by h (M119's ZERO_H template
   or M60's plane core); the cone trick then applies to (0, 1, a, eps). Not urgent.

## Reproduction (the referee's runs)

All from the repository root; `R=swarm/M123/scratch/review/res/full_residuals.txt`,
`C=swarm/M123/scratch/lane/cert`.

| Run | Time | Log |
|---|---|---|
| `bash swarm/M123/lane/gen_residuals.sh swarm/M123/scratch/review/res` (in `sw run`, PY=.venv python): residuals, sha256 f75c7748.. `OK` | 7 s | terminal |
| `sha256sum $C/ray*_D22.cert $C/pt*_D18.cert`: all ten as logged in result.md | 6 s | terminal |
| `refcheck.py $C/TAG.cert $R --param e --family QH QG QS e` for the eight rays; `--family 3 (-7) 2 1` for ptM60 | 54-97 s, 0.5 GB each | `review/logs/refcheck_*.txt` |
| `refcheck.py` negative controls (a changed digit, direction, target, eps = 1) | 2 s each | terminal (all `REFCHECK FAILED`) |
| `make_tests.py lines $R ...`, then `refcheck.py` on each `TAG_gens.cert` with the line's family and `--divide` | 20 s; seconds each | terminal (generator check passes on all nine) |
| `make_tests.py shift $C/ray112_D22.cert ... 5`, `refcheck.py ... --target e^5` (OK) and `e^4` (FAILED) | 57 s | terminal |
| `refcheck_lines.sh` locally on a TEST tag (the ray112 certificate) | 57 s | terminal |
| `grading_check.py $R` | 22 s | `review/logs/grading_check.txt` |
| `export_ms.py $R a,c 1 a 1 c ... --guards a,c` (and the plane, chart), `qslib.msolve reweight --guards 4`: hashes equal the cluster inputs | 2-10 s | terminal |
| `export_ms.py $R t 1 t 1 1 ... --guards t --run` and `3 t 2 1`, primes 65521, 65519 | 12 s, 1.2 GB each | `review/logs/msolve_lines_referee.txt` |
| `affcert.py $R e 1 1 1 e 22 swarm/M123/scratch/review/regen/ray111_D22.cert --threads 8 --weights 4,3,2,2,1,1 --solve --s32 --batch 400` (SW_MEM_GB=5): sha256 9cdf50c6.., bit-identical to the lane's | 1210 s, 8 cores | `review/logs/regen_ray111_D22.txt` |
| `PY=.venv/bin/python bash swarm/M123/review/direct_points.sh swarm/M123/scratch/review/direct` (in `sw run`): 14 points, all `RESULT unit ideal (exact certificate)` | 4 min | `review/logs/direct_points.txt` |
| Cluster: REFCHK (31074269, checkout 141a1d7c), `bash swarm/M123/review/refcheck_lines.sh 36s <sha> 't^5' 3m12s <sha> 't^5' 3m7s <sha> 't^5' 1m2s <sha> 't^5'`: four `REFCHECK OK`, exit 0 | 23.5 min, 2 cores, peak 9.2 GB (job) | `rounds/R13/cluster_out/M123_REFCHK/REFCHK_31074269.txt` |
