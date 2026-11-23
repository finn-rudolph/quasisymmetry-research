Last updated 2026-11-23 17:54 by the algorithms assessor of round 10 (Claude Opus 5.5)

# Our own solver? Algorithms for the (AX) systems against the state of the art

The user's question (23 Nov): would it be an option to write our own msolve or to develop new algorithms for the
polynomial systems; what is the state of the art; could a method specialised to our use beat a general one?
Evidence words as in `rules/COMMON.md`. **[checked]** marks a measurement made for this file (Sec. 7; scripts and
logs in this directory; one machine, msolve 0.11.0, E-cores 16-19). Literature claims carry the tag of the survey:
[V] verified on a primary page on 23 Nov, [S] search snippet only, [M] from memory, not re-fetched. Nothing here is
refereed. Judgements about future gains are **heuristic** unless a measurement is named.

## 0. The answer in brief

1. **Do not write our own msolve.** msolve 0.11.0 (9 Oct 2026) is the newest release; we are on it. The gains a
   rewrite could buy are implementation constants (2-10x, heuristic), at a cost of person-months, and none of them
   touches the wall of (i), which is the size of the algebra, not the speed of F4.
2. **Where our systems sit.** Our largest F4 matrices hold 8e9-6e10 non-zeros: the (ii-a) plane that answered `[1]`
   (23 h, 111 GB) and the E_T runs that did not. That is as large as the largest matrices published for general
   tools that we found: Magma's Minrank example has a 2.6e5 x 2.6e5 matrix at 13 % (9e9) in its Wiedemann step, and
   an HFE example an F4 matrix of 2.9e5 x 1.7e6 [S]. It is 200-1500 times the largest matrix of the Groebner.jl
   benchmarks (4.2e7). ET_PLANES (4.2M x 21M, 6e10) is beyond anything published for a general tool. The records of
   the MQ challenge use dedicated codes for dense random quadratic systems; they are not comparable.
3. **The bottleneck depends on the run** (from the logs, Sec. 2):
   - (ii-a)-type plane runs are **implementation-bound**: msolve kept 1.3-2.1 of 16-32 cores busy, the serial
     symbolic preprocessing took 56-76 % of the time (72.6 % of the 23 h plane), and 44-100 % of the reduced pairs
     gave zero;
   - the E_T line runs are bound by **linear algebra on fairly dense matrices** (2-4 %, 1e10 non-zeros, 6-13 of 16
     cores busy), 70-87 % of it reductions to zero;
   - the E_T plane is **output-bound**: its answer has more than 1e4 points (exact), about 2e5 (numerical). No
     algorithm computes that cheaply; it is a formulation problem;
   - (i) with three parameters is bound by the **algebraic size**: a 536-sheeted cover with S_536 monodromy and
     elimination degrees of about 1600 per parameter direction. A 10x faster F4 would move STRATEGY's brute-force
     estimate from about 200 to about 20 node-days (heuristic), for a CLAIM mod p, with no route to exactness.
4. **Options, ranked by expected value** (Sec. 5):
   - (1) **Formulation (d)** stays first: every past gain of 10-1000x came from it (K18, K42, K43, K59, K70, K75, K77,
     K80).
   - (2) **Cheap infrastructure**: checkpoint msolve from outside (DMTCP), so that preemption and the 48 h limit stop
     killing day-long runs; and tune the pair cap (-m 0 beat -m 300 by 1.27x on a line **[checked]**).
   - (3) **A trace (learn once, apply many)** for second primes, lines and censuses: Groebner.jl has it today;
     msolve has it only inside its computations over Q.
   - (4) **msolve master as a second build**. It is unreleased: a stricter parser, AVX-512 linear algebra, primes up
     to 2^52, and elimination through a DRL basis and a tracer (`--elim-drl`), the form ET_PLANES lacked.
   - (5) **Research items, not now**: signature-based F4 seeded with our known syzygies; the K55 sign symmetry by
     block splitting (Faugère–Svartz). msolve 0.11's `-q 1` refuses inhomogeneous input and segfaults even on three
     homogeneous quadrics, and homogenising our line made plain F4 more than 5x costlier **[checked]**.
   - (6) **Our own F4: no.**
5. **A specialised method beats a general one at four structural features (Sec. 4); two are already in use.**
   - In use: constant-pivot linear elimination before any Gröbner basis (K42, K59).
   - In use: linear-algebra certificates once the unknowns enter linearly (K65, K67, K77, K80; exact, no Gröbner
     basis).
   - Not yet used for F4: a trace for many instances of one support (two primes, lines, censuses).
   - Research: signature criteria seeded with the known syzygies.

   It cannot beat a general method on the size of the object a complete answer must touch: E_T's sections, and the
   cover's elimination degrees. No solver choice changes that.
