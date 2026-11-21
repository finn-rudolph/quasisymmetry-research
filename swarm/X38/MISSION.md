Last updated 2026-11-21 09:00 by the brief writer of X38 (Claude Opus 5.5)

# X38: (AX)(i) at all parameters: decide one plane mod p by certificates over its function field, or reduce it

You are lane X38 (Codex). Rules: rules/COMMON.md, rules/LANE.md, rules/CLUSTER.md.

Model: Astra at effort ultra. Cores 8-11 (`swarm/.state/X38.cores`). Kind: target lane (formulation). The aim, in the
user's words: "not to forcefully prove some rigorous statement, but to understand the structure of the problem".
Read `PRIOR_ART.md` in this directory first. It measured the main lead, and this brief is built on its numbers.

## Handover rule (read before anything else)

Little Astra usage is left: you may be stopped at any time, and a successor (another model, chosen by the
orchestrator) must be able to continue from this file and `NOTES.md` alone. Think as long as the problem needs; the
only requirement is that nothing you think or measure lives only in your context. Therefore:
- Create `NOTES.md` at once, with a block **RESUME HERE** at its top: the current step and why; what is running
  (command, PID, output file, expected end and memory); the last numbers with their files; the next step.
- Write your ideas and results into `NOTES.md` as they come, repeatedly: each idea with your reasoning for or against
  it, each measurement with its file, each dead end with the reason. Rewrite RESUME HERE whenever the step changes and
  before any long run (with its exact command and expected cost).
- Run `swarm/sw sync X38 <TAG> "<one line>"` after each notable idea or result.

## Question

(AX)(i) at stage 10 for all (h0, g0, s0) with g0 s0 != 0: no invariant stage-10 jet with s0 != 0 (fact 73f54d5f). A
higher nominal stage is allowed if it serves Theorem 1 equally; stage 11 does (`swarm/M60/MISSION.md`, Question: M27
Theorem A applies (AX) to the jet of an analytic field). This is the bottleneck of Theorem 1. Lines are decided mod p
in seconds (weighted F4, K70). No plane is decided, even mod p, in any formulation tried. Wanted: a formulation or a
reduction that decides ONE plane mod p, as the step towards all parameters.

## What is known (read the files; this is only a map)

- **Exact.** One point over Q, (1, -2, 3/2). Generic validity: (i) holds off a proper Zariski-closed Z, but Z is not
  explicit (fact fc3ae9bc; M42-M50).
- **CORE10.** The symbolic stage-10 core: 19 polynomials in s1v, s2v, nr2, nr3, ni2 over Z[h0, g0, s0], with
  polynomials 0-4 the stage-9 core. Its 18 pivots are constants times parameter monomials, so the guards are
  h0 g0 s0 only, and any line or plane is obtained by substitution (K42). Loader: `swarm/M46/m46lib.py`
  `load_core()`, hash-pinned; its cache exists, so loading takes seconds.
- **Lines, mod p (CLAIM).** Five lines are `[1]` at 65521 and 65519 (facts 0ffe66e9, 1de2d8ff); weighted F4 decides
  such lines in 5-71 s.
  The in-plane generic line (3, -7 + 2t, 2 + 11t) of the plane h0 = 3 is `[1]`: at stage 11 in 9.4 s
  (`swarm/M60/REVIEW.md` item 7); at stage 10 (CORE10, weights (2,4,1,3,2)) at 65521 and 65519 in 30 s, 0.22 GB
  (`prior/wline10_inplane.txt`).
  - Consequence (mod p; heuristic, because one fixed line stands in for a generic one): **E ∩ {h0 = 3} is a finite set
    of points**, where E is the set of parameters with a stage-10 jet. A curve in the plane would meet that line.
  - So deciding the plane means excluding finitely many points, which may be defined over extension fields.
