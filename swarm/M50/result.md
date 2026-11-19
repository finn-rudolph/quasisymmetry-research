Last updated 2026-11-19 06:28 by M50 (Claude Opus 5.5)

# M50 result: a second engine for hypothesis (c) (CORE10) of generic validity of (AX)(i)

Brief: `MISSION.md`, which implements the open ends of `swarm/M49/REVIEW.md` and K57. All four steps are done, and the
elimination was also run with (h0, g0, s0) symbolic. Time used: about 1 h of the 2 h box.

## Answer: agreement, also symbolically

The independently written engine agrees with qexp and CORE10 everywhere. No difference was found. Every comparison
was checked by injected faults, and each fault was detected.

| # | Statement | Evidence | Files |
|---|---|---|---|
| 1 | `e50.py` is an independently written exporter of the raw stage-<=10 conditions of (AX)(i) (Step 1). Its stage counts are 1, 2, 8, 8, 18, 18 = 55, as in qexp. It handles (h0, g0, s0) at a point (1.3 s), on a line (60 s) or symbolic (3 min, 0.45 GB). | tool | `e50.py`, `e50line.py` |
| 2 | The coordinate map of the M31 model is M25's dictionary (Lemma 3). On l, the Cartesian field gives u = grad F x grad G / W. It satisfies u.B = 1, u_y B_z - u_z B_y = a(X), F'/(2F) = k(X) and W/(2 k b^6) = g(X) of (E0), to X^7, identically in all jets. | exact (over Q, at p0 and at (7/3, 11/5, -13/6)) | `linecheck_q.py`, `runs/linecheck_q.txt` |
| 3 | The raw ideals agree. The test points are p0 and 3 random rational points, mod 2147483629; the point (7/3, 11/5, -13/6) was also tested mod 2147483587. I_9(e50) = I_9(qexp). The 18 stage-10 rows of each span the same 9-dimensional space modulo I_9. The same holds at 2 random points on each of the lines p0 + t(2,3,5) and p0 + t(-6,2,9). | CLAIM (mod p, sample points) | `cmp2.py`, `runs/step2.txt`, `cmp_linepts.py`, `runs/cmp_linepts_p0_*.txt` |
| 4 | Symbolically, 9 of e50's 55 rows are proportional over Q(h0, g0, s0) to qexp rows: all of stages 5 and 6, and 6 of the 8 rows of stage 7. Later rows differ by elements of I_{w-1}, because the c-jets are eliminated with other pivot rows. Both exporters' stage-7 row D[0,3,0] has the same parameter content 8h0 - g0. | exact | `cmp_raw_sym.py`, `runs/cmp_raw_sym.txt`, `content_sym.py`, `runs/content_sym.txt` |
| 5 | **(c), structural part, for all (h0, g0, s0)**: see the box below. | exact (Singular over Q(h0, g0, s0); not refereed) | `elim_line.py`, `runs/elim_sym_pivots.txt` |
| 6 | The same holds exactly on the two lines through p0. The pivot exponents are identical to the symbolic ones. | exact | `runs/elim_p0_235_pivots.txt`, `runs/elim_p0_m629_pivots.txt` |
| 7 | **The e50 core equals CORE10 at the ideal level.** At 3 random (h0, g0, s0) mod P: (i) the stage-<=9 parts (7 e50 polys, 5 CORE10 polys) have the same reduced standard basis, vdim 536; (ii) the stage-10 parts span the same 5-dimensional space modulo that ideal. The same holds at 3 random t on each line. Polynomial by polynomial the cores differ: 2 of the 19 are proportional over Q(h0, g0, s0). | CLAIM (mod p, 3 points each) | `cmp_core_sym.py`, `runs/cmp_core_sym.txt`, `cmp_core.py`, `runs/cmp_core_p0_*.txt`, `runs/cmp_core_negctl.txt` |
| 8 | A patch proposal adds a hash check of the CORE10 cache to `swarm/M46/m46lib.py` `load_core` (Step 4). | tested on a copy | `m46lib_hash.patch` |