6. **Recommendation.** No solver lane. Three small orchestrator tasks, each with a first test of an hour or two:
   - a DMTCP checkpoint test on the cluster;
   - a Groebner.jl learn/apply test on the (ii-a) line h0 = 1, learning at 65521 and applying at 65519 (needs
     `Pkg.add("Groebner")`);
   - a msolve-master build in `~/opt` on the cluster, run against 0.11 on two known `[1]` lines.

   File an upstream request with the msolve authors: a prime-field trace dump/replay and parallel symbolic
   preprocessing. Keep (i) on STRATEGY's routes. If the user ever wants Route D (the three-parameter CLAIM), these
   items are what would turn it from about 200 node-days into a campaign. Without them it is not one.

## 1. Our systems, concretely

| System | Variables (parameters + unknowns) | Rows; degrees; terms | Structure | Solutions | What is asked |
|---|---|---|---|---|---|
| CORE10, (i) stage 10 (M43, K42) | 3 + 5 (h0, g0, s0; s1v, s2v, nr2, nr3, ni2) | 19 rows; total degree 12-27, degree in the unknowns 5-11; 783-40435 terms (2.1e5 in all); coefficients up to 65 bits **[checked]** | 18 pivots const x parameter monomial eliminated before (55 raw conditions -> 19 rows, 186 s); rows 0-4 = stage 9, square | stage 9: finite cover of degree 536 over A^3, S_536 (M68); stage 10: 14 rows of rank 5 modulo I_9 (five functionals F1..F5, M63); expected empty with margin 2 (heuristic, M64) | `[1]` for all parameters (CLAIM mod p; ideally over Q); else the exceptional set Z |
| M60 / X38 stage-11 core | 3 + 5 | weighted degree 17-19 on planes | as CORE10 | as CORE10 | lines `[1]` in 5-70 s (K70); plane h0 = 3 by certificates, about 100 core-h (K67) |
| E_T, M70 kernel / plane forms | 1-2 + 10 (z, w0..w3, e4_4, e4_2, e3_1..e3_3; line or plane coordinates t, u) | 12 rows; degree 2-21; up to 19243 terms | composed odd core N with the even core EC9 (exact pivots) | a curve (expected) meeting a plane in > 1e4 points (exact), >= 183889 (numerical), components of degree >= 126 | the plane section (ET_PLANES), dimension <= 1 (ET_LINES) |
| ET0, E_T at h = 0 (M70) | 23 variables on the plane h = 0 | 24 rows; degree 3-18; up to 6841 terms | chart of the guard plane | unknown | emptiness or the set |
| (ii-a) charts B, AN (M52, M61) | 2 + 6 (h0, g0; a2v, a3v, s1v, nr2, nr3, zt) | 23-24 rows; degree 12-28; up to 9374 terms per row (2.4 MB) | pivots const x powers of h0, g0, 8h0 + g0, nr2; split on L' (chart B: L' = 0) | stage 9 in chart AN: 338 sheets over the plane; 6 of 13 stage-10 rows vanish on it | `[1]` on the plane (CLAIM mod p) |

Structural features that a specialised method could use (all checked against the data or the cited facts):
- **Triangular, constant-pivot linear part.** Every stage has a linear block with single leading entries (M64); the
  pivots are constants times parameter monomials (K42, K59). They are eliminated before any Gröbner basis, so msolve
  sees only the non-linear core. After that, no row is linear in an unknown with a unit coefficient ((ii-a) chart A:
  none, M52 Sec. 2).
- **No grading.** No weight vector makes all of CORE10's rows weighted-homogeneous: the exponent differences span
  rank 8 of 8 **[checked]**. M52 found the same for (ii-a) (rank 9 of 10). The Kummer weights (K70) are an order
  trick, not a grading of the ideal.
- **The K55 sign symmetry is diagonal.** Every CORE10 row has one parity under (h, g, s, s_j, ni) -> minus themselves
  (nr fixed) **[checked]**. This is the setting of Faugère–Svartz (a diagonal abelian group action).
- **Moderate sparsity in the unknowns, dense in the parameters.** The rows fill 8-17 % of the dense support in the
  unknowns, and each unknown-monomial carries a parameter polynomial of up to 626 terms **[checked]**.
  - The parameter degree of every row equals its total degree.
  - Bézout in the unknowns at stage 9 is 15120 against 536 actual sheets **[checked]**, so total-degree homotopies
    are wasteful by a factor of about 30.
- **Massive redundancy.** The T-D syzygy makes about half of the raw rows of each stage redundant (M64). In (ii-a)
  chart AN, 6 of the 13 stage-10 rows vanish on the stage-9 variety. In the F4 logs, 44-100 % of the reduced pairs
  give zero. Removing rows does not help: lean subsets made the basis explode, and the full chart stayed small
  (K19 (5)).
