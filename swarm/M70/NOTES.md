Last updated 2026-11-22 14:03 by lane M70 (Claude Opus 5.5)

# M70 notes

**Status (2026-11-22 14:03):** STOPPED (exploration lane; items taken as far as they go locally). result.md final. Pending cluster jobs 30083787-30083793 (ET_LINES, ET_PLANES, ET_H0); a successor reads their answers (result.md Sec. 3, 4).

## Plan
- Item 1 (required): exact odd core over Q (symbolic (h,g,s)), 22 monomial pivots as guards, 4 zero columns,
  6x6 core N; rank C <= 26 identity; K45 (N independent of the free coordinates); second engine at points.
- Item 2 (gate): E_T on a line through (23,26,11) mod 43 in 3 GB; then a plane.

## Log

- 2026-11-22 12:52 Setup. Temp files (msolve inputs, pickles > 2 MB) go to M70_TMP = the session scratchpad subdir `m70lane`
  (outside the repo; regenerable). Cores 4-7 via `swarm/sw run M70`.
- 2026-11-22 12:52 Plan for item 1 (exactness): base = M56's Q-model of M40's engine (CRT over 15 primes of 26 bits + check prime,
  `swarm/M56/m56_qmodel.py`; the model on which M65's exact results rest). Over Q (fmpq_mpoly): (a) forward elimination
  of C with the 22 monomial pivots, pivots and every removed content logged (K58); (b) four explicit kernel vectors of
  C, verified C k = 0 exactly (rank C <= 26 everywhere); (c) monomial-pivot reduction of the 28 even conditions to the
  5 unknowns (e3_1, e3_2, e3_3, e4_2, e4_4) and N composed with it (K45); (d) second engine: M16's full Jacobian at
  F_p-rational jets (t16 type), CORE10 through nr2 = -e3_3 - 2s, ni2 = -e3_1.
  Structure seen in the prior check's pattern (`prior/odd_structure_p65521.txt`): level-8 odd columns occur only in the
  stage-9 rows 19, 20, 23 with constant/parameter entries; o8_0 is a zero column; so three kernel vectors of C are
  level-8 vectors with parameter coefficients, the fourth starts at o7_4.
- 2026-11-22 12:58 Q-model rebuilt (`qmodel.py`, 66 s, 16 primes of 26 bits, check prime 67108661): equal entry by entry to M56's
  stored pickle; canonical sha256 88ab5152...eafc1 (`runs/qmodel.txt`). Denominators only 2, 3, 5: every prime >= 7 is
  a prime of good reduction for the model's coefficients. 28 even conditions (14443 terms), odd matrix 34306 terms.
- 2026-11-22 12:58 **Item 1 (a), exact (on the Q-model):** `oddcore_q.py` (24 s, fmpz_mpoly, fraction free, rows scaled to Z),
  log `runs/oddcore_q.txt`, summary `runs/oddcore_q.json`, N in $M70_TMP/oddcore_q.pkl. 22 pivots, each an integer
  times h^a s^b (g never occurs; a <= 6, b <= 4); every removed content is an integer or a monomial in h, s. The C
  columns o7_4, o8_0, o8_4, o8_5 are identically zero on the 6 rows without pivot (12, 16, 18, 21, 22, 27). Hence on
  h s != 0: rank C = 22 + rank C' and rank M = 22 + rank N, Pi = (dP, du11)(ker N); and rank C <= 26 EVERYWHERE (the
  27-minors vanish on the dense set h s != 0, so identically: a polynomial identity in the jet and (h, g, s)).
  Sizes of N over Z equal the prior check's mod-p sizes (up to one cancellation mod p); coefficients <= 45 bits.
  N before any even substitution contains e7_4 (rows 21, 22, columns Pp, q11): K45 needs the even reduction.
- 2026-11-22 13:02 **Item 1 (b), exact, independent of (a):** `rankC_cert.py` (0.2 s), log `runs/rankC_cert.txt`. Four explicit
  kernel vectors of C, verified C k = 0 on all 28 rows over Q[jet, h, g, s]. Structure (read off the Q-model, checked):
  the level 7-8 odd columns occur only in rows 10, 11, 14, 19-26; o8_0 in none (zero column); level 8 only in rows
  19, 20, 23, with entries B8 = [[-12, -12/5, 0, 0, 336(h+s)], [0, -24, -40, 0, -3360(h+s)], [0, 0, -20, -420,
  1680(h+s)]] (rank 3 everywhere: the o8_1..o8_3 minor is -5760); the other eight rows touching level 7 have
  parameter-only entries on o7_0..o7_4 (A7, 8 x 5, rank 4 over Q(h,g,s)) with kernel x = (2h+s, s, 6s, -20s, 6s).
  Kernel of C: e(o8_0), ker B8 = <(-7, 35, -21, 1, 0), (84(h+s), -280(h+s), 84(h+s), 0, 1)> (level 8), and x extended
  by a level-8 solution y (jet dependent, 6 terms). So rank C <= 26 at EVERY jet and every (h, g, s), and why: the odd
  analogue of K45's free even directions (3 at level 8, 1 at level 7; even: 4 + 1).