- **Planes by F4: walled.** M51 and M60 tried DRL and weighted orders, stages 10-12, charts, rescalings and the parity
  quotient. Every run stopped at 3 GB at weighted degree 14-19 with 14k-42k pairs. The cost is the second parameter
  (coefficient growth), not the order (K63, K70). Round-7 symbolic runs: no answer in 22-24 h at 380 GB. Split charts on
  the cluster: the generic charts of (ii-a) and (AX0)(i) gave no answer at 84000 s (K18).
- **Stage-9 criteria (I5): walled at "explicit".** M40's (R_A) fails at (1, 3, 39) mod 53. Its failure set was never
  made explicit (det M: degree 32-34 and 5e4 terms at a slice). Norms over the 536-sheeted stage-9 cover have t-degree
  about 6000 on the cheapest line (`swarm/M60/PRIOR_ART.md`).
- **Structure (U1).** 7 of the 14 stage-10 polynomials lie in I_9 at random points (3 of them exactly: core[14] =
  (2h0 - g0) core[2], ...). The other 7 have rank 5 modulo I_9 (`swarm/M51/REVIEW.md` items 4-5; `rounds/R9/IDEAS.md`
  U1, U3). An explanation lane on U1 runs in parallel (M63, Fable); read `swarm/M63/NOTES.md` now and then.
- **This brief's measurement (I4 as fixed-support certificates; `PRIOR_ART.md`, `prior/`).**
  - Method: the support is learned by one Singular `lift` at a random point; then D(t) = sum C_i F_i is solved over
    F_p(t) on the in-plane generic line (`swarm/M53/cert_line.py`).
  - Size: 6585 cofactor unknowns; square pivot system n = 4577 (entries of t-degree <= 22).
  - **deg D = 3805** (order degasc) and **3751** (degasc_rev), mod 2^31 - 1, Pade certain. Irreducible factors go up to
    degree 2519 and 3026.
  - **gcd of the two D has degree 21.** Its factors are the guards s0 = 0 (positive control: symmetric jets exist
    there) and g0 = 0, and the crossings with the planes **g0 = 2h0** and **4h0 + g0 = 0**. Everything else depends on
    the column order.
    - g0 = 2h0 is a degree-drop plane of the stage-9 cover (M31). It is not caused by core[14] = (2h0 - g0) core[2]:
      dropping core[14] keeps the root.
    - 4h0 + g0 = 0 is unexplained.
  - Both special lines of the plane, (3, 6, t) and (3, -12, t), are `[1]` at 65521 and 65519 at stage 10 (5-6 s each).
  - Cost: about 200 s for the n x n inverse and 0.032 s per series coefficient, under 2 GB per line.
  - So the plane is decided once the common zeros of three certificate curves D_k(g0, s0) (total degree about 3800
    each) are excluded off those lines. The obstacle is size alone: about 3800 vertical lines of about 7 min, i.e.
    about 450 core-hours per order per prime, then resultants of degree about 1.4e7.
  - **Not walled, but cluster-sized.** The target is a formulation with smaller n and d.
  - One variant was measured: dropping core[13], core[14] and core[18], which lie in I_9 exactly. It gave the same n
    and d = 3940, so no gain (`prior/variant_drop131418.txt`).

## Deliverable (one of, in this order of value)

- **(D1)** One plane of (i) decided mod two primes (the plane h0 = 3 unless you find a better one): locally, or by ONE
  cluster request whose cost is calibrated by local measurements.
- **(D2)** A reduction of (i) to statements in at most two parameters plus exact lemmas (written proofs in
  `theorem.md`).
- **(D3)** A measured, scoped negative result. Example: "certificates of fixed x-support have curve degree >= X and
  cost >= Y in every formulation tried (list)", with the cluster request written and costed but not submitted.
In every case `result.md` has the section **"What this says about the structure"** (graded, usually heuristic): which
factors of D are intrinsic and why, and what makes a plane expensive while a line is cheap.

## Steps, most informative first