> **(c), row 5, stated in full.** Singular eliminates the 18 unknowns from e50's 55 symbolic conditions, over
> Q(h0, g0, s0), in CORE10's order. The script is written here and uses no flint, qexp or qslib.
> - Each pivot row is linear in its unknown, and its coefficient is constant * h0^a g0^b s0^c.
> - 16 of the 18 monomials are those of `core10.log`. a6v (g0^2 s0 against g0 s0) and nr6 (h0 g0^3 against h0 g0)
>   differ only by a power of g0.
> - s6v is absent from the result, and no eliminated unknown is left.
> - 19 polynomials remain (7 + 12), against CORE10's 5 + 14.
> - Every content division was checked. Only one removed a non-monomial factor: 8h0 - g0, from the raw row D[0,3,0].
>   So the elimination is equivalent to the raw system wherever h0 g0 s0 (8h0 - g0) != 0. At p0, 8h0 - g0 = 10.
> - Run time: 99 s, 0.13 GB (121 s with the content check; the core is byte-identical).

### Pivot exponents (h0, g0, s0), identical for the symbolic run and both lines

The bracketed entries are core10.log's g0 exponent, where it differs.

| | a6v | ni6 | nr6 | a5v | ni5 | nr5 | a4v | ni4 | nr4 | s4v | a3v | ni3 | s3v | a2v | a7v | ni7 | nr7 | s5v |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| h0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 3 | 0 | 1 | 3 | 0 | 6 | 6 | 7 | 7 |
| g0 | 2 (1) | 3 | 3 (1) | 1 | 2 | 1 | 1 | 2 | 1 | 4 | 1 | 0 | 3 | 0 | 3 | 4 | 3 | 3 |
| s0 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | 1 | 1 | 6 | 5 | 5 | 4 |

The two g0 differences come from the c-jet elimination: e50's rows carry other powers of g0 than qexp's.

## Step 1: the exporter (`e50.py`, `e50line.py`)

- **Sources.** It was written from the definitions in M25 `theorem.md` (Lemma 1, Sec. 2.1, Lemma 3), M27 `theorem.md`
  (Sec. 1 and Sec. 3, Remark 3) and the convention list in qexp's docstring. No code from qexp, qslib.engines, M31,
  M42, M43 or M49 is imported or copied. Only python-flint's polynomial arithmetic is shared with qexp.
- **chi.** chi = Re sum_{m odd} sum_j a_{m,j} |w|^{2j} c_m^{(2j)}(x) w^m is built as a polynomial in (x, y, z) of total
  degree <= 10.
  - c_1 = (1 - i a)/m and c_3 = gamma_3 c_1^2 / conj(c_1) come from the adapted series a, m, s, through (E0) and the
    gamma_3 formula.
  - c_5, c_7, c_9 are free power series (24 real c-jets).
- **Fields.** B, F, G, H, T = det(grad F, grad G, grad H), W and D = grad W . (grad F x grad G) are truncated
  Cartesian Taylor series.
- **Raw rows.** Stage w gives the coefficients of T and D of degree w - 4: 4, 4, 12, 12, 24, 24 rows for w = 5..10.
  sigma-even coefficients and the degree-0 coefficient are checked to vanish.
- **c-jet elimination** (own code). The top c-jets of stage w enter linearly, with a coefficient matrix that depends
  on the parameters only (checked).
  - At a point: Gauss-Jordan.
  - On a line or symbolically: fraction-free, with Delta = det of the pivot block. Delta = constant * g0^e, with
    e = 2, 0, 1, 4, 8, 14 for stages 5..10. The conditions are Delta b_r - A_r adj(A_P) b_P. Guard factors and the
    rational content are then divided out.
