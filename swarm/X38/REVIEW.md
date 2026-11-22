Last updated 2026-11-21 20:37 by the referee of X38 (Claude Opus 5.5)

# X38 review (round 9): the plane h0 = 3 of (AX)(i) at nominal stage 11, mod two 31-bit primes

**What I read:** `MISSION.md`, `PRIOR_ART.md`, `result.md`, `NOTES.md`, `theorem.md`, `closure_theory.md`,
`residual_theory.md`, `conic_closure.md`, `quadric_records.md`, `cluster/README.md`, `cluster/plane_campaign.sh`;
the scripts `probe.py` (convert, degree, verify, prune), `plane_samples.py`, `campaign.py`, `closure.py` (resultant,
load, strip, close), `residual_analysis.py`, `conic10.py`, `conic_final.py`, `conic_point_crosscheck.py` (source
part), `prior/padedeg.py`, `prior/wline10.py`; the logs in `runs/` that the claims cite; `rounds/R9/JOBS.md` (rows of
X38/plane_closure) and `rounds/R9/cluster_out/X38_plane_closure/`; `swarm/M60/MISSION.md`, `REVIEW.md`; `swarm/M46/
theorem.md` Sec. 3; `swarm/M64/REVIEW.md` verdict 5; facts 73f54d5f, 1de2d8ff, 0ffe66e9, fc3ae9bc, 7ec0b7a5, cf2727dc,
1ca0e753, 80cae07b, 383be15b; K60, K63, K64, K65, K67, K70, K57 and the tool pitfalls.

**How I ran things:** workstation cores 8-11, one thread per process, `ulimit -v` <= 3 GB; peak 1.33 GB per process,
at most two heavy processes at once (about 2.2 GB). My scripts and their outputs are in `review/` (`ref_runs.txt` is the
log of everything below, with times); scratch copies and large files stayed outside the repository. The copied cluster
files `work/cluster_copy/` pass `sha256sum -c sha256.txt`.

## Verdicts

1. **Line certificates at stage 11 (claim 1, measurements).** On the comparison line (3, -7 + 2t, 2 + 11t), M60's
   stage-11 core (52 rows, guard row 3 g s tt - 1) with the support of one Singular lift in wp(2,1,3,2,5,1): 1206
   cofactor columns, square pivot system 1000, 844 active columns (842 for degasc_rev); denominators of degree 1583
   (degasc) and 1591 (degasc_rev) at 2147483647 and 2147483629, 1589 (degasc_r7); the full untruncated identity holds
   on all 902 rows. **CLAIM (mod p, one pipeline), reproduced.** X38's `probe.py verify` on the P1 degasc line passes
   (902 rows, 0 bad); with `--fault` (+1 on one numerator) it fails with 64 bad rows. I computed degasc_r7 at P2 myself
   (68 s; 1589, identity PASS; `review/D_line_p2_degasc_r7.txt`). Against the brief's CORE10 measurement (6585 columns,
   n = 4577, d >= 3805, see 3) this is the gain that made the campaign affordable. Other rows of the NOTES table
   (13 lift weights, CORE10 weighted 2888 / 3376) are accepted as measured, not rerun.