- 2026-11-22 13:07 **Item 1 (c), exact (on the Q-model):** `evencore_q.py` (10 s; log `runs/evencore_q.txt`): the 28 even
  conditions reduce with 23 monomial pivots (integer x h^a g^b s^c: 9 constants, then s, s^2, hs, ..., h^6 g^3 s^4;
  g occurs in three) to EC9 = 5 equations in (e3_1, e3_2, e3_3, e4_2, e4_4), 683-12490 terms, jet degrees 5-9,
  (h,g,s)-degrees <= 17, coefficients <= 44 bits; free (in no equation): e7_4, e8_0, e8_2, e8_5, e8_6 (as at slices).
  `evencore_q.py --compose` (19 s; `runs/Ncompose_q.txt`): N composed with the substitution, rows scaled by monomials:
  **only the 5 core unknowns and (h, g, s) occur: K45 closed exactly on h g s != 0** (N on the invariant locus is a
  function of the levels-3/4 core coordinates; E_T is a union of whole 5-dimensional free families). Composed N:
  entry jet degrees row 18: 3,3,4,1,4,4 ... row 21: 8,8,9,6,9,9; terms 5-13810; (h,g,s)-degrees <= 18.
  Bad primes of all reductions (pivots, removed integer contents, row scales): {2, 3, 5, 7} only
  (`runs/cores_summary.txt`): the cores reduce correctly mod every p >= 11, 37, 43, 53 included (the prior check's
  "53 bad" came from mod-p arithmetic without content removal). sha256: EC9 a9099964..., composed N 88922cc7...
- 2026-11-22 13:14 **Item 1 (d), cross-checks (CLAIM, mod p; second engines):** `crosscheck.py`, logs `runs/crosscheck_p{37,43,53,65521}.txt`.
  14 slices, 95 Galois orbits, at 37, 43, 53, 65521 (incl. the E_T points (23,26,11) mod 43 and (1,3,39) mod 53 and 11
  H points of the prior census): (i) EC9's jets = CORE10's stage-9 jets (equal characteristic polynomials of
  nr2 + 7 ni2, degrees 534-536) through **nr2 = q/2 = -e3_3 - 2hs**, ni2 = -e3_1 (q = 2 u2_200 = -2 e3_3 - 4hs exactly
  in the Q-model; M40's result.md writes -e3_3 - 2s, which is its value at h = 1, where it was checked); (ii) rank C',
  rank N, "v in Pi" from the composed N agree with M40's full 28 x 32 M at every orbit, free coordinates at two random
  values each (rank C = 22 + rank C', rank M - rank C = rank N - rank C'); (iii) M16's full bilinear Jacobian
  (t16 method, no kernel coordinates) at all 25 F_p-rational jets: dim Pi and "v in Pi" equal to N's (both E_T
  points: dim Pi = 1, v in Pi; the H points: dim Pi = 1, v not in Pi). Where M40's slice reduction has other unknowns
  ((2,13,10) mod 43) the jet is built by EC9's own substitution and all 28 even conditions are checked at it.
  Note: v = (q + 4hs, -q + (g - 4h)s) = (-2 e3_3, 2 e3_3 + g s) in the core unknowns.
- 2026-11-22 13:23 **Item 2, line control, kernel form (EC9 + N, DRL):** `et_line2.py 43 23,26,0 0,0,1 --variant ker`
  (s-line (23, 26, t) through the E_T point t = 11): 12 equations in 11 unknowns (5 jet, 4 w, t, z), terms 128-3307,
  degrees 8-17. msolve (2 threads, 3 GB): F4 reached degree 12 (matrices 80k x 270k, 150 s per step) and died at
  degree 13 (6942 pairs) at the 3 GB cap after about 7 min CPU (`runs/etl_ker_23_26_t_p43.txt`, log in M70_TMP).
  Wall measured; same as the prior check's reduce_ff form. Observation: on the s-line the top forms of N's entries
  are pure powers of t (total degree = t-degree): the monomial pivots load s; jets need weights.
