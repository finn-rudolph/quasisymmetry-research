Last updated 2026-11-19 06:22 by M50 (Claude Opus 5.5)

# M50 result: a second engine for hypothesis (c) (CORE10) of generic validity of (AX)(i)

Brief: `MISSION.md`, which implements the open ends of `swarm/M49/REVIEW.md` and K57. Time used: about 1 h of the 2 h box.

## Answer: agreement

The independent engine finds no difference from qexp or CORE10 in any test. Every comparison was checked by injected
faults, and each fault was detected.

| # | Statement | Evidence | Files |
|---|---|---|---|
| 1 | `e50.py` is an independently written exporter of the raw stage-<=10 conditions of (AX)(i) (details below). Its stage counts are 1, 2, 8, 8, 18, 18 = 55, as in qexp. | tool | `e50.py` |
| 2 | The coordinate map of the M31 model is M25's dictionary (Lemma 3). On l, the Cartesian field gives u = grad F x grad G / W. It satisfies u.B = 1, u_y B_z - u_z B_y = a(X), F'/(2F) = k(X) and W/(2 k b^6) = g(X) of (E0), to X^7, identically in all jets. | exact (over Q, at p0 and at (7/3, 11/5, -13/6)) | `linecheck_q.py`, `runs/linecheck_q.txt` |
| 3 | The raw ideals of e50 and qexp agree. The test points are p0 and 3 random rational points, mod 2147483629; the point (7/3, 11/5, -13/6) was also tested mod 2147483587. I_9(e50) = I_9(qexp). The 18 stage-10 rows of each span the same 9-dimensional space modulo I_9. | CLAIM (mod p, 4 sample points) | `cmp2.py`, `step2_all.sh`, `runs/step2.txt` |
| 4 | e50's conditions on the lines p0 + t(2,3,5) and p0 + t(-6,2,9) are computed over Q[t]. They agree with qexp at 2 random points of each line, by the test of row 3. | CLAIM (mod p, 2 points per line) | `e50line.py`, `cmp_linepts.py`, `runs/cmp_linepts_p0_*.txt` |
| 5 | **(c) on both lines.** Singular eliminates the 18 unknowns from e50's conditions over Q(t), in CORE10's order (own script). (i) Every pivot row is linear in its unknown, with coefficient constant * h0^a g0^b s0^c (factor test in Q(t)). (ii) 16 of the 18 monomials are those of `core10.log`; a6v and nr6 differ only by a power of g0. (iii) s6v is absent from the result, and no eliminated unknown is left. (iv) 19 polynomials remain. | exact (two lines) | `elim_line.py`, `runs/elim_p0_235.txt.core.log`, `runs/elim_p0_m629.txt.core.log` |
| 6 | **The core equals CORE10 on both lines**, in the following sense, at 3 random t mod P. (i) The stage-<=9 parts (7 e50 polys, 5 CORE10 polys) have the same reduced standard basis, vdim 536. (ii) The stage-10 parts span the same 5-dimensional space modulo that ideal. The polynomials themselves are not proportional: 2 of the 19 e50 polys are proportional to CORE10 polys. | CLAIM (mod p, 3 points per line) | `cmp_core.py`, `runs/cmp_core_p0_235.txt`, `runs/cmp_core_p0_m629.txt`, `runs/cmp_core_negctl.txt` |
| 7 | A patch proposal adds a hash check of the CORE10 cache to `swarm/M46/m46lib.py` `load_core` (see Step 4). | tested on a copy | `m46lib_hash.patch` |

SYMBOLIC VERSION: see the last section (running at the time of writing).

## Step 1: the exporter (`e50.py`)

- **Sources.** It was written from the definitions in M25 `theorem.md` (Lemma 1, Sec. 2.1, Lemma 3), M27 `theorem.md`
  (Sec. 1 and Sec. 3, Remark 3) and the convention list in qexp's docstring. No code from qexp, qslib.engines, M31,
  M42, M43 or M49 is imported or copied. Only python-flint's polynomial arithmetic is shared with qexp.
- **chi.** chi = Re sum_{m odd} sum_j a_{m,j} |w|^{2j} c_m^{(2j)}(x) w^m is built as a polynomial in (x, y, z) of total
  degree <= 10.
  - c_1 = (1 - i a)/m and c_3 = gamma_3 c_1^2 / conj(c_1) come from the adapted series a, m, s, through (E0) and the
    gamma_3 formula.
  - c_5, c_7, c_9 are free power series (24 real c-jets).