- **Solutions at infinity.** The weighted top forms of CORE10 vanish on a set of dimension 2 to 4 for each of 991
  weightings (STRATEGY T1, T2, T4). Rank-transfer and Macaulay-type exactness arguments are blocked by these
  solutions.
- **What is asked.** Emptiness (a `[1]`) of an overdetermined parametric system for ALL parameter values. We do not
  ask for the solutions. We need it mod two primes (CLAIM), and ideally over Q or as a proof. We never need a full
  Gröbner basis, except as a means.

## 2. The F4 logs: where the time goes

Non-zeros = rows x columns x msolve's printed density.

| Run (log) | Input | F4 degree | Largest matrix, non-zeros | Pairs; share reduced to zero | Cores busy (CPU/real) | Outcome |
|---|---|---|---|---|---|---|
| M61/IIA10W plane, 65521 (`cluster_out/M61_IIA10W/`) | (ii-a) chart AN, weighted (4,8,2,2,4), 8 vars, 24 rows | up to 30 | 0.54M x 0.59M at 3.9 %: 1.3e10 | 392186 reduced, 174235 (44 %) to zero; 227928 redundant elements; 2.6e10 Gebauer-Möller tests | 2.1 of 16 on average; symbolic preprocessing 72.6 % of the wall time, linear algebra 17.8 % | `[1]` in 82734 s, 111 GB |
| the same at 65519 | same | 30 | 0.33M x 0.38M at 6.4 %: 7.9e9 (last rounds) | the last hours: every round 0 new, 300 zero; 10004 pairs left | 1.25 of 16 in the last rounds | no answer at 84000 s (92 GB); at the final pace about 2.6 h short, if no new degree opened (heuristic) |
| M52 plane chart B, 65519 (`rounds/R8/cluster_out/M52_IIA10/`) | (ii-a) chart B, DRL | - | 1.67M x 1.68M at 0.3 %: 8.4e9 | 265208 reduced, 65 % to zero | symbolic preprocessing 76 % of CPU, linear algebra 16 % | `[1]` in 29060 s, 84 GB |
| M52 plane chart AN, 65521 | (ii-a) chart AN, DRL | 17 | 0.17M x 0.59M at 10 %: 1.0e10 | 92 % to zero; 63k pending | 1.3 of 32 | no answer at 84000 s, 75 GB |
| M70/ET_PLANES P43 (`cluster_out/M70_ET_PLANES/`) | E_T plane h = 23 mod 43, 12 x 12, `-e 10` (block elimination) | 36 | 4.21M x 21.1M at 0.07 %: 6.2e10 | 189 selected, 46 to zero in the largest round | 1.1 of 32 | out of memory at 398 GB after 6.6 h |
| M70/ET_LINES L31 | E_T line, 12 rows in 11 unknowns, 2^31 - 1 | 13 | 0.38M x 0.82M at 3.4 %: 1.1e10 | 67k pending; 87 % of each 2000 to zero | 12-13 of 16 | no answer at 80000 s, 75 GB |
| M70/ET_H0, 65521 | ET0, 24 rows in 23 unknowns | 11 | 0.49M x 1.76M at 2.0 %: 1.7e10 | 237k pending; 70-80 % to zero | about 6 of 16 | no answer at 80000 s, 130 GB |
| Local, (ii-a) chart AN on h0 = 1, weighted (2,4,1,1,2) **[checked]** | 7 vars, 24 rows (sha256 893d02e9...) | 17 | 40594 x 44007 at 7.2 %: 1.3e8 | 27690 reduced, 59 % to zero | 1.7 of 4 | `[1]` in 185 s, 0.94 GB (-m 300) |

Reading (heuristic where not measured):
- **(ii-a) planes: implementation.**
  - msolve's symbolic preprocessing is serial. It took 72.6 % of the wall time of the decided plane (60077 of 82734
    s), 76 % of the CPU time of chart B's plane, 56 % on the l1 calibration and 52 % locally. So 16-32 cores bought
    1.3-2.1.
  - Amdahl's law bounds what parallel preprocessing alone could give: at most 3.6x on that plane (1/0.274), about
    2.7x if it ran 8x faster (heuristic).
  - Much of the work gives zero: 44 % of the reduced pairs on the decided plane, all of them in the last hours at
    65519. A trace skips those rows and their preprocessing; a signature criterion skips only some of them.
  - The 65519 plane did the same arithmetic as the 65521 plane. It was killed in the end game, where every pair
    reduces to zero.
  - A trace learned at 65521 would have replayed only the useful reductions. That this is cheaper is measured on
    standard benchmarks (Sec. 3.4), not on ours.