- 2026-11-22 13:27 Weighted order (K70) for the line: no weight vector with jets in 1..5, t in 1..3 puts every unknown in a
  weighted top form (cover rule of M60); under the physical weights (level-3 jets 2, level-4 3, w 3/4, t 1) the top
  forms involve only e3_3 and t. Kummer weights also multiply vdim by prod w (about 3e4 for the best candidates), so a
  line WITH a solution (the control) is out of reach in solve mode at such weights (M60's experience). Scripts:
  `et_line2.py --wsearch`, M70_TMP/wneed.py (ad hoc).
- 2026-11-22 13:27 Started `et_newton.py` (F4-free route of the brief): Newton lifting of E_T's branch through a known F_p-point in
  F_p[[h - h0]] on the square system (EC9 + kernel, 11 x 11), then a relation Q(h, g + c s) = 0 by linear algebra:
  gives the degree of the branch's curve over the h-line = its number of points on a plane h = const.
- 2026-11-22 13:35 **Newton route (CLAIM, exact mod 43, one prime):** `et_newton.py 43 23,26,11 8192 7 --total ...`
  (`runs/etnewton_p43_23_26_11.txt`): the 11 x 11 Jacobian of the square E_T system (EC9 + N [w; v] = 0 in
  (jet, w, g, s), h the parameter) has rank 11 at the F_43-rational E_T jet over (23, 26, 11): **E_T is a smooth curve
  there, transversal to h = 23** (Hensel; the mod-p analogue of M65's Krawczyk point). The branch was lifted to
  t-adic precision 8192 in 16 s (residual 0 mod t^8192). **No polynomial relation Q(h, g + 7s) of total degree <= 125**
  vanishes on it: the component of pi(E_T) through this point has degree >= 126, so a plane meets it in >= 126 points
  (over F_43-bar). Finder control: a random curve of total degree 120 mod 43, its branch lifted the same way: nullity 0
  at degree 119, 1 at 120 (`--selftest 120`). So E_T is not a low-degree curve; this is why every F4 form is heavy.
- 2026-11-22 13:35 Chart form (w3 by row 18, DRL, 2 threads): still at F4 degree 11 with 5300 basis elements after 21 min CPU,
  2.1 GB (slower than the kernel form); left to its 900 s wall timeout.
- 2026-11-22 13:39 Orchestrator (13:3x): the cluster limit is lifted; requests as the work needs them, each well-formed (a
  formulation measured locally and known to start). MISSION.md updated accordingly.
- 2026-11-22 13:39 Chart form on the s-line mod 43: SIGSEGV at 2.7 GB after 825 s, F4 degree 14 (matrix 64785 x 96510)
  (`runs/etl_chart_23_26_t_p43.txt`). So DRL kernel form dies at degree 13, chart form at degree 14 (3 GB).
- 2026-11-22 13:39 **Second prime:** Newton at (1, 3, 39) mod 53 (`runs/etnewton_p53_1_3_39.txt`): Jacobian rank 11 (smooth,
  transversal), branch to t^8192, no relation of total degree <= 125: degree >= 126 there too (CLAIM, two primes).
- 2026-11-22 13:39 Cluster generator `cluster/gen_targets.sh OUT L43 L31 P43 P31` (builds the cores from git, 3 min, then writes
  the E_T targets; tested locally, all four targets lint clean; sha256 in NOTES below when submitted).
- 2026-11-22 13:42 **h = 0 chart (exact over Z on the Q-model; `h0_chart.py`, `runs/h0_chart.txt`, 5 s):** at h = 0 the even
  conditions reduce with 17 monomial pivots (integer x g^a s^b) to 11 equations in 10 unknowns (e3_1, e3_2, e3_3,
  e4_2, e4_3, e4_4, e5_3, e5_4, e6_4, e6_5), 34-1692 terms; free: e7_4, e7_5, e8_0, e8_2, e8_5, e8_6 (six, one more
  than generic). Overdetermined by one: the jets exist over a curve C0 of the (g, s)-plane (M64's count 11/10).
  Odd at h = 0: 16 pivots (integer x s^b; no g), 12 rows x 11 columns left (C0' = 9 columns o3_0, o3_2, o3_3, o4_2,
  o4_3, o5_3, o5_4, o6_3, o6_4; Pp, q11), zero columns o7_4, o7_5, o8_0, o8_4, o8_5. So rank C <= 25 at h = 0, and
  dim Pi = 2 - (rank N0 - rank C0'). **K45 fails at h = 0:** N0 composed with the h = 0 substitution depends on the
  free coordinate e7_5 (`h0_rigid.py`). Counts: non-rigid jets at h = 0 = 24 equations in 24 unknowns (finitely many,
  e7_5 included); E_T at h = 0 ("ET0") = 24 equations in 23 unknowns: expected EMPTY. If ET0 is inconsistent, M40
  Theorem 2 (no hypothesis on h) gives (AX)(i) on the guard plane h0 = 0 at stage 10 (fact 344bb284 open).
  Running: `h0_rigid.py 65521 --solve ET0` (msolve -g 1, 3 GB); `h0_line.py 101 3,0 0,1` (C0 on a line; slow).
- 2026-11-22 13:44 Registered cluster requests (README `cluster/README.md`, generator `cluster/gen_targets.sh`, tested from
  scratch: cores rebuilt with the same sha256, targets lint clean): **ET_LINES** (L43 control, L31 generic),
  **ET_PLANES** (P43 with control (26, 11) via -e 10; P31 solve), **ET_H0** (h = 0: ET0 at 65521, 65519, control).
  Pending answers. Follow-up when P31 answers: stage 10 at every E_T orbit of the plane (M40's ext10 at the full jet
  built by EC9's substitution, as in `crosscheck.py`'s fullpt); when ET_H0 answers [1]: cross-check by a second engine
  (e.g. M40's own h = 0 slice reduction at census points) before any claim on 344bb284.
- 2026-11-22 13:44 h = 0 even core on the line (3, t) of the (g, s)-plane mod 101 (`h0_line.py`): no answer in 300 s (msolve,
  1.9 GB): C0 has many points per line (high degree), as M31's H9i (5.5 h) suggested.
- 2026-11-22 13:46 Plane h = 23 mod 43, kernel form, local (3 GB, 2 threads): SIGSEGV at 2.7 GB after 436 s, F4 degree 14
  (matrices 122857 x 541853) (`runs/etp_ker_h23_p43.txt`). result.md written (draft; final after ET0).
- 2026-11-22 13:48 Generator from scratch (`gentest3`): Q-model, cores and targets rebuilt with identical sha256 (L43 875a304b,
  P31 5ec5e1a6, h0_ET0_p65519 32e6c2d8): the cluster generator is reproducible.
- 2026-11-22 13:48 Started `h0_census.py 31` (all 900 points of F_31^2 with g s != 0 at h = 0, three shares, about 2 s per point):
  C0's F_31-points, and at each jet rank C0', rank N0 (three random e7_5), v in Pi, and M40's full M at rational jets
  (control for ET_H0 and a second evaluation of the h = 0 chart). Logs `runs/h0_census_p31*.jsonl`.
- 2026-11-22 13:49 h = 0 census mod 31, first hits: (g, s) = (2, 19), (21, 17): one F_31-rational jet each; rank C0' = 9,
  rank N0 = 11 (dim Pi = 0) at three random e7_5; M40's full M at the same jet: rank C = 25, rank M = 27, dim Pi = 0,
  agreeing with N0; the engine's 28 even conditions hold at the jet. (Census running.) result.md: degree statements
  made precise (a general plane meets E_T in >= 126 points; for h = c only Dh + Dl >= 126, max >= 45).
- 2026-11-22 13:49 Orchestrator submitted all seven targets (JOBS.md SUB 13:48): 30083787 L43, 30083788 L31, 30083789 P43,
  30083790 P31, 30083791 ET0 65521, 30083792 ET0 65519, 30083793 control 65521 (outputs out/M70/ET_LINES/<L>,
  ET_PLANES/<P>, ET_H0/<p65521, p65519, ctl65521>). Pending.
- 2026-11-22 13:51 ET0 (h = 0, 65521, -g 1, 1 thread, 3 GB): SIGSEGV after 536 s at F4 degree 9 (16232 basis elements,
  matrices 47061 x 227844) (`runs/h0_ET0_p65521.txt`). Starts; cluster job 30083791 runs it.
- 2026-11-22 14:03 **h = 0 census mod 31 done** (900 points): 26 C0-points, one F_31-rational jet each; all rigid (rank C0' = 9,
  rank N0 = 11 at three e7_5), none in E_T; M40's full M agrees at all 26 (rank C = 25, dim Pi = 0); engine's even
  conditions hold at every jet. CLAIM (one prime, census). result.md Sec. 4 and the case table updated. Lane stops.