1. **Think (as long as needed, before any long run; write the ideas into `NOTES.md` as you go).**
   - Why does the in-plane line need 30 s of F4 while its fixed-x-support certificate has a denominator of degree
     3805, of which only 21 degrees are intrinsic?
   - What are g0 = 2h0 and 4h0 + g0 = 0 for the certificate (escape to infinity?)? Look at M46's boundary families,
     the stage-9 cover's degree drops (M31) and the cofactor structure.
   - Can the order-dependent part be avoided rather than intersected away? For example: a pivot choice that is
     canonical, or a combination of certificates, or a denominator ideal computed directly.
   - Candidates for a smaller certificate (smaller n, lower d), each judged by the same line measurement:
     - stage 11: M60's 52-polynomial core, which Theorem 1 accepts; more equations at a point can mean a smaller
       support;
     - lower parameter degrees: M51's LP monomial rescaling (degree 27 -> 21), the chart s0 = 1 (34 -> 27), the K55
       parity quotient;
     - a support from a lift in another ordering, or from a subset of the polynomials (the lift uses only core[7..15],
       core[17], core[18]);
     - the certificate taken in the stage-9 algebra (I2, U1), with only the five independent stage-10 functions;
     - I1 (differentiate along the symmetry line), if it yields fewer or lower-degree polynomials;
     - a certificate with one plane parameter in the support and the other in the field (I4 literally). M57 found
       this worse for (ii-a): a denominator of degree about 3e4 against 161;
     - your own ideas.
   - Write the ranked list into `NOTES.md` before measuring.
2. **Measure (runs of 5-10 min each, one at a time).** Use the same line (3, -7 + 2t, 2 + 11t) for comparability. Per
   variant: `prior/mkline63.py` (or your own writer), then `swarm/M53/cert_line.py support` (5 s), `struct --order
   degasc` (1-2 min), `series --primes 0:1 --N <2 d_est + 50>`, and `prior/padedeg.py` give n, d and the factor degrees.
   Keep a table in `NOTES.md`; the baseline row is degasc: n = 4577, d = 3805. For the best variant, measure d on the
   two coordinate lines of the plane, (3, t, 2) and (3, -7, t): they fix the grid (vertical lines = deg_g0 + 10; series
   length = 2 deg_s0 + 12). Measure the gcd over two or three column orders (`prior/gcdD.py`) for every variant you
   keep: the intrinsic part must stay small.
3. **Decide the route for the plane.** Cost per order and prime = (number of vertical lines) x (one n x n inverse + one
   series), plus the resultants. At most about 20 core-hours: run it locally by adapting `swarm/M57/biv_cert.py` (the
   bivariate engine of K67: series on vertical lines, Pade, interpolation, spare lines) to CORE10 on h0 = 3. More than
   that: write ONE cluster request (array job over vertical lines, tasks of minutes, restart-safe) with the measured
   per-line time and memory, the number of lines, and what each outcome means.
4. **Close the plane.** Compute two or three certificates whose D are pairwise coprime on a test line. E ∩ plane lies in
   their common zeros: finitely many points, or a shared curve. Get the u-coordinates from resultants mod p and gcds.
   Check every common point by a slice (two writers; over F_(p^k) if it is not F_p-rational: add its minimal
   polynomial as an equation). A shared curve that is a line is a K70 line run (seconds); otherwise handle it as in
   K67 (M59's shared curve).

## What we learn

- **If it works:** the first plane of (i). It shows that the plane's difficulty is a finite set of special points that
  certificates can isolate. All of (i) then needs one more step: a certificate over F_p(h0) for the family of planes,
  giving finitely many special planes, or trivariate certificates of cost about d^3. Exactness over Q follows K67.
- **If it fails:** a scoped negative that closes I4 in its fixed-support form. It records the degrees, the intrinsic
  factors, and the cost law in n and d. It tells the next lane which quantity a structural reduction must lower: n
  (support), d (curve degree) or the number of parameters.

## Required reading

- `PRIOR_ART.md` (this directory) and `prior/` (scripts, logs).
- Knowledge: `knowledge/INDEX.md` (all tool pitfalls); entries K63, K70, K18, K65, K67, K64, K20, K7, K19, K42, K59,
  K55, K57 in full (`knowledge/mathematics.md`, `methods.md`); `knowledge/attempts.md`, section "(AX)(i) for all (h0,
  g0, s0)".