2. **`theorem.md` Lemmas 1-5. ACCEPTED.** Lemma 1 (M46's C2: the projection forgetting N3 has degree two exactly on
   g = -4h): identity (1) and the even forms at g = -4h re-derived with sympy from M46's formulas
   (`review/ref_lemmas12.py`); the birationality argument read. Lemma 2 (C4's cone representative meets C1 at g = 2h):
   re-derived. Lemma 3 (guarded diagonal rescaling of rows and unknowns with fixed supports and pivots: A' = Rdiag A
   Cdiag, Rdiag e0 = e0, so every non-guard denominator valuation and the pivot profile are unchanged): read, correct.
   Lemma 4 (support ideal J_S; fibre consistency is not enough at a rank drop; the 2 x 2 example gives J_S = (t)):
   read, correct. Lemma 5 (an affine line can miss a curve; line gcds miss common curves): correct. As the lane says,
   the coincidence of g = -4h and g = 2h with certificate poles is not a causal explanation (heuristic).
3. **The prior check's Pade tool. Finding ACCEPTED.** `prior/padedeg.py` line 20 re-creates `random.Random(seed)` for
   every entry, so the weight vector is constant: the "two random combinations" are one projection up to a scalar,
   and their agreement checked nothing. A Pade denominator of one projection divides the common denominator, so the
   brief's 3805 / 3751 are lower bounds for that support. X38's `probe.degree` draws two independent vectors (read).
4. **From line certificates to a plane certificate (`closure_theory.md` Sec. 1) and its implementation. Lemma
   ACCEPTED; implementation accepted in outline.** The proof is right: R = A N - D e0 has g-degree <= L - 1 + a and
   vanishes at the L training and a validation values. So a sampled full-line identity on L + a vertical lines plus an
   entry-degree bound a IS a bivariate polynomial identity, provided (i) each line identity is complete (all rows,
   exact products), (ii) N and D are interpolated with the same scalar per line and compared with the validation
   samples coefficientwise, (iii) a bounds the g-degree of every matrix entry. The code does this: `probe.verify` (all
   rows, untruncated; fault-injected), `campaign.reduce` (L = deg_g H + 1, numerator validation by `np.array_equal`
   on all 844 x width coefficients, scale H(x)/D_x(2) as in `assemble`, Taylor centres aligned), `plane_samples.
   assemble` (interpolation through all nodes; coefficients above L - 1 must vanish, which is the D validation). The
   bound a = 20 is the largest g-exponent of the used rows; I checked that all 52 rows of both cores have g-degree
   <= 20 (s-degree <= 20, total <= 34), the guard row degree 1. Lines: 1399 + 20 = 1419 (degasc), 1406 + 20 = 1426
   (degasc_rev, degasc_r7) per prime.
5. **Six bivariate identities D_k(g, s) = sum N_i F_i on h0 = 3 (three orders, both primes). CLAIM (cluster, one
   pipeline), cross-checked.** The six manifests (`runs/cluster_identity_*.txt`, identical to the copied
   `global_identity.txt`) say GLOBAL_POLYNOMIAL_IDENTITY_PASS with one core hash per prime, equal to the cores the
   lane generated locally (`work/core11*.pkl`); their D hashes are the merge logs' inputs. That the curves are what
   the generator writes: each of the six D.npz, restricted to the comparison line, is proportional to the line
   denominator computed by `probe.py` (five computed locally by X38 before the campaign, P2 degasc_r7 by me); exact,
   since 2543-2553 evaluation points exceed both degrees (`review/ref_curves_on_lines.py`, 249 s). Degasc at P1 also
   agrees on the lines s = 2 and g = -7 and on a fresh vertical line g = 987654321 that is not a node (47.5 s,
   1.31 GB; identity PASS; `review/ref_line_vs_plane.py`).
6. **Resultant and fibre lemmas (`closure_theory.md` Sec. 2-3; `residual_theory.md` Lemmas 1-2, Sec. 4).
   ACCEPTED.** Read; Lemma 1 re-derived: over the DVR k[g]_(q) the reduced Sylvester matrix has nullity <= v_q(Res),
   and without formal degree drops its kernel dimension is deg gcd; so the triple fibre gcd has degree <=
   v_q(gcd(R0, R1)). `closure.resultant` (bound + 1 nodes, nodes with a leading-coefficient drop skipped, 20 extra
   checks) is correct.
7. **Residual classification (claim 2): off g (g - 6)(g + 12) = 0 the stripped curves A, B, C meet exactly in
   (-48, 0) and in the 2317 points Qoff(g) = 0, 48 g s = (g - 24)(g + 42), at both primes. CLAIM (two primes),
   re-derived with independent code.** `review/ref_residual.py` uses none of X38's code: stripping s^9 g^5|6 (g-6)^2
   (g+12) as recorded; F = 48 g s - (g-24)(g+42) divides A and C (substitution and an mpoly remainder), not B;
   R0 = Res_s(A, B) and R1 = Res_s(A, C + 2B) from the cluster equal my formal resultants at three random g0 per
   prime; gcd(R0, R1) of degree 120458 with multiplicities 118026, 113, 1 at g = 0, 6, -12; Qres = (g + 48) Qoff
   squarefree of degree 2318, equal to the lane's committed residual, with the lane's factor degrees (1, 1, 3, 7, 657,
   1649 at P1; 18 factors up to 830 at P2); the s-leading coefficients of A, B, C prime to Qres and deg_s C < deg_s B;
   g^1087 B(g, N/g) = c g^332 (g - 6) Qoff; Qoff prime to g N; A, B, C vanish at (-48, 0). 117 s and 0.63 GB per
   prime; +1 on one coefficient of B is rejected. The resultants were computed once (cluster, 2 h each); a wrong
   polynomial of degree 2.2e6 passes three random points with probability below 1e-8.
8. **(AX)(i) at stage 10 on the lines (3, 6, t) and (3, -12, t). CLAIM (two primes, two writers, two exporters).**
   The lane cites the brief writer's `prior/wline10.py` (qslib, CORE10, `-l 44`): `[1]` in 5-6 s at both primes. Mine
   (`review/ref_points.py`: own writer, msolve called directly with `-l 2`), CORE10 and M50's e50 core, both primes:
   `[1]` in 11-17 s (8 runs). Writer control: the stage-9 rows alone at a point give vdim 536 with both cores.
9. **The conic run (claim 3): M60's stage-11 core on 48 g s = (g - 24)(g + 42), g = t, guard t (t - 24)(t + 42),
   Kummer weights (4, 2, 6, 4, 10): `[1]` at both primes. CLAIM (two primes, one exporter), reproduced.** Input: the
   committed `runs/conic11_heavy_P.ms.gz` have the logged hashes; the lane's generator rewrites them byte for byte, and
   my own substitution (flint; no `conic10`, no qslib) equals them polynomial by polynomial, guard row included
   (`review/ref_conic_input.py`, 29 s, 1.3 GB per prime). Rerun at P1 with msolve called directly and the lane's options
   (`-t 1 -g 2 -m 300 -l 44`): `[1]`, output byte-identical to the lane's (sha256 dbd3e658...), 903 s CPU, 15 min 15 s
   (suspend excluded), 0.86 GB. A `[1]` from `-l 44` is sound: every row msolve forms is an ideal element (K60; M60
   REVIEW verdict 1); both primes are below msolve's bound 2^31 and its smoke test reads the characteristic back; the
   planted controls give identical full bases with `-l 2` and `-l 44`. No K64 control exists at these weights (as for
   M60). Missing for more: a second engine on the whole conic.
10. **The closure argument (`conic_closure.md`, `result.md` case table). ACCEPTED (logic).** The map t -> (t, N(t)/t)
    identifies the conic on g s != 0 with t (t - 24)(t + 42) != 0; rows are multiplied by powers of t only; the
    Kummer extension is free (M60 REVIEW verdict 1); the certificate's inverse rho = (3 g s)^-1 equals 16 t z on the
    conic; all of it holds over the algebraic closure. Case table (K33), every (g, s) with g s != 0 on h0 = 3:
    - g = 6 or -12: item 8 (a stage-11 jet truncates to a stage-10 jet; M60 REVIEW verdict 2);
    - else, some raw D_k(g, s) != 0: item 5 puts the nonzero constant D_k(g, s) into the ideal of the point
      (the 52 rows and 3 g s tt - 1);
    - else all raw D_k vanish; their removed factors s^9 g^a (g-6)^2 (g+12) do not, so A = B = C = 0; by item 7 the
      point is (-48, 0) (s = 0, excluded) or a conic point over a root of Qoff, hence t = g != 0, 24, -42: item 9.
    Nothing is left out. The equivalence of the core with the stage-11 conditions on h g s != 0 rests on its monomial
    pivots (asserted by `probe.convert` and `conic_final.read_source`; M60 REVIEW verdict 3).
11. **D1: no invariant nominal-stage-11 jet with h0 = 3, g0 s0 != 0 over the algebraic closure of F_p, p =
    2147483647 and 2147483629. CLAIM (two primes; the argument ACCEPTED, items 4, 6, 10; the computations reproduced in
    part, items 5, 7, 9; one exporter chain, qexp -> M60's core60).** It is a stage-11 statement. It does not decide
    (AX)(i) at stage 10 on the plane, and fact 73f54d5f is stated at stage 10. It serves Theorem 1 through the reading
    in `swarm/M60/MISSION.md` (the orchestrator's check: M27 Theorem A applies (AX) to the jet of an analytic field, so
    any finite stage serves); the graph has no refereed fact for that reading (80cae07b assumes (AX) at stage 10).
    Missing for "exact": certificates over Q or an exact closure (K67; here three curves of about 1e6 terms and 844
    numerator columns of the same size); for a second engine: the conic with e50 or CORE10.
12. **The "independent point identities". Independent writer and solver at one point per prime, same exporter.**
    `conic_point_crosscheck.py` reads the same pinned `core11*.pkl`, specialises it directly (no conic substitution,
    no qslib), lifts in Singular's wp order and checks the identity with Python integers (a fault is rejected). This
    checks the conic writer at two points, not the exporter and not the conic. My additions with independent exporters:
    e50 (M50's exporter and elimination) and CORE10 at stage 10, own writer, `-l 2`: `[1]` at the P1 hole (1266654004,
    748658343), the P2 sample g = 11, and three more conic points per prime (0.1 s each), consistent with item 9.
13. **Structure (claim 4). On h0 = 3: CLAIM (exact at two primes); the all-h extension: not established; the
    comparisons: accepted as reading.** F divides A and C and not B; B cuts F in 2317 points, so the three
    certificates fail together at 2317 points of F, not along F. "16 h g s = (g - 8h)(g + 14h)" is a cubic, and the
    homogeneous quadric 48 g s = (g - 8h)(g + 14h) has the same h0 = 3 slice: one plane cannot choose. The nine
    intersections in `quadric_records.md` are right (checked by hand); M64's syzygy is 12 D[0,3,0] = -(8h0 - g0)
    D[0,0,1] (M64 REVIEW verdict 5), as X38 writes. At the P1 hole the point lift uses the full 1206-column support
    (accepted as measured): the hole belongs to the three chosen square sections, not to the support. Whether F is
    intrinsic is open (ledger U13).
14. **Records of costs and non-answers. Accepted as measured.** CORE10 on the conic: no answer in 90 s at P1 (not a
    negative); the merge's fibre gate (residual degree <= 2000) stopped at 2318 although the conic shortcut needed
    5 s; costs in `cluster/README.md` and `result.md` match the logs I read.

## Errors and overstatements

1. `result.md` lines 48-51: "the cause of the clock discrepancy was not established". It is a workstation suspend from
   18:17:43 to 18:49:38 (31 min 59 s, `journalctl`), which matches 2696.41 - 782.45 s. The monotonic and CPU times are
   the run's times. (The workstation suspended again, 34 min, during my rerun; K31.)
2. `closure_theory.md` lines 76-90 ("1399 training plus 34 validation lines, 1433 in all"): the campaign used the
   sharper bound a = 20 (verified, item 4) and 1419 / 1426 lines. The 1433 count is a valid conservative variant, not
   what ran.
3. `result.md` line 60, "Independent actual-point checks": independent writer and solver, same exporter and the same
   core file (the paragraph says so). Read "independent-writer point checks".
4. The structural phrase "the three certificates fail together on the quadric 16 h g s = (g - 8h)(g + 14h)" (in the
   briefing of this review, not in `result.md`): only A and C vanish on F; B cuts it in 2317 points; the equation is a
   cubic and is not established off h0 = 3 (`quadric_records.md` says this correctly).
5. `PRIOR_ART.md` lines 64-66, 72 and `MISSION.md` line 61 (the brief writer's): "Pade certain ... the same for two
   random combinations": one projection (item 3); its degree bounds the denominator degree from below.

## Graph changes

- New [[7773d0ac|(AX)(i) on the lines (3, 6, t), (3, -12, t) (X38)]]: part of 73f54d5f, stage 10, open, CLAIM (verdict
  8); depends on CORE10, M60's weighted F4, msolve; checked by e50.
- New [[97c10cc1|(AX)(i) at stage 11 on the plane h0 = 3 (X38)]]: group (AX)(i), no `part_of` (a stage-11 statement
  is not a part of the stage-10 fact), open, CLAIM (verdict 11); depends on 7773d0ac, the two lemmas, the pipeline,
  qexp, M60's weighted F4, msolve, python-flint; checked by e50, Singular.
- New lemma [[72c2e645|Plane certificates from line certificates (X38)]]: proved, ACCEPTED (verdict 4).
- New lemma [[91e6b7a5|Fibre bound for three certificate curves (X38)]]: proved, ACCEPTED (verdict 6).
- New tool [[eb84e467|X38's plane-certificate pipeline]]: proved (exact | accepted in outline, verdict 4), depends on
  M53's certificate tools, python-flint, Singular.
- 73f54d5f "(AX)(i)": its first note rewritten (no plane at stage 10; the stage-11 plane 97c10cc1, not a part);
  `layout.toml`: the five ids placed. `swarm/sw facts check`: 0 errors, 0 warnings.

## Knowledge changes

- K67 rewritten (title, a new Lesson bullet, Scope, Evidence, index line): the mod-p plane closure from line
  certificates (deterministic gate, two resultants with a mixture, fibre bound, residual curve closed by weighted F4 at
  the same 31-bit primes), with X38's costs.
- K63 rewritten (Lesson's last sentence, Evidence, index line): one plane decided mod p at stage 11 by certificates,
  not by F4.
- K65 rewritten (two bullets, Evidence, index line): a Pade projection must use independent weights (item 3); guarded
  diagonal rescaling cannot lower certificate denominators, a different support can (theorem.md Lemma 3; item 1).
- K31 rewritten (one bullet, Evidence, index line): the workstation suspends; report CPU or monotonic time.
- `attempts.md`, (AX)(i): X38 line appended; "Not tried" and "Leads" rewritten (I4 tried, I25, U13).
- `review_log.md`: section "Review of X38 (21 Nov)".

## Ideas and unexplained observations (added to `rounds/R9/IDEAS.md`)

- I4 (generic fibre plus special lines): state set to "tried by X38: partly worked" with pointers.
- I25 (new): the same pipeline on further planes, at stage 10, or over F_p(h0).
- U13 (new): two column orders share the conic 48 g s = (g - 24)(g + 42) on h0 = 3.

## Open ends

- No pending cluster request (X38/plane_closure completed; addendum below). The six reduce logs (`red_*.out` on the
  cluster) are not in `rounds/R9/cluster_out/X38_plane_closure/`; their output, the manifests, is in
  `runs/cluster_identity_*.txt`. Copying the stripped logs would complete the record.
- Smallest next steps: (a) U13's test, minutes: on another plane (h0 = 1 or 5) compute degasc and degasc_r7 line
  certificates on one in-plane line and look for the common roots predicted by 16 h g s = (g - 8h)(g + 14h) and by
  48 g s = (g - 8h)(g + 14h); (b) a second engine on the conic: e50 or CORE10 at stage 10 on the parametrised conic
  with heavier Kummer weights, as was done at stage 11 (the 90 s CORE10 try was only a gate); (c) the orchestrator's
  decision below.
- For the orchestrator: whether to record in the graph a refereed version of "(AX) at any finite stage L serves
  Theorem 1" (M60 MISSION's reading of M27 Theorem A), so that stage-11 results such as 97c10cc1 become parts of a
  stage-11 (AX)(i); until then 97c10cc1 stands alone.

## Addendum 2026-11-21 20:37: cluster-result check of X38/plane_closure

- **Reading.** Rows of `rounds/R9/JOBS.md` (REQ 10:12; SUB/OUT 10:18-15:28) and the stripped logs
  `rounds/R9/cluster_out/X38_plane_closure/`: bootstrap at both primes (core, support, three pruned structures and
  plans; gates passed: g-degree 1398-1405, s-degree 1093-1096, sample 35.5-37.8 s); six recovery arrays and six
  reduces (GLOBAL_POLYNOMIAL_IDENTITY_PASS, manifests copied to `runs/cluster_identity_*.txt`); four resultants
  (degrees 2192826 and 2192834 at both primes, bound 2229066, 2 h, 1.9 GB each); two merges: exit 2 by design,
  "CLOSURE OPEN" because the residual degree 2318 exceeded the fibre gate 2000, not a found exception. JOBS reads them
  correctly.
- **Checks.** Inputs: the bootstrap's core hashes equal the locally generated cores; the copied D.npz match
  `sha256.txt` and the merge logs' INPUT lines, closure.npz matches `sha256.txt`; the curves are what the line
  generator writes (item 5); R0, R1 agree with independent formal resultants at random points (item 7). Answers:
  unit/identity read from the manifests (status, hashes, 1419 / 1426 distinct full-line checks against a residual
  bound of 1418 / 1425).
- **Grade.** The six identities and the two resultants: CLAIM (verdicts 5, 7). With the local residual analysis, the
  special lines and the conic run they give D1 (verdict 11, CLAIM). Facts changed: 97c10cc1, 7773d0ac, 72c2e645,
  91e6b7a5, eb84e467 (all new), 73f54d5f (note); attempts line as above.
