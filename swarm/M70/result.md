Last updated 2026-11-22 14:03 by lane M70 (Claude Opus 5.5)

# M70 result: the exact odd core, the size of E_T, and the guard plane h = 0

Exploration lane (brief `MISSION.md`; prior-art check `PRIOR_ART.md`). Evidence words of `rules/COMMON.md`; nothing
here is refereed. Every computation runs on M56's Q-model of M40's engine (rebuilt here, `qmodel.py`, equal entry by
entry to M56's stored model; canonical sha256 88ab5152...eafc1): "exact" means exact relative to that model, the base of
the refereed results of M56 and M65. Logs in `runs/`; large intermediate files (pickles) are regenerated from git in
about 3 minutes (`cluster/gen_targets.sh`, or the four scripts in the order of Sec. 1).

## 0. Answer in brief

1. **Item 1 (required), exact.** The linearised odd matrix M = [C | c_P | c_u] (28 x 32) has, with (h, g, s)
   symbolic over Z:
   - **rank C <= 26 at every jet and every (h, g, s)**, by four explicit kernel vectors verified as C k = 0 over
     Q[jet, h, g, s] (`rankC_cert.py`). They are the odd analogue of K45's free even directions: e(o8_0) (a zero
     column), two level-8 vectors spanning ker B8 (B8 = the constant/(h+s) block of the three stage-9 rows that see
     level 8; rank 3 everywhere), and one level-7 vector x = (2h + s, s, 6s, -20s, 6s) on (o7_0..o7_4), killed by all
     eight other rows that see level 7, extended by a level-8 correction. Even: 4 + 1 free directions; odd: 3 + 1.
     This closes the identity half of M56's gap (fact b7c9bea6: "ker S = Pi needs rank C = 26"; the lower bound 26
     holds at generic jets, mod p).
   - **the odd core N** (6 x 6): 22 pivots, each an integer times h^a s^b (no g; a <= 6, b <= 4), every removed
     content an integer or a monomial in h, s (`oddcore_q.py`). So on h s != 0: rank C = 22 + rank C',
     rank M = 22 + rank N, **Pi(y) = (dP, du11)(ker N(y))**; rows 12, 16, 18 (stage 8), 21, 22, 27 (stage 9), columns
     o3_0, o3_2, o3_3, o4_2, Pp, q11; the C columns o7_4, o8_0, o8_4, o8_5 vanish identically on these rows.
   - **the even core EC9**: the 28 even stage-9 conditions reduce with 23 pivots, each an integer times h^a g^b s^c,
     to 5 equations in (e3_1, e3_2, e3_3, e4_2, e4_4) (683-12490 terms, jet degree 5-9; `evencore_q.py`), the
     CORE10-type core of M40's engine; free: e7_4, e8_0, e8_2, e8_5, e8_6.
   - **K45 closed on h g s != 0**: N composed with EC9's substitution contains only the five core unknowns and
     (h, g, s) (`evencore_q.py --compose`): on the invariant locus Pi is a function of the 3-jet and 4-jet core, so E_T
     is a union of whole 5-dimensional free families. (At h = 0 this fails: Sec. 4.)
   - bad primes of all these reductions: {2, 3, 5, 7}; the cores reduce correctly mod every p >= 11 (37, 43, 53
     included; the prior check's "53 is bad" was an artefact of mod-p arithmetic without content removal).
   - v = (q + 4hs, -q + (g - 4h)s) = (-2 e3_3, 2 e3_3 + g s), since q = 2 u2_200 = -2 e3_3 - 4hs exactly in the model.
   Second engines (CLAIM, mod p, 14 slices at 37, 43, 53, 65521, 95 Galois orbits, both known E_T points and 11 H
   points; `crosscheck.py`): EC9's jets = CORE10's stage-9 jets (equal characteristic polynomials of nr2 + 7 ni2)
   through **nr2 = q/2 = -e3_3 - 2hs** (M40's text has -e3_3 - 2s, its value at h = 1 where it was checked),
   ni2 = -e3_1; rank C', rank N and "v in Pi" from N agree with M40's full M (free coordinates random) at every orbit
   and with M16's full bilinear Jacobian (no kernel coordinates) at all 25 F_p-rational jets.
2. **Item 2 (gate): E_T is a curve of high degree; no local F4 form computes it on a line.** Measured walls (3 GB):
   kernel form on the s-line (23, 26, t) mod 43 dies at F4 degree 13; the chart form (w3 by row 18) at degree 14; the
   plane h = 23 mod 43 (12 x 12, up to 19243 terms, degree <= 21) at degree 14 (matrices 123k x 542k); weighted orders are blocked
   (no weights put every unknown into a weighted top form; Kummer weights multiply vdim by about 3e4). **F4-free
   route (new, CLAIM at two primes):** at the E_T points (23, 26, 11) mod 43 and (1, 3, 39) mod 53 the 11 x 11
   Jacobian of the square E_T system has full rank: E_T is a smooth curve there, transversal to the planes h = const
   (the mod-p analogue of M65's Krawczyk point); Newton lifting gives its branch to t-adic precision 8192 in 16-60 s;
   **no polynomial relation Q(h, g + 7s) of total degree <= 125 vanishes on either branch** (controlled: a random
   curve of degree 120 is found exactly). So each of these components of pi(E_T) has degree >= 126, and **a general plane
   meets E_T in at least 126 points** (for the planes h = c only Dh + Dl >= 126 and max(Dh, Dl) >= 45 are shown): E_T is computable in principle but not small, which is why every F4 form is
   heavy. Gate (a) fails locally in every F4 formulation tried; with the cluster now free, three requests are filed
   (`cluster/README.md`): ET_LINES (the line control at cluster scale), ET_PLANES (h = 23 mod 43 with its control;
   h = 1 mod 2^31 - 1, all E_T points, then stage 10 at each), ET_H0 (below). Items 3-4: Sec. 5-6 (assessment only).
3. **The guard plane h0 = 0 (new; Sec. 4).** At h = 0 the exact chart (pivots integer x g^a s^b) leaves the even
   system overdetermined by one (11 equations in 10 unknowns: jets only over a curve C0 of the (g, s)-plane) and a
   12 x 11 odd core N0 (rank C <= 25 there), which depends on the free coordinate e7_5 (K45 fails at h = 0). E_T at
   h = 0 is then 24 equations in 23 unknowns, expected empty; if so, **M40 Theorem 2 alone gives (AX)(i) on h0 = 0 at
   stage 10** (open fact 344bb284), because Theorem 2 has no hypothesis on h. Local F4 did not finish (Sec. 4); the
   request ET_H0 asks for this system at two primes with a control.

## 1. Item 1: the exact odd core (files and commands)

Pipeline (each step reads the previous one's pickle in `$M70_TMP`): `qmodel.py 15 4` (66 s; `runs/qmodel.txt`) ->
`oddcore_q.py` (24 s; `runs/oddcore_q.txt`, `runs/oddcore_q.json`) -> `evencore_q.py` (10 s; `runs/evencore_q.txt`) ->
`evencore_q.py --compose` (19 s; `runs/Ncompose_q.txt`) -> `cores_summary.py` (`runs/cores_summary.txt`,
`runs/cores_summary.json`: pivots, bad primes, sha256 of EC9 a9099964... and of the composed N 88922cc7...).
`rankC_cert.py` (0.2 s; `runs/rankC_cert.txt`) is independent of the eliminations (reads the Q-model's C directly).

**1.1 rank C <= 26 (exact; everywhere).** Rows touching odd levels 7-8: 10, 11, 14, 19-26. Level 8 occurs only in rows
19, 20, 23, with B8 = [[-12, -12/5, 0, 0, 336(h+s)], [0, -24, -40, 0, -3360(h+s)], [0, 0, -20, -420, 1680(h+s)]] on
o8_1..o8_5 (o8_1..o8_3 minor -5760: rank 3 for all (h, g, s)); o8_0 occurs in no row. The other eight rows that see
level 7 (10, 11, 14, 21, 22, 24, 25, 26) have parameter-only entries on o7_0..o7_4:

    A7 = [[0,0,-10,-3,0], [0,0,0,-18,-60], [0,60,0,0,-10], [960s, 0, 20(g+4h), 6(g+32h+8s), 240h], [0,0,60,18,0],
          [-960s, -480h, 0, 6(g+12h), 20(g+32h+8s)], [0,0,0,54,180], [0,0,0,-48s,-160s]],

of rank 4 over Q(h, g, s) with kernel x = (2h + s, s, 6s, -20s, 6s). Argument: if rank B8 = 3 (always), dim ker C >= 1
(o8_0) + 2 (ker B8) + 1 (x with a level-8 solution y of B8 y = -J7 x); at h = s = 0, x = 0 but rank A7 <= 4 still
(its 5 x 5 minors vanish identically). The four vectors are checked as C k = 0 on all 28 rows over Q[jet, h, g, s].
That rank C = 26 generically: rank 26 at a random point mod 1000003 (a non-zero 26-minor).

**1.2 The odd core (exact; on h s != 0).** Pivot columns in order: o3_1 (4), o4_1 (-4), o4_3 (48h), o4_0 (384hs),
o5_1, o5_2 (hs), o5_4 (h^2 s), o5_0 (h^2 s^2), o6_1 (h^2 s^2), o6_4 (h^3 s^2), o6_2, o5_3 (h^3 s), o6_0 (h^4 s^3), o7_3,
o6_3 (h^5 s^2), o7_5, o7_1, o7_2 (h^6 s^3), o7_0, o8_3, o8_2, o8_1 (h^6 s^4) (integers in `runs/oddcore_q.txt`). The
6 x 6 core N in the 24 even coordinates of levels 3-7 has 5-22531 terms per entry (coefficients <= 45 bits); composed
with EC9 (rows times monomials) 5-13810 terms, jet degree by row: 12: 6,6,7,4,7,7; 16: 5,5,6,3,6,6; 18: 3,3,4,1,4,4;
21: 8,8,9,6,9,9; 22: 7,7,8,5,8,8; 27: 6,6,7,4,7,7; (h, g, s)-degrees <= 18.

**1.3 Why these columns survive (understanding; exact counts, heuristic reading).** Per level, kernel coordinates
(even + odd) number L + 5; per stage, conditions number C(L-2, 2), odd ones 1, 1, 4, 4, 9, 9 at stages 4-9. Each stage's
rows meet the top level L-1 with constant or parameter entries and lower levels with monomial entries; pivoting along
this staircase consumes every odd coordinate of levels 5-6, five of six at level 7, three of six at level 8, three of
four at level 4 and one of four at level 3. The same holds in the even sector:

| level | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|
| even: pivoted / core / free | 1 / 3 / 0 | 3 / 2 / 0 | 5 / 0 / 0 | 6 / 0 / 0 | 5 / 0 / 1 | 3 / 0 / 4 |
| odd: pivoted / core / free | 1 / 3 / 0 | 3 / 1 / 0 | 5 / 0 / 0 | 5 / 0 / 0 | 5 / 0 / 1 | 3 / 0 / 3 |

So both sectors have their unknowns at levels 3-4 (even 5 = CORE10's (s1, s2, nr2, nr3, ni2); odd 4) and their free
directions at levels 7-8 (even 5, odd 4): the low levels are under-determined by the few early conditions, the top
levels by the 2-jet top blocks. Which level-3/4 coordinates survive is a pivot choice; their number is not. The core
rows are those whose top entries are jet dependent at the stage (rows 12, 16, 18, 21, 22, 27), two triples at stages
8 and 9 of the z-exponent filtration of M63.

**1.4 Graph-ready statements (for the orchestrator).**
- (S1) rank C(y) <= 26 for every jet y and every (h, g, s); four explicit kernel vectors (exact, on the Q-model;
  `rankC_cert.py`). With rank 26 at a generic point (mod p): the M56 REVIEW verdict 2 gap is closed.
- (S2) On h s != 0: Pi(y) = (dP, du11)(ker N(y)) with N the 6 x 6 odd core; rank M = 22 + rank N (exact).
- (S3) On h g s != 0: EC9 (5 equations, 23 monomial pivots) describes the invariant stage-9 jets up to the free
  family (e7_4, e8_0, e8_2, e8_5, e8_6); N on the invariant locus depends only on (e3_1, e3_2, e3_3, e4_2, e4_4) and
  (h, g, s): K45 closed for Pi (exact). Cross-checks: CLAIM (Sec. 0, item 1).
- Correction for the record: q/2 = nr2 = -e3_3 - 2hs (M40 `result.md` Sec. 2 has -2s).

## 2. Item 2: E_T on lines and planes (the gate)

The kernel form (`et_line2.py`): unknowns w (4) of C', the EC9 core, the line/plane parameters, a guard variable;
equations EC9 and N [w; v] = 0 (6), guard z (h g s on the line) - 1. A solution is a point of E_T where rank C' = 4.

**2.1 Measured walls (msolve 0.11, DRL, 2 threads, 3 GB).**

| formulation | system | outcome | file |
|---|---|---|---|
| kernel form, s-line (23, 26, t) mod 43 | 12 x 11, terms 128-3307, degree <= 17 | SIGSEGV at the cap; F4 degree 12 done (matrices 80k x 270k, 150 s per step), died at degree 13 (6942 pairs); 7 min CPU | `runs/etl_ker_23_26_t_p43.txt` |
| chart form (w3 by row 18), same line | 11 x 10, degree <= 21 | SIGSEGV at 2.7 GB after 825 s, F4 degree 14 (64785 x 96510) | `runs/etl_chart_23_26_t_p43.txt` |
| kernel form, plane h = 23 mod 43 | 12 x 12, up to 19243 terms, degree <= 21 | SIGSEGV at 2.7 GB after 436 s; F4 degree 13 done (28k x 129k), died in degree 14 (122857 x 541853, 4112 basis elements) | `runs/etp_ker_h23_p43.txt` |
| weighted (Kummer) | - | no weight vector (jets 1..5 or 1..6, t 1..3, w individually) puts every unknown in a weighted top form; under physical weights the top forms involve only e3_3 and t; and vdim grows by prod w (about 3e4), so a line WITH a solution is out of reach (M60's experience) | `et_line2.py --wsearch` |
| prior check: reduce_ff kernel form | plane 6 GB, line 3 GB | SIGSEGV (671 s; 341-403 s) | `PRIOR_ART.md` T4 |
| determinantal (two bordered 5 x 5 minors) | jet degree about 33 per minor | not built: far larger than the kernel form | - |

**2.2 The F4-free route: Newton lifting along E_T (CLAIM, exact mod p, two primes).** `et_newton.py p h0,g0,s0 K c`:
the square system (EC9, N [w; v] = 0) in X = (5 jets, 4 w, g, s) with h = h0 + t; start at an F_p-rational E_T jet
(rank C' = 4, w from N); 280 polynomials (EC9, N and all their first derivatives, 546245 terms) evaluated on truncated
series; Newton doubles the precision.
- (23, 26, 11) mod 43: Jacobian rank 11; branch to t^8192 in 16 s (residual 0); no relation of total degree <= 125
  between h and g + 7s (`runs/etnewton_p43_23_26_11.txt`).
- (1, 3, 39) mod 53: the same (Jacobian rank 11; precision 8192 in 59 s; no relation of degree <= 125;
  `runs/etnewton_p53_1_3_39.txt`).
- Control of the relation finder (`--selftest 120`): a random curve of total degree 120 mod 43, its branch lifted the
  same way: nullity 0 at degree 119, 1 at 120.
Reading: E_T is locally a smooth curve, transversal to h = const, at both points (a mod-p certificate of the
dimension statement, like M65's over R); the component through each point has degree >= 126 in (h, g, s)-space, so
E_T meets a general plane in >= 126 points (over F_p-bar). For the pencil h = c the relation's bidegree (Dh, Dl)
satisfies Dh + Dl >= 126 and, by the bidegree test (D, D) <= (44, 44) at 43, max(Dh, Dl) >= 45; Dl (the count on
h = c) is not bounded separately. E_T on a general plane is therefore a zero-dimensional system of degree
>= 126: no quick local route exists, and the plane is a
cluster-scale F4 problem (ET_PLANES).

**2.3 Gate.** (a) fails locally in every F4 formulation tried; (b) was measured anyway (2.1). With the user's lifted
cluster limit (orchestrator, 13:3x) the line control, both planes and the h = 0 system are requested
(`cluster/README.md`); submitted 22 Nov 13:48 as jobs 30083787 (L43), 30083788 (L31), 30083789 (P43),
30083790 (P31), 30083791-30083793 (ET_H0: ET0 at 65521, 65519; control) (`rounds/R10/JOBS.md`); the answers were not
in when this lane stopped.

## 3. What would decide (i) on a plane once ET_PLANES answers (instructions for a successor)

P31's msolve parametrisation gives every E_T jet over h = 1 mod 2147483647 as Galois orbits (core coordinates, g, s).
At each orbit: build the full stage-9 jet by EC9's substitution (`crosscheck.py`, function fullpt: the eliminated
coordinates from the core, free ones random), then M40's pointwise stage-10 test (`swarm/M40/m40_ext10.py`): rank A
= 7 and rank [A | b] = 8 means the jet does not extend. For orbits whose (g, s) is not F_p-rational the stage-10 build
must carry (g, s) as symbolic parameters (`Model(p, 10).build(1, 0, 0, params={'pg': (0,1,0), 'ps': (0,0,1)})`),
evaluated in the orbit's field. If no orbit extends: (i) on the plane h = 1 mod p at stage 10, off g s = 0 (the first
stage-10 plane, K63), by Theorem 2 (every stage-10 jet's truncation is in E_T). P43's answer is the control of the
formulation (its (g, s)-points must include (26, 11)).

## 4. The guard plane h = 0 (new)

`h0_chart.py` (exact on the Q-model, 5 s; `runs/h0_chart.txt`): at h = 0 the h-pivots vanish, and the monomial-pivot
reductions in (g, s) give:
- even: 17 pivots (integer x g^a s^b), 11 equations in the 10 unknowns e3_1, e3_2, e3_3, e4_2, e4_3, e4_4, e5_3, e5_4,
  e6_4, e6_5 (34-1692 terms, jet degree 3-8, (g, s)-degree <= 11), free e7_4, e7_5, e8_0, e8_2, e8_5, e8_6 (six):
  overdetermined by one, the jets exist only over a curve C0 of the (g, s)-plane (M64's count 11/10);
- odd: 16 pivots (integer x s^b; no g), 12 rows x 11 columns left (C0' on o3_0, o3_2, o3_3, o4_2, o4_3, o5_3, o5_4,
  o6_3, o6_4; Pp, q11), zero columns o7_4, o7_5, o8_0, o8_4, o8_5: rank C <= 25 at h = 0, dim Pi = 2 - (rank N0 -
  rank C0');
- K45 fails at h = 0: N0 composed with the h = 0 substitution depends on the free coordinate e7_5 (`h0_rigid.py`);
- bad primes {2, 3, 5, 7}.
Counts (heuristic until computed): non-rigid jets (Pi != 0) = 24 equations in 24 unknowns (finitely many, e7_5
included); E_T at h = 0 ("ET0": the even core, N0 [w; v] = 0, guard g s) = 24 equations in 23 unknowns, expected
EMPTY. **If ET0 is inconsistent, (AX)(i) holds on h0 = 0 at stage 10** by M40 Theorem 2 (ACCEPTED; no hypothesis on
h) and Corollary 2.1 (a) (s != 0 gives v != 0). Local: the h = 0 even core on one line of the (g, s)-plane mod 101 did
not finish in 300 s (`h0_line.py`; C0 has many points per line); ET0 mod 65521 (msolve -g 1, one thread, 3 GB):
SIGSEGV after 536 s at F4 degree 9 (basis 16232 elements, matrices 47061 x 227844) (`runs/h0_ET0_p65521.txt`): the
formulation starts; it needs the cluster.
Requested: ET_H0 (ET0 at 65521 and 65519, -g 1, with the even core alone as the consistency control; jobs
30083791-30083793).
**Census of the plane h = 0 mod 31** (`h0_census.py`, `runs/h0_census_p31_*.jsonl`, all 900 points with g s != 0;
CLAIM, one prime, evidence only): the even core has solutions at 26 points (one F_31-rational jet each: C0 has about
p points, a curve), at every one of them rank C0' = 9 and rank N0 = 11 for three random values of e7_5 (dim Pi = 0:
**every F_31-rational invariant stage-9 jet over h = 0 is transversally rigid**, so none is in E_T), and M40's full
28 x 32 matrix at the same jet (built by the h = 0 substitution, the engine's 28 even conditions checked at it) gives
rank C = 25, dim Pi = 0 at all 26, agreeing with N0. This is the K64-type control for ET_H0 (C0 is not empty) and
evidence for its expected [1]; it decides nothing beyond F_31-points (M41's census already has stage 10 there).

## 5. What this says about Z (the container), with its case table (K33)

Direction (proved, M40 Theorem 2): an invariant stage-10 jet over (h, g, s) truncates to a jet of E_T; so the failure
set F of (i) lies in pi(E_T) (h0 = 0 included), and (i) holds off pi(E_T) wherever g s != 0. E_T jet => nothing.

| case | what is known now | evidence |
|---|---|---|
| g s != 0, h != 0 (chart h g s != 0) | E_T = {EC9, rank [C' \| N v] <= rank C'}: an explicit determinantal curve in the 5 core unknowns; whole free families (K45 closed); locally smooth and transversal to h = const at both known points mod p; components of degree >= 126 | exact (structure); CLAIM (smoothness, degree bound; two primes) |
| rank C' < 4 | not examined (no jet with rank C' < 4 met at the 95 orbits checked); E_T's kernel form misses it by construction | open |
| h = 0 | own chart: E_T at h = 0 is 24 equations in 23 unknowns; K45 fails (e7_5 enters N0); all 26 F_31-rational jets over h = 0 are rigid (census); empty would give (i) on h0 = 0 | exact (chart); CLAIM (census, one prime); open (the decision: ET_H0) |
| s = 0 | outside (i) (Corollary 2.1 (b) is (ii-a)'s) | - |
| g = 0 | outside (AX) | - |
| the guard monomials of the reductions (h, g, s) | only h = 0 is a guard inside (i)'s domain (g s != 0 there) | exact |
| s -> 0, infinity on pi(E_T) | not examined; pi(E_T) has degree >= 126, so its ends are many | open |

Is pi(E_T) a computable curve? In principle yes (explicit equations, smooth points, transversal), in practice not
locally: degree >= 126 per component at two primes. (i) along it needs either the plane sections (ET_PLANES, then
pointwise stage 10) or E_T with h symbolic plus the stage-10 rows (a one-parameter F4 system of degree >= 126 in the
fibre: cluster scale at best).

## 6. Item 4 (exactness, assessment)

- Multimodular reconstruction of E_T's univariate representation over Q(h): the fibre degree is >= 126 (per component)
  and the h-degrees of the coefficients are at least of the same order (the plane-curve projection has total degree
  >= 126), so the representation has >= 126 x 126 rational coefficients per coordinate, each needing many primes:
  cluster scale, and it presupposes a plane solve that works at a 31-bit prime (ET_PLANES first).
- K65-type certificates on the curve: the support of a certificate for "E_T + stage 10 = [1]" on a curve of fibre
  degree >= 126 is far beyond the 981 x 981 local limit; not feasible without a smaller formulation.
- For Theorem 1 only (real points in D_ell): a certified one-parameter real enclosure of E_T(R) ∩ D_ell needs the real
  branches to be complete; with degree >= 126 (complex) the number of real branches is unknown; M65's walk followed one.
- What would be cheap: the Newton branch at a known point is exact mod p in seconds; stage 10 along a branch (the five
  functionals as power series) tests only a neighbourhood, not the curve.

## 7. What this says about the structure (graded)

- (exact) The odd sector has the same staircase as the even one: unknowns at levels 3-4 (odd 4, even 5), free
  directions at levels 7-8 (odd 4 = 3 + 1, even 5 = 4 + 1), monomial pivots in (h, s) (odd) and (h, g, s) (even). M40's
  6 x 6 core N is the odd analogue of CORE10, and E_T is a 2-condition determinantal locus on the 5-dimensional core.
- (exact) v = (-2 e3_3, 2 e3_3 + g s): the second-jet velocity is affine in one core unknown.
- (CLAIM, two primes) E_T is a smooth curve at its known points, transversal to h = const, of degree >= 126 per
  component (a general plane meets it in >= 126 points): the stage-9 mechanism fails on a large curve, not a small special one; (i) along E_T is a high-degree
  one-parameter problem.
- (heuristic) The guard plane h = 0 behaves differently: the free family grows to six, Pi depends on the free
  coordinate e7_5, and E_T at h = 0 is overdetermined by one (expected empty), unlike the generic chart where it is a
  curve: h0 = 0 may be the one place where Theorem 2 alone decides (i).

## 8. New ideas and observations not explained (for IDEAS.md)

- I-a (new): (i) on h0 = 0 by Theorem 2 alone: decide ET0 (24 x 23) mod two primes (ET_H0), then a second engine;
  if [1], fact 344bb284 gets its first all-(g, s) evidence. If not, its finitely many points are pointwise stage-10
  tests.
- I-b (new): Newton branches mod p as a degree probe for other exceptional loci (E_q of (ii-a), the curve C0 of
  h0 = 0, H's plane sections): seconds per branch, no F4; a structured Hermite-Padé solver would push the degree bound
  past 125 (the dense linear algebra is the limit: n ~ 8000 unknowns in 3 GB).
- I-c (new): stage 10 along an E_T branch: the five functionals F1..F5 composed with the Newton branch are power series;
  their t-adic valuations at the known points measure how close E_T comes to failing (cheap; not done).
- O-1 (observation): the relation degree of E_T's branch exceeds 125 at both primes although E_T is cut by two
  conditions on a 536-sheeted cover: unexplained how large it is (536 x something?).
- O-2: at h = 0 the odd core keeps 9 columns (vs 4 generically) and 12 rows (vs 6): the h-pivots carry half the odd
  staircase.
- O-3: M40's result.md has nr2 = -e3_3 - 2s; the model has -e3_3 - 2hs (agrees at h = 1 only).

## 9. Files

`qmodel.py`, `oddcore_q.py`, `rankC_cert.py`, `evencore_q.py`, `cores_summary.py`, `crosscheck.py` (item 1);
`et_line2.py` (E_T on lines/planes: kernel and chart forms, weight search, `--write` for the cluster), `et_newton.py`
(Newton branch, relation finder, self-test) (item 2); `h0_chart.py`, `h0_line.py`, `h0_rigid.py` (h = 0);
`cluster/gen_targets.sh`, `cluster/README.md` (requests ET_LINES, ET_PLANES, ET_H0). Logs: `runs/*.txt`, `runs/*.json`.