- Facts: `swarm/sw facts show 73f54d5f`, `fc3ae9bc`, `1de2d8ff`, `0ffe66e9`, `344bb284`.
- Files:
  - `swarm/M60/result.md` and `REVIEW.md` (items 2, 5, 7, Open ends);
  - `swarm/M51/result.md` and `REVIEW.md` (items 4, 5, 8);
  - `swarm/M53/cert_line.py` (docstring; support, struct, series);
  - `swarm/M57/biv_cert.py` (docstring), `swarm/M57/PRIOR_ART.md` (costs and pitfalls of the bivariate engine) and
    `result.md`;
  - `swarm/M46/m46lib.py` (`load_core`);
  - `rounds/R9/IDEAS.md` I1, I2, I4, I5, I11, U1-U3;
  - `rounds/R8/panel/answer_astra.md` Sec. 3-4.
- As it goes: `swarm/M61/NOTES.md`. Lane M61 measures I11 and I12 (function-field reconstruction and weighted F4) on
  (ii-a)'s two-parameter chart AN; its degrees and costs bear directly on step 3. Also the U1 explanation lane's
  `swarm/M63/NOTES.md`.
- Only if you pursue I5: `swarm/M40/result.md` Sec. 4-5 and `REVIEW.md`.

## Standards and controls

- Evidence words as in `rules/COMMON.md`. Every mod-p statement is a CLAIM and needs two primes. Use 65521 and 65519
  for msolve. For certificates, use 2^31 - 1 (cert_line's first prime) and a second 31-bit prime.
- **Certificates.**
  - Pade must be certain (deg num + deg den + margin <= N), and two random combinations must agree.
  - Check the identity D = sum C_i F_i at random parameter points with ALL rows, not only the pivot rows: the
    non-pivot rows hold only if the generic rank equals n.
  - D must vanish at s0 = 0 (symmetric jets exist there; positive control, met on the measured line).
  - For a plane, the interpolated coefficients above the degree seen must vanish (spare lines, as in M57).
- **Special points.** Check each by a slice run through `qslib.msolve` (lint every input; K39), with a second writer or
  core (M50's e50 core, or M60's core) for at least one point (K57).
- **F4 runs.** A planted point for any new formulation; K64 controls where feasible. Record F4 degree and pairs.
- Scope words: "not decided in these coordinates within X", never "undecidable". Report negatives plainly.

## Limits and stop

- 3 GB per run (`swarm/sw run`); `SW_MEM_GB` up to 6 only for one run at a time, recorded in `NOTES.md` first (other
  lanes share the workstation). One heavy process at a time.
- Large intermediate files (line systems of about 1 MB, series files of about 30 MB) go into `swarm/X38/work/`. Put a
  `.gitignore` containing `*` in that directory: these files are regenerated by the commands in `PRIOR_ART.md` and are
  not evidence. Evidence (logs, the D polynomials as text, under 2 MB) goes into `swarm/X38/runs/` as `.txt`.
- Do not rerun direct F4 on planes of CORE10 or of the stage-11 core in DRL or in the known weighted orders (K63,
  K70). Do not request a cluster run of the full system or an F4 plane calibration (K63, K18).
- At most ONE cluster request (`rules/LANE.md`, Cluster requests): the certificate pipeline (or your better
  formulation) on one plane, with a local calibration. Register it only after step 2's measurements are in `NOTES.md`.
  The orchestrator decides on submission.
- h0 = 0 (the guard locus of CORE10) is a separate statement: out of scope unless your formulation covers it at no
  extra cost.
- Stop when one deliverable (D1)-(D3) is reached, when every variant on your ranked list is measured and none lowers
  the cost below the cluster budget you can justify, or when your usage ends. Hand back with `NOTES.md` current and
  `result.md` written (`rules/LANE.md`, End).