- **Fields.** B, F, G, H, T = det(grad F, grad G, grad H), W and D = grad W . (grad F x grad G) are truncated Cartesian
  Taylor series.
- **Raw rows.** Stage w gives the coefficients of T and D of degree w - 4: 4, 4, 12, 12, 24, 24 rows for w = 5..10.
  sigma-even coefficients and the degree-0 coefficient are checked to vanish.
- **c-jet elimination** (own code). The top c-jets of stage w enter linearly, with a coefficient matrix that depends
  on the parameters only (checked). They are solved by Gauss-Jordan and substituted into the later stages.
  - On a line or symbolically, the elimination is fraction-free (`e50line.py`). The block determinants are constant
    * g0^e, with e = 2, 0, 1, 4, 8, 14 for stages 5..10.
  - Consistency check: the jets a8, a9, nr8, nr9, ni8, ni9, s7 cancel from all conditions. A doubled Re c_3 at X^7
    breaks this cancellation.
- **Cost.** 1.3 s at a point mod p; 60 s and 0.2 GB on a line over Q[t].

## Step 2: raw ideals at points (`cmp2.py`)

- **Method.** Singular std of the intermediate ideals I_7 and I_8 (positive-dimensional, 11-15 variables) does not
  finish in minutes (`runs/diag.out`). The comparison therefore uses the triangular structure at the point, with
  `e50.tri_elim` and constant pivots.
  - sigma_Q: eliminate the 14 stage-9 unknowns in CORE10's order, using pivot rows from qexp's rows of stage <= 9. Then
    I_9(Q) = (v - phi_v) + (C9_Q).
  - sigma_M: the same from e50's rows.
- **Tests (all passed at all 5 point/prime pairs).**
  - Each side's rows of stage <= 9 reduce to 0 modulo the other side's std of C9.
  - std(C9_Q) = std(C9_M) as reduced bases.
  - The stage-10 rows of both sides, put through sigma_Q and reduced modulo std(C9_Q), have ranks 9, 9 and joint 9.
    This normal form is canonical modulo I_9.
- **Faults (`runs/step2.txt`).**
  - Re c_3 doubled at X^7: the higher jets no longer cancel (a8v, nr8, nr9, ni8 survive). DISAGREE.
  - Re c_3 doubled at X^4: rows of stage <= 9 fall outside the other ideal, and the stage-10 ranks are 9/18/25. DISAGREE.
- At stage 10, ideal equality alone says nothing, because I_10 = [1] at generic p. The test "same span modulo I_9" is
  the finer statement. By induction it also gives I_10(e50) = I_10(qexp).

## Step 3: elimination on lines (`elim_line.py`, `cmp_core.py`)

- **Singular script, written here.**
  - t is a parameter, so the coefficients lie in Q(t). For each unknown in CORE10's order, take the rows of stage
    <= pass (9 or 10) that are linear in it with a coefficient free of the ring variables.
  - Prefer a coefficient that is constant * h0^a g0^b s0^c (exact divisibility test in Q(t)), then the lowest t-degree,
    then the lowest stage, then the fewest terms.
  - Substitute v = -rest/cf exactly, then apply cleardenom. That removes common factors in Q[t]; the guards are among
    them.
- **Pivots, identical on both lines** (exponents of h0, g0, s0; in brackets where core10.log differs):

  | | a6v | ni6 | nr6 | a5v | ni5 | nr5 | a4v | ni4 | nr4 | s4v | a3v | ni3 | s3v | a2v | a7v | ni7 | nr7 | s5v |
  |---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
  | h0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 3 | 0 | 1 | 3 | 0 | 6 | 6 | 7 | 7 |
  | g0 | 2 (1) | 3 | 3 (1) | 1 | 2 | 1 | 1 | 2 | 1 | 4 | 1 | 0 | 3 | 0 | 3 | 4 | 3 | 3 |
  | s0 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | 1 | 1 | 6 | 5 | 5 | 4 |

  The g0 powers differ only for a6v and nr6. The reason is that e50's rows carry other powers of g0 from the c-jet
  elimination than qexp's rows do.