- **Consistency checks.**
  - The jets a8, a9, nr8, nr9, ni8, ni9, s7 cancel from all conditions.
  - A doubled Re c_3 at X^7 breaks this cancellation.
- **Regenerate the big files** (not in git):
  - `e50line.py sym` writes `runs/line_sym.sing` (rename it to `.sing.out`) and `runs/line_sym.json.out`.
  - The elimination output `runs/elim_sym.core.out` comes from
    `elim_line.py runs/line_sym.sing.out runs/elim_sym.out sym`, which writes `runs/elim_sym.out.core`.

## Step 2: raw ideals at points (`cmp2.py`)

- **Method.** Singular std of the intermediate ideals I_7 and I_8 (positive-dimensional, 11-15 variables) does not
  finish in minutes (`runs/diag.out`). The comparison therefore uses the triangular structure at the point, with
  `e50.tri_elim` and constant pivots.
  - sigma_Q: eliminate the 14 stage-9 unknowns in CORE10's order, using pivot rows from qexp's rows of stage <= 9. Then
    I_9(Q) = (v - phi_v) + (C9_Q).
  - sigma_M: the same from e50's rows.
- **Tests (all passed).**
  - Each side's rows of stage <= 9 reduce to 0 modulo the other side's std of C9.
  - std(C9_Q) = std(C9_M) as reduced bases.
  - The stage-10 rows of both sides, put through sigma_Q and reduced modulo std(C9_Q), have ranks 9, 9 and joint 9.
    This normal form is canonical modulo I_9.
- **Faults (`runs/step2.txt`).**
  - Re c_3 doubled at X^7: a8v, nr8, nr9, ni8 survive. DISAGREE.
  - Re c_3 doubled at X^4: rows of stage <= 9 fall outside the other ideal, and the stage-10 ranks are 9/18/25. DISAGREE.
- **Why ideal equality alone is not enough at stage 10.** I_10 = [1] at generic p, so equality of the ideals says
  nothing there. "Same span modulo I_9" is the finer statement, and by induction it also gives I_10(e50) = I_10(qexp).

## Step 3: elimination (`elim_line.py`) and comparison with CORE10 (`cmp_core.py`, `cmp_core_sym.py`)

- **Singular script, written here.**
  - The coefficients lie in Q(t), or in Q(h0, g0, s0) for the symbolic run. For each unknown in CORE10's order, take
    the rows of stage <= pass (9 or 10) that are linear in it with a coefficient free of the ring variables.
  - Prefer a guard-monomial coefficient (exact divisibility test), then the lowest parameter degree, then the lowest
    stage, then the fewest terms.
  - Substitute v = -rest/cf exactly, then apply cleardenom. Each cleardenom is checked by `cdchk`: the removed factor
    must be a guard monomial, or the script logs NONMONOMIAL_CONTENT.
- **Content findings.**
  - On the lines (13t + 10, resp. 5t - 1) and symbolically, the only non-monomial content is 8h0 - g0 of the raw row
    D[0,3,0] (`runs/content_sym.txt`).
  - qexp's row has the same content factor. CORE10 keeps it, because it strips only h0, g0, s0.
- **Core comparison.** The cores are not proportional polynomial by polynomial: the rows differ by elements of I_{w-1}
  and by g0 factors. The comparison is therefore at the ideal level, at random points mod P.
  - Stage <= 9: same ideal, vdim 536 (the degree of X9 in M43).
  - Stage 10: same span modulo it; the rank is 5 = 9 stage-10 directions - 4 pass-10 unknowns.
- **Faults (`runs/cmp_core_negctl.txt`).** s1v^2 was added to one e50 core polynomial.
  - Added to a stage-10 polynomial: ranks 5/6/6, DIFFERENT.
  - Added to a stage-9 polynomial: the stage-9 ideal becomes [1], DIFFERENT.

## Step 4: hash check of the CORE10 cache (patch proposal, not applied)