- **E_T lines and ET0: linear algebra and pair count.**
  - These runs do use the cores, but the matrices are 2-4 % dense with 1e10 non-zeros, and 70-87 % of each round is
    wasted on zero reductions.
  - A signature criterion could remove part of that waste. Our systems are overdetermined, so not all of it
    (Sec. 3.4).
  - With 67k-237k pairs pending at degree 11-13, even a 5x gain leaves these runs at days.
- **The E_T plane: output.** The run asked for a whole plane section of E_T, an ideal of degree above 1e4 (exact
  over h = 1; M79's REVIEW). Its block order (`-e 10`) is the costliest form msolve has; msolve master's
  `--elim-drl` (DRL first, then a tracer) is the better form of the same question. The question itself is too large:
  M79 priced it out.
- **(i) on three parameters: algebraic size.** STRATEGY Route D extrapolates the (ii-a) line-to-plane factor (490 in
  time, 56 in memory) to about 200 node-days at 600 GB. The elimination certificates have degree about 1600 per
  parameter direction (X38, M69), and the stage-9 cover has S_536 monodromy, so nothing splits. These numbers do not
  depend on the solver.

## 3. The state of the art (survey 23 Nov; generic queries only)

### 3.1 msolve
- Releases [V] (https://github.com/algebraic-solving/msolve/releases, https://msolve.lip6.fr):
  - 0.8.0 (2025-05); 0.9.x (2025-06 to 2026-03); 0.10.0 (2026-06-15, improved Gebauer–Möller); 0.10.1 (2026-07).
  - **0.11.0 (2026-10-09)**: leak fixes, fixes in the probabilistic linear algebra and in real root isolation. This
    is the version on the workstation (Fedora package) and in `~/opt` on the cluster.
  - No release notes mention saturation, `-q`, GPU, MPI or checkpointing.
- Master, unreleased, 206 commits after 0.11.0 [V]:
  - the parser rejects malformed terms (#320). Still open: zero coefficients (read as 1 in characteristic p) and
    coefficients >= 2^31 (#386, #406). **Keep the lint (K39).**
  - prime fields up to 2^52 (#392);
  - 16/32-bit AVX-512 and NEON linear algebra (#403);
  - `--elim-drl`: elimination through a DRL basis plus a tracer (#408);
  - p-adic lifting of parametrisations, including "overdetermined systems through a square subsystem" (#391);
  - cached and compressed trace matrices.
  - No GPU, no MPI, no checkpointing anywhere.
- Known bugs: `-l 44` with rand() = 0 gave an empty output with exit 0 (#345); lost pivots with `-l 42` (#370). Both
  are fixed in 0.11.0. `-S` is restricted to 32-bit primes; no open issue matches our K44 finding (no saturation).
- **`-q 1` (signature-based) in 0.11.0 [checked]:**
  - it refuses inhomogeneous input;
  - on our homogenised line input it segfaults at once;
  - it segfaults on three homogeneous quadrics in three variables at 32003, 65521, 2^30 + 3 and 2^31 - 1
    (`logs/toy_q.ms`);
  - plain F4 (`-q 0`) gives that toy's 6-element basis.

  The signature code of msolve is not usable from our build. The homogeneous form it needs is itself costlier here:
  plain F4 on the homogenised line did not finish (degree 25, memory cap at 802 s), where the inhomogeneous line
  closes at degree 17 in 146 s **[checked]**.
- AlgebraicSolving.jl 0.13.0 [V] (https://github.com/algebraic-solving/AlgebraicSolving.jl) wraps msolve 0.11 and
  adds:
  - a pure-Julia signature algorithm, `sig_groebner_basis`: primes < 2^31, homogeneous input for the DPOT order, and
    the 2026 "monomial divisibility diagrams" for faster detection of reductions to zero (arXiv 2601.05026);
  - parametric tools (Hermite-matrix real root classification, curve parametrisations, interpolation);
  - an equidimensional decomposition over Q.

### 3.2 Other Gröbner engines
- **Magma** (commercial) [V] (http://magma.maths.usyd.edu.au/users/allan/densef4/):
  - dense F4 with CUDA (Steel);
  - an HFE system in 250 variables over GF(2): 37405 s, 363 GB;
  - Minrank over GF(65521): F4 in 7 h, then Wiedemann on a 259545² matrix at 13.4 % in 23 h (2015).
  - It is strong on dense, small-field systems; our matrices are sparse (0.07-10 %).
- **Maple/FGb** (commercial, Faugère's F4/F5): no advantage expected over msolve, whose paper reports Katsura-12 over
  Q in 6262 s against Maple's 120804 s (https://arxiv.org/abs/2104.03572) [V].
- **Groebner.jl** (Julia) [V] (https://arxiv.org/abs/2304.06935):
  - F4 with a Traverso-style tracer (learn/apply), multi-threaded;
  - prime-field times on par with msolve (Cyclic-9: 259 s against 271 s);
  - apply is 2-10x cheaper than a full run;
  - a Las Vegas linear algebra option since 0.10.9 (2026-09).

  Julia 1.12 is on the workstation; Groebner.jl is not installed.
- **Giac** (Parisse): multi-modular F4 with a probabilistic or deterministic check [V]
  (https://arxiv.org/abs/1309.4044). **Singular/OSCAR**: `std`, `slimgb`, modStd; OSCAR calls msolve for F4.
  **Macaulay2, CoCoA, OpenF4**: slower on F4 benchmarks (OpenF4: 5552 s on Cyclic-9 in the Groebner.jl paper). No
  head-to-head numbers were found for Giac, CoCoA or Macaulay2.

### 3.3 Large F4 computations, linear algebra, hardware
- MQ challenge records [V] (https://www.mqchallenge.org/):
  - Type VI (GF(31), n = 36, m = 24, 2025): Sakata–Takagi, Hilbert-driven F4 plus mutant F4 on 4 EPYC 7763
    (https://eprint.iacr.org/2023/1650). The Hilbert series tells them which pairs are useless.
  - Type V (GF(2^8), 2026): F4 on two RTX 5090 GPUs.
  - Types II/III: XL with block Wiedemann (Cheng–Chou–Niederhagen–Yang, https://eprint.iacr.org/2016/412).

  These are dense random quadratic systems with known Hilbert series, so the codes are dedicated.
- GBLA (Faugère–Lachartre reduction, https://arxiv.org/abs/1602.06097) [V]: 26x on 32 cores for the linear algebra
  of F4. msolve's linear algebra is in that line; its symbolic preprocessing is not parallel (our logs).
- GPU: no open-source prime-field GPU F4 was found. Distributed memory: one parallel F4 up to 256 threads [S]; no
  production MPI F4 with reported large matrices. **Checkpointing: in no tool.**

### 3.4 Signatures, tracers, modular methods
- Signature-based algorithms (F5, GVW; survey Eder–Faugère, https://arxiv.org/abs/1404.1774) [V]. The F5 criterion
  removes all reductions to zero only for regular sequences. For overdetermined, non-regular input it removes some,
  and each zero reduction becomes a syzygy that prunes later pairs [M]. No benchmark on overdetermined systems like
  ours exists.
- Tracers (Traverso 1988 [M]): learn the useful rows once, apply at other primes or coefficients.
  - msolve over Q: Katsura-14, 318 s per prime probabilistic against 128 s apply [V].
  - Groebner.jl: Reimer-8 17.9 s -> 1.7 s [V].
  - Complexity: Kouba–Neiger–Safey El Din 2026 (https://arxiv.org/abs/2603.16378) [V].
- Multi-modular Gröbner bases over Q (Arnold 2003; Idrees–Pfister–Steidel 2011 [M]). Our K23 found whole-system
  lifts over Q hopeless here; certificates are lifted instead (K65, K67).

### 3.5 Exploiting structure
- Weighted homogeneous systems (Faugère–Safey El Din–Verron, https://arxiv.org/abs/1412.7547) [V]: our Kummer
  substitution (K70) is their approach. Our rows have no grading (Sec. 1), so the weighted gains of that paper do not
  apply beyond the order.
- Multi-homogeneous and sparse Gröbner bases (Faugère–Safey El Din–Spaenlehauer, https://arxiv.org/abs/1001.4004;
  Faugère–Spaenlehauer–Svartz, https://arxiv.org/abs/1402.7205; Bender–Faugère–Tsigaridas,
  https://arxiv.org/abs/1805.03577) [V]: gains of 100x and more on unmixed or multi-graded systems. Ours are neither
  (parameter-dense rows, no grading).
- Invariant under a diagonal abelian group (Faugère–Svartz, https://inria.hal.science/hal-00819337) [V]: each
  Macaulay matrix splits into |G| blocks; speed-ups over 400 for large groups (Cyclic-n, NTRU). For our Z/2 (K55),
  two blocks of about half the size: at most 2-4x in the linear algebra and nothing in the symbolic preprocessing
  (heuristic).

### 3.6 Parametric and triangular methods
- Comprehensive Gröbner systems and Gröbner covers (Montes, https://arxiv.org/abs/math/0611948; Kapur–Yang,
  https://arxiv.org/abs/2003.07957; a Macaulay2 package of 19 Nov 2026, https://arxiv.org/abs/2611.26457) [V]. They
  split the parameter space by the vanishing of leading coefficients, which is what our charts and guards do by
  hand. At our size the split loci are hypersurfaces of degree about 1600 (X38, M69), so an automatic cover would
  drown in them.
- Regular chains and triangular decompositions (Maple RegularChains, Wang) [M]: the same splitting, with the same
  degrees.
- Geometric resolution, Kronecker (Giusti–Lecerf–Salvy 2001) [M]: cost polynomial in the degree of the intermediate
  varieties. Here those are the stage-9 cover (536 sheets over a 3-fold) and its sections of degree 1e5 or more:
  no gain.
- Sparse FGLM (Faugère–Mou, https://arxiv.org/abs/1304.1238) [V] is msolve's change of order. It is relevant to
  solving 0-dimensional sections, not to emptiness.

### 3.7 Numerics and certificates
- HomotopyContinuation.jl (`certify` by Krawczyk, Breiding–Rose–Timme, https://arxiv.org/abs/2011.05000) and
  monodromy (Duff et al., https://arxiv.org/abs/1609.08722) [V]:
  - `certify` certifies isolated solutions it is given. It never proves that the list is complete.
  - Largest monodromy solve found: 330818 solutions [S]. M79's 183952 points of E_T over h = 1 are of that order.
- Certified path tracking (Beltrán–Leykin, https://arxiv.org/abs/0912.0920; Duff–Lee,
  https://arxiv.org/abs/2402.07053; Guillemot–Lairez, https://arxiv.org/abs/2401.17973) [V] proves completeness for a
  full start system. Per parameter point that is affordable here (15120 Bézout paths at stage 9). Points decide no
  parameters (K20).
- Certified emptiness by numerics: no packaged tool found.
- Real certificates: rational SOS / Positivstellensatz (RealCertify, https://arxiv.org/abs/1805.02201) [V]. K66 found
  no sign structure to support them.
- Nullstellensatz linear algebra (NulLA, https://arxiv.org/abs/0801.3788) [V] and XL with block Wiedemann work when
  certificates have low degree.
  - Ours: a Macaulay matrix in 8 variables at the degree F4 reaches on a plane (about 30) has 4.9e7 columns and
    rows of about 1e4 non-zeros.
  - Block Wiedemann then costs about 3 N nnz, about 1e19 operations (heuristic).
  - F4 is far better here.
- Overdetermined parametric systems as a class: no dedicated method was found.

## 4. The four questions

**1. Where do our systems sit?** At the frontier of what general F4 implementations have done; the (ii-a) plane
is at a size that a single node decides in a day.
- Per matrix, the decided (ii-a) planes (8.4e9-1.3e10 non-zeros) are comparable to the largest published examples
  we found (Magma's Minrank: 9e9, in its Wiedemann step).
- The undecided E_T runs (1.1e10-6.2e10) are larger than anything published for a general tool.
- On problem class, the closest literature (the MQ records) works with dense quadratic systems, known Hilbert series
  and dedicated codes.
- Parametric emptiness of overdetermined systems of degree 12-30 with 1e3-4e4 terms per row has no benchmark
  literature (heuristic: none found).

**2. Algorithm, implementation or hardware?**
- (ii-a)-sized plane runs: implementation. Measured: 1.3-2.1 of 16-32 cores, serial symbolic preprocessing 56-76 %
  (72.6 % of the wall time of the decided plane), zero reductions 44-100 %, and the pair cap -m 300 repeating the
  preprocessing per round.
- E_T line runs: algorithm plus hardware. Dense-ish linear algebra at 6-13 cores, zero reductions 70-87 %, 67k-237k
  pending pairs.
- The E_T plane: formulation (the answer has 1e4-2e5 points).
- (i) on three parameters: algebraic. STRATEGY's estimate is about 200 node-days and 600 GB for a CLAIM, and the
  elimination degrees are about 1600 per direction. Even 10x from implementation leaves weeks per prime, with no
  exact route.
- Hardware beyond one node does not exist as software: no MPI F4, no prime-field GPU F4. A bigger node helps only
  the runs that died of memory (ET_PLANES), and those are the runs that should not be run.

**3. Options ranked by expected value.** Sec. 5.

**4. Can a specialised method beat a general one, and where?** Yes, at four structural features; the mechanism and
the status of each:

| Structural feature | Mechanism | Expected gain (basis) | Status |
|---|---|---|---|
| Triangular stages with constant x parameter-monomial pivots | fraction-free linear elimination before any Gröbner basis (K42, K58, K59) | 100-1000x, measured (K59: 85 s where M34's form timed out at 11 h) | in use |
| Unknowns that enter linearly after a Macaulay linearisation | rank of a polynomial matrix mod l plus p-adic integrality (K77, K80); fixed-support certificates (K65, K67) | exact answers in minutes where F4 died at 3 GB (M75, M76, M80) | in use where a rank criterion exists; not at stages 9-10 of (i) (STRATEGY T1) |
| Many instances of one support (second primes, lines, census points, other parameter values) | trace: learn the useful rows once, replay only those; no symbolic preprocessing, no pair selection, no zero reductions | 2-10x per instance on standard benchmarks (Groebner.jl, msolve papers); more where zero reductions dominate (ours: 44-100 %; heuristic) | not used for F4 (K65 already does this for certificates) |
| Known redundancy: the T-D syzygy, rows that vanish on V9 | signature/syzygy criteria seeded with known syzygies, or Hilbert-driven pair pruning with a Hilbert function learned at another prime | at most the zero-reduction share, i.e. 3-10x (heuristic) | no tool takes input syzygies for inhomogeneous input; research |

Smaller gains: the K55 symmetry by block splitting (Faugère–Svartz), at most 2-4x in the linear algebra (heuristic);
parallel symbolic preprocessing (upstream work), at most 2-3x on the (ii-a) runs by Amdahl's law with 56-76 % serial
(heuristic).

Where a specialised method cannot beat a general one: the size of what a complete answer must contain. E_T meets a
plane in more than 1e4 points (exact) and about 2e5 (numerical). The cover has 536 sheets with full symmetric
monodromy. Elimination certificates have degree about 1600 per parameter direction, with a norm t-degree of about
6000 on the cheapest line (`swarm/M60/PRIOR_ART.md`). Every method tried that targets these objects (F4, norms, RURs
over function fields, Kronecker-type resolutions, comprehensive covers) inherits that size; only a reformulation that
avoids the object escapes it (K75 did so for X41's rank-9 fibre).

## 5. Options, ranked

| Rank | Option | Effort | Expected gain (basis) | Risk | Cheapest first test |
|---|---|---|---|---|---|
| 1 | (d) Formulation first, as now (STRATEGY's routes; for (ii-a) the stage-11 degree gate and the proper model) | lanes, as planned | 10-1000x per success, measured (K18, K43, K59, K70, K75, K80) | ideas run out | per STRATEGY: the stage-11 certificate degree on l1 |
| 2 | (a)+infrastructure: external checkpointing of msolve with DMTCP; pair cap -m 0 / >= 2000 for `-l 44` runs | about 2-4 orchestrator hours | removes the 48 h and preemption walls. The IIA10W jobs restarted from scratch 1 and 2 times (Restarts in sacct), the 65519 rerun was cancelled by another uid (an administrator or a policy) after 11 h 47 (`rounds/R10/JOBS.md` 11-23 14:52), and the 65519 plane ran out of time about 2.6 h short at its pace (heuristic); 1.27x from the cap on a line **[checked]**, more on planes where preprocessing dominates (heuristic) | DMTCP may not restore OpenMP or large images; a larger cap raises memory (the exact runs needed -m 2000 at 380 GB, `rules/CLUSTER.md`) | `module avail dmtcp` on the cluster (or build it in `~/opt`); checkpoint a 30-min msolve run at 10 min, restart, compare the answer |
| 3 | (a) Groebner.jl learn/apply for second primes, censuses, line families | half a day (install `Groebner` in a Julia project, a reader for our `.ms` files, one test) | second prime 2-10x cheaper (benchmarks) | memory of the trace at plane size unknown; Julia F4 at 1e10 non-zeros untested; a new engine needs its own controls (K40, K57) | learn the h0 = 1 line (`bench_msolve.sh`'s input, 185 s in msolve) at 65521, apply at 65519; compare times with msolve |
| 4 | (a) msolve master as a second build (`~/opt/msolve-master`) | 1-2 h on the cluster | `--elim-drl` for elimination questions; AVX-512 linear algebra (a factor in the E_T-type runs, which are linear-algebra-bound; size unknown); stricter parser | unreleased code; the 0-coefficient and 2^31 parser bugs remain open (#386, #406): keep the lint | the h0 = 1 line and the l1 calibration on both builds: same `[1]`, time ratio |
| 5 | (b) Patch msolve: prime-field trace dump/replay, parallel symbolic preprocessing, checkpoints | weeks of a C developer fluent in msolve's `neogb` | 3-10x on second primes; up to 2-3x on first runs (heuristic) | a forked engine is a new common-mode risk (K40); upstream may move | ask upstream first (an issue with our log statistics); the tracer exists for Q |
| 6 | (c) Own specialised algorithm (seeded signatures, Faugère–Svartz splitting, a hybrid of M79 and M80 inside F4) | months | at most the zero-reduction share (3-10x) plus 2x from the symmetry (heuristic) | high; it does not touch (i)'s wall | none worth an hour now |
| 7 | (c) Own msolve from scratch | person-years | negative: msolve and Groebner.jl are a decade of expert work | certain | none |

What would change the ranking:
- the user deciding to run Route D (three parameters mod p). Then 2, 3 and 5 become prerequisites, because a
  weeks-long run on preemptable nodes needs checkpoints, and the second prime needs a trace;
- a formulation that makes (i) linear in its unknowns after linearisation (a rank criterion at stage 10). Then
  M80-type exact rank methods replace F4 entirely.

## 6. Recommendation

1. No solver lane, and no own msolve. The decisions on the table are formulation-bound (STRATEGY), and the solver
   gains available are constants.
2. Orchestrator tasks, in this order, each a short test:
   - (a) DMTCP on the cluster (checkpoint and restart a 30-min msolve job);
   - (b) build msolve master in `~/opt` and rerun two known `[1]` lines with both builds;
   - (c) Groebner.jl learn/apply on the h0 = 1 line, 65521 to 65519 (needs `Pkg.add("Groebner")` in a Julia
     project; nothing else installed).

   Use the results for the next long runs. Default the pair cap of `-l 44` runs to -m 0 or >= 2000 where memory
   allows, after one plane-size check.
3. An upstream issue to the msolve authors, with our statistics (serial symbolic preprocessing: 72.6 % of a 23 h
   run, 1.3-2.1 of 16-32 cores busy; 44-100 % zero reductions; a prime-field tracer and checkpoints as requests).
   This costs an hour and can buy what option 5 would cost weeks to build. The text must avoid project details
   beyond the numbers, and the orchestrator or the user decides whether to post.
4. Record two knowledge items (orchestrator's decision):
   - msolve 0.11's `-q 1` refuses inhomogeneous input and segfaults on a 3-quadric toy **[checked]** (a pitfall next
     to K44);
   - msolve's symbolic preprocessing is serial (72.6 % of the wall time of the 23 h (ii-a) plane): more cores do not
     help plane runs, and `-m 300` repeats the preprocessing every round (a lesson next to K60).

## 7. Tests run for this file

Workstation cores 16-19 (E-cores of an i9-13900H; absolute times are not comparable with P-core runs), 3 GB
address-space limit, `OMP_NUM_THREADS` set (K31), msolve 0.11.0. About 27 minutes of wall time on 4 cores in all.

- `core10_stats.py` -> `core10_stats.txt`: CORE10's rows from `rounds/R8/cluster_out/M43_CORE10/coresym_L10.json.gz`
  (degrees, terms, fill, K55 parity, grading rank, Bézout). Exact (integer data).
- `bench_msolve.sh` -> `bench_results.txt`, `logs/`: (ii-a) chart AN on h0 = 1, weighted (2,4,1,1,2), mod 65521.
  - The input was rebuilt by `swarm/M61/chart61.py` (command in the script header); its sha256 893d02e9... equals
    M61's recorded input.
  - All runs gave `[1]`, the known answer (M61, CLAIM).

  | Options (all -t 4 -g 2) | Wall | Peak RSS | Symbolic preprocessing / linear algebra | Pairs reduced (to zero) |
  |---|---|---|---|---|
  | -l 44 -m 300 (cluster default) | 185 s | 0.94 GB | 96 s / 52 s | 27690 (16236) |
  | -l 44 -m 0 | 146 s | 1.06 GB | 51 s / 57 s | 34509 (23102) |
  | -l 44 -m 3000 | 145 s | 1.06 GB | 52 s / 56 s | 34509 (23102) |
  | -l 2 -m 0 (exact linear algebra) | 342 s | 1.06 GB | 49 s / 253 s | 34509 (23102) |
  | -q 1 | refused: "Input system must be homogeneous" | | | |
  | -q 1 on the homogenised input (`homogenize_ms.py`) | segfault at start | | | |
  | -l 2 -m 0 on the homogenised input (plain F4, the form the signature code needs) | no answer: SIGSEGV at 802 s at the 3 GB address-space cap (RSS 2.0 GB), F4 degree 25, 18113 pairs pending | 2.0 GB | | |

  - The toy `logs/toy_q.ms` with `-q 1` segfaults at 32003, 65521, 2^30 + 3 and 2^31 - 1.
  - CPU/real was 1.7-2.0 of 4 in every run, and 3.1 with `-l 2`.
  - Reading: the uncapped run reduces 25 % more pairs but halves the symbolic preprocessing, a net 1.27x.
    Probabilistic linear algebra (`-l 44`) is 2.3x faster than exact (`-l 2`) here.
  - Homogenising costs more than any signature criterion could save on this case. The inhomogeneous input reaches
    `[1]` at F4 degree 17. The homogenised one was still growing at degree 25 (3187 new elements in the last round)
    when it hit the memory cap, after more than 5x the time.
- Not done (would need installing): Groebner.jl (Julia package), msolve master (local build needs autoconf, libtool,
  gmp-, mpfr- and flint-devel; the cluster's `~/opt` has a build chain), Magma, Maple, Giac, DMTCP.