- **Run.** 57-59 s per line, under 0.1 GB.
- **Core comparison.** 19 polynomials remain: 7 of stage <= 9 and 12 of stage 10. CORE10 has 5 + 14. The two cores are
  not proportional polynomial by polynomial: my rows differ from qexp's by elements of I_{w-1} and by g0 factors.
  - The comparison is therefore made at the ideal level, at random t mod P.
  - Stage <= 9 ideals: equal, with vdim 536 (the degree of X9 reported by M43).
  - Stage-10 parts modulo the stage-9 ideal: ranks 5, 5, joint 5. The count fits: 9 stage-10 directions minus the 4
    unknowns eliminated in pass 10.
- **Faults (`runs/cmp_core_negctl.txt`).** s1v^2 was added to one e50 core polynomial.
  - Added to a stage-10 polynomial: ranks 5/6/6, DIFFERENT.
  - Added to a stage-9 polynomial: the stage-9 ideal becomes [1], DIFFERENT.

## Step 4: hash check of the CORE10 cache (patch proposal, not applied)

- **The patch.** `m46lib_hash.patch` (unified diff against `swarm/M46/m46lib.py`):
  - It pins the sha256 of `rounds/R8/cluster_out/M43_CORE10/coresym_L10.json.gz`,
    `6760dd27f98399b3f26b4f9214f85a58dd462213735fbdfc1db3661bd7461063`. The decompressed file has
    `7be50fec...9006f`.
  - It refuses a cluster file with a different hash.
  - It stores the hash in the cache (`'_src_sha256'`) and rebuilds a cache that lacks the hash or has a different one.
- **Test on a scratch copy.**
  - Build: 8 s. Cache hit: 0.2 s.
  - A stale tag forces a rebuild.
  - The content is identical to M46's present cache (sha256 f1b3a245...4961, as in the M49 referee's report).
- **Apply with** `patch -p0 < swarm/M50/m46lib_hash.patch` from the repository root. The orchestrator or M46 has to
  do this.

## What this does and does not establish

- **For (c).** A second, independently written engine agrees with CORE10:
  - exactly in the pivot structure on two lines through p0;
  - mod p on the raw ideals at 4 points and at 2 points per line;
  - mod p on the core at 3 points per line.

  This meets the Standards minimum for a decisive claim, "a second, independently written engine (at least on one
  slice or sample)". Symbolically, for all (h0, g0, s0), (c) still rests on CORE10 alone, unless the symbolic run
  below completes.
- **Common mode that remains.**
  - Both engines implement the same documented model: T = 0, D = 0 of M25 Lemma 1, the expansion of chi, and the
    adapted coordinates.
  - Row 2 verifies the coordinate map from the primary definitions (u, W, F of the Cartesian field). The choice of
    (T, D) as the system is M25's Lemma 1.
  - python-flint's mpoly arithmetic is used by both exporters. Singular does every elimination and comparison here.
- **Not shown.** Literal equality of the 19 polynomials with CORE10's. They differ, and only the ideal-level equality
  above holds. The exceptional set Z also stays non-explicit.

## Open ends

- **The symbolic second engine** (below). If it does not finish locally, a cluster job is cheap. The steps:
  1. `python swarm/M50/e50line.py sym` (minutes, < 3 GB);
  2. `python swarm/M50/elim_line.py swarm/M50/runs/line_sym.sing swarm/M50/runs/elim_sym.txt sym` (Singular over
     Q(h0, g0, s0));
  3. `python swarm/M50/cmp_core_sym.py swarm/M50/runs/elim_sym.txt.core`.
- **KNOWLEDGE candidates.**
  - K31 addition (Singular pitfalls, tested here):
    - `continue` inside a `for` loop skips the increment, so the loop never ends.
    - `division` by a non-monomial such as 1 + 2t is quadratic in the size of the dividend. Use a parameter ring
      (0,t) and cleardenom instead.
    - Output to a file is block-buffered. Log with `write(":a file", ...)`.
    - std of the positive-dimensional intermediate ideals I_7, I_8 of (AX)(i) does not finish in minutes. Use the
      triangular structure and the std of the 5-variable core.
  - K57 follow-up: the second engine for (c) exists on lines (this file).
- **No cluster requests are pending.**