- **The patch.** `m46lib_hash.patch` (unified diff against `swarm/M46/m46lib.py`):
  - It pins the sha256 of `rounds/R8/cluster_out/M43_CORE10/coresym_L10.json.gz`,
    `6760dd27f98399b3f26b4f9214f85a58dd462213735fbdfc1db3661bd7461063`. The decompressed file has
    `7be50fec...9006f`.
  - It refuses a cluster file with another hash.
  - It tags the cache with the hash (`'_src_sha256'`) and rebuilds a cache that is untagged or carries another tag.
- **Test on a scratch copy.**
  - Build: 8 s. Cache hit: 0.2 s.
  - A stale tag forces a rebuild.
  - The content is identical to M46's present cache (sha256 f1b3a245...4961, as in the M49 referee's report).
- **Apply with** `patch -p0 < swarm/M50/m46lib_hash.patch` from the repository root. The orchestrator or M46 has to
  do this.

## What this establishes for (c), and what it does not

- **Established.** The structural content of (c) now holds in a second, independently written engine, exactly and for
  all (h0, g0, s0): a triangular elimination of the 18 unknowns in CORE10's order with constant * monomial pivots,
  s6v free, 19 polynomials left. That engine is Cartesian exporter + own c-jet elimination + Singular. In e50's model
  this elimination is valid wherever h0 g0 s0 (8h0 - g0) != 0, and so near p0.
- **Agreement with CORE10's 19 polynomials**, which OCERT and M46 use: equal stage-9 ideal and equal stage-10 span
  modulo it, at 3 random points (and 3 per line), mod p. This is CLAIM. An exact identity of the two cores was not
  attempted: it needs Groebner bases over Q(h0, g0, s0) of a degree-536 ideal.
- **Common mode that remains.**
  - The model definition is shared: T = 0, D = 0 of M25 Lemma 1, the expansion of chi, and the adapted coordinates.
  - The map from the adapted coordinates to chi is verified from the primary definitions (row 2). The choice of the
    system (T, D) is M25's Lemma 1.
  - python-flint mpoly arithmetic is used by both exporters.
- **Suggested STATUS text.** Row (AX)(i), in place of "One engine: (c) = CORE10 (...)":

  `(c): CORE10 plus a second, independently written engine (M50: Cartesian exporter e50 + Singular elimination over Q(h0, g0, s0)): the same triangular elimination with constant*monomial pivots (16 of 18 monomials identical, 2 differ by g0 powers), s6v free, 19 polynomials (exact, unrefereed); the two cores have the same stage-9 ideal and agree at stage 10 modulo it at random points (CLAIM mod p)`.

## Open ends

- **Exact identity of the e50 core with CORE10.** It is not needed for the structural (c), but it is the common mode
  of OCERT. Options:
  - an exact membership certificate over Q(h0, g0, s0) (heavy);
  - rerunning OCERT's verifier on the e50 core: the same O*(p) chart, and dim D_7 >= 38 should hold for it too.
- **The plane g0 = 8h0.** The stage-7 row D[0,3,0] vanishes identically there, in both exporters. M41's census covered
  such points mod p (all unit), so the plane is probably not in Z. It is a named special plane for the all-parameter
  question Q2.
- **KNOWLEDGE candidates.**
  - K31 addition (Singular pitfalls, all observed here):
    - `continue` inside a `for` loop skips the increment, so the loop never ends.
    - `division` by a non-monomial such as 1 + 2t is quadratic in the size of the dividend. Use a parameter ring and
      cleardenom.
    - Output redirected to a file is block-buffered. Log with `write(":a file", ...)`.
    - std of the positive-dimensional intermediate ideals I_7, I_8 of (AX)(i) does not finish in minutes. Use the
      triangular structure and the std of the 5-variable core.
  - K57 follow-up: a second engine for (c) exists (this file), and it took about 1 h. The recipe is K38 exporter + own
    c-jet elimination + Singular over a parameter field with content checks.
- **No cluster requests are pending.**
