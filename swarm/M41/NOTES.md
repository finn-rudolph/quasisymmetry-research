Last updated 2026-11-19 03:55 by M41 (Claude Opus 5.5)

# M41 notes: exceptional set of (AX)(i), (ii-a) by census over F_p

Status: FINISHED 19 Nov 03:55 (result.md). E_10 has no F_p-point at any tested prime: (ii-a) all F_p^2 at 25 primes,
special lines at 32 more; (i) all F_p^3 at 11 primes. Pending on the cluster: CEN3 (h0 = 0 over F_p-bar), CEN4.

## Plan (from MISSION.md, revised after PRIOR_ART.md)

1. Census tool on M31's raw exports over Q (`swarm/M31/runs/iia_L10.json`, `i3_L10.json`; untracked, local only;
   regenerated on the cluster by `mkexport.py`). Per prime: optional symbolic pre-elimination mod p with parameter
   pivots (guards), then per point: specialise, numeric-pivot elimination (points on guard loci), msolve per target.
   One output line per point; restart-safe slabs.
2. Positive control: (ii-b), stage 9 (`iib_L9.json`): (a) line g0 = -16 h0 at ~10 primes in 100-250 (eliminant +
   census); (b) full-plane census of (ii-b) stage 9 at one or two primes (the exceptional set is finite, on the line):
   a true two-parameter control.
3. (ii-a) census over F_p^2, stage 10: primes 29-61 locally (cheap), 67-251 on the cluster.
4. (i) census over F_p^3, stage 10, with a pre-eliminated core (target ~0.3 s per point); cluster.
5. Hits: re-run by the other route, then `qslib.engines.axis`, then Singular; line eliminant through the hit.

## Log
- 21:55 read rules, brief, prior art, panel, KNOWLEDGE K7/K8/K18-20/K24/K39/K40, bulletin.
- 22:00 `census.py` written and tested. Symbolic pre-elimination MOD p (lin_elim with parameter pivots) is cheap:
  (ii-a) 2-3 s, guards h0, g0, 16h0+g0 (+ p-specific extra guards, e.g. 5h0-g0 at 53); core 33 conditions in 8
  unknowns; a point costs 0.7-1.0 s (msolve 0.3-0.5 s per target). (i): 11 s, 116 MB, guards s0, h0, g0 only; core 25
  conditions in 5 unknowns (s1, nr2, nr3, ni2, ni3); a point costs about 0.2 s. On h0 = 0 (raw route or sub-core
  `--sub h0=0`): (ii-a) 7-11 s per point at p = 53 (4.5 s at 101), (i) 1.2 s. Core and raw routes agree on the tested
  points; at hits both are run automatically.
- Stage-9 calibration (deg9): (ii-a) vdim 338 at 5/5 generic points mod 53 (337 at (1,6) mod 101); (i) 536 at 3/4,
  535 at (1,6,1) (h0 = s0, known) mod 53. On h0 = 0 both parts are already decided at stage 9 at the tested points.
- `mkexport.py` regenerates M31's exports byte-identically (sha256 iia_L10 589e1d85a7eee1da, iib_L9 e33a5917ad3c6867;
  i3_L10 d098f96d8717556b). `line_elim.py`: eliminant on a line mod p (msolve -e). `ctrl_lines.py`: census of the
  (ii-b) line g0 = -16 h0 at stage 9 for all primes in a range. `run_local.py`: K local slabs.
- 22:14 cluster requests CEN1 ((ii-a) F_p^2 at 19 primes 67-157; (i) F_p^3 at 37-61) and CEN2 ((ii-a) lines h0 = 0,
  16h0+g0 = 0, g0 = h0, g0 = 3h0 at 32 primes 211-397): `cluster/README.md`, `cluster/census_job.sh`,
  `submit_census.sh`, `submit_lines.sh`. 22:16 ORCH: CEN1 submitted (29601857-82, sentinel 29601883; outputs
  ~/orcd/scratch/orch/out/M41/cen1/), CEN2 only h0 = 0 at 211-239 (29601884-89): 256-job cap per user (array tasks
  count); rest of CEN2 when CEN1 drains.
- POSITIVE CONTROL 1 (line): census of the (ii-b) stage-9 line g0 = -16 h0 at all 83 primes 101-599 (`ctrl_lines.py`,
  `runs/ctrl/iib_line_p*.txt`, `ctrl_stats.py`): hits at 37/83 primes (45 %; p = 1 mod 4: 53 %, p = 3 mod 4: 37 %),
  mean 1.08 hits per prime (Chebotarev: one Galois orbit, the degree-248 eliminant), always in pairs +-h0. Agrees with
  the checker's eliminant roots at 101, 103 (census only), 107, 109, 32009, 65521.
- POSITIVE CONTROL 2 (plane): census of (ii-b) at stage 9 over ALL of F_113^2 (12656 points, 9 min,
  `runs/ctrl/iib_plane_p113_L9.txt`): exactly two hits, (27, 20) and (86, 93), the F_113-points of the known finite
  exceptional set on 16 h0 + g0 = 0; nothing elsewhere (guard lines and h0 = 0 included). So the two-parameter census
  finds a K7-type finite set where it has F_p-points and gives no false hits at this prime.
- Line eliminants (ground truth) at 107: msolve -e with t last runs > 10 min and > 2.6 GB in my variables (the checker:
  6 min, 0.65 GB); rerun with the guard t != 0 (g0 != 0) saturated: running. `line_elim.py --pre 1` restricts the
  symbolic core (for s-lines of (i): (h0, g0) fixed, s0 = t).
- 22:23 control eliminant at 107 with the guard t != 0 saturated (`line_elim.py`, now default): degree 248, factors
  4, 4, 54, 58, 64, 64, no F_p-root (as the checker), 415 s, 1.4 GB (without the guard: > 10 min, > 2.6 GB).
  (`runs/ctrl/line_elim.json`).
- 22:23 (ii-a) census of ALL F_37^2 at stage 10 (1332 points, 2 x 21 min): NO HIT. deg9 at 54 sampled points: 338 at
  32, lower (329-337) at 22: p = 37 is partly degenerate for the stage-9 cover (degree drops at ~40 % of points;
  at 101 ~1/5). A drop at a random point does not hide a fixed algebraic E point except at finitely many primes.
- 22:25 `confirm.py` (legs A census raw route, B qslib.engines.axis, C Singular std from flint text) on the control
  hit (27, 20) mod 113: NOT / NOT (vdim 1) / NOT at all three legs; neighbour (27, 21): unit at all three.
- 22:30 STAGE-9 HITS OF (ii-a) ON h0 = 0 (in-system K7 control): census of (ii-a) at stage 9 on the line h0 = 0,
  p = 101 (running, 19 s per point): hits at g0 = 25 and 30 so far (one non-symmetric jet each, vdim 1; core and raw
  routes agree). At stage 10 both points are unit (nr2, ni2): the stage-9 exceptional points on h0 = 0 vanish at
  stage 10 (K7 pattern inside (ii-a)). Next: stage-9 eliminant on h0 = 0 (g0 symbolic, sub-core, `line_elim.py
  --pre 1`), then stage 10 with that eliminant appended as an equation = E_10 on h0 = 0 over F_p-bar.
- M40 runs a census of its condition (R) on the (ii-a) plane over F_53^2 and on the (i) plane h = 1 over F_53^2
  (`swarm/M40/runs/census_plane*`): an independent method; compare with my stage-10 censuses at 53.
- 22:35 s-line of (i) in M31 variables via the symbolic core ((3, 5, s0 = t), p = 53): msolve -e SIGSEGV at 2.85 GB
  after 468 s (as the prior art said for M27/M31 variables). DEAD locally; M25's par_pt.py is the light s-line form.
- 22:36 `line_elim.py --pre 1` now pre-eliminates on the line's fixed locus (sub-core), `--append JSON` appends a
  polynomial in t (a lower-stage eliminant), `--unit 1` runs only the unit test. `axis_line_test.py`: the same test
  with qslib.engines.axis (second engine). Running: stage-9 eliminant of (ii-a) on h0 = 0 (g0 = t) at p = 101.
- CEN2 fully submitted (ORCH 22:27): 29601884-89, 29602610-22, sentinel 29602623, outputs .../out/M41/cen2/.
- 22:50 POSITIVE CONTROL 1 complete: (ii-b) line census at ALL 143 primes 101-997: hits at 56 (39 %; p = 1 mod 4:
  41 %, p = 3 mod 4: 38 %), mean 0.98 hits per prime (Chebotarev: one Galois orbit), always +-h0 pairs. So a
  K7-type finite set of degree 248 shows F_p-points at ~40 % of the primes: k primes without hit miss one such
  orbit with probability ~0.6^k (0.6^19 = 6e-5, 0.6^7 = 0.03).
- 22:50 (ii-a) stage-9 census on h0 = 0 mod 101 complete (100 points, 21.8 s per point): exactly 4 hits,
  g0 = 25, 30, 71, 76 (= +-25, +-30: the line h0 = 0 is symmetric under g0 -> -g0), one non-symmetric jet each.
  The line eliminant at stage 9 on h0 = 0 by msolve -e: SIGSEGV at 2.8 GB after 434 s (local limit). Running: the
  same by `--rur 1` (msolve -P 1).
- p = 41 is a bad prime for the stage-9 cover: deg9 337 or lower at all 51 sampled points (no 338).
- Lesson (tooling): `pgrep -f PATTERN` in a waiting loop matches the waiting shell's own command line: wait on PIDs.
- 23:00 the stage-9 eliminant on h0 = 0 by `--rur 1` (msolve -P 1) also SIGSEGV at 2.8 GB (458 s): both forms exceed
  3 GB locally. Requested on the cluster: CEN3 (README; 65521 and 32003, targets nr2 and ni2: stage-9 RUR eliminant,
  then stage 10 with it appended, plus the second engine `axis_line_test.py`). CEN4: stage-9 census of h0 = 0 at the
  16 CEN2 primes 211-283 (in-system positive control; `CEN_L=9` in census_job.sh).
- 23:02 M40's (R)-failure point (h,g,s) = (1,3,39) mod 53 for (i): my census says unit at stage 10 (deg9 536), as M40's
  own stage-10 test.
- 23:05 (ii-a) F_41^2 complete: 1640 points, no hit. Running locally: (ii-a) 43, 47, 53, 59, 61 in turn
  (`local_seq.py`, 2 slabs); (i) over F_31^3 (27900 points, 1 core); probe: (i) stage 9 on h0 = 0 along the s-line
  g0 = 5 by RUR (is E_9(i) on h0 = 0 a curve?).
- 23:20 (i) stage 9 on h0 = 0 along the s-line g0 = 5 (RUR, p = 101): no answer in 800 s, 2.2 GB. Line computations
  in M31 variables do not fit locally (s-line of (i), h0 = 0 line of (ii-a), both forms). DEAD locally; CEN3 on the
  cluster.
- 23:35 the in-system stage-9 hit (0, 25) mod 101 of (ii-a): legs A (census raw route: NOT, vdim 1) and C (Singular
  std: NOT, basis of 14 elements as msolve's 14 leading monomials) agree. Leg B (qslib.engines.axis) at h0 = 0 is heavy
  in its variables: msolve > 12 min, 1.7 GB for nr2 (stopped).
- X37 (23:15-23:18): (ii-a) at stage 10, nr2 = 0 implies ni2 = 0 for all (h0, g0), two primes (h = 0 exact over Q):
  only the target nr2 matters for E_10(ii-a).
- (ii-a) F_43^2 nearly complete (no hit); local queue: 47, 53, 59, 61; (i) F_31^3 running (h0 = 0 plane slow, ~4 s/pt).
- 00:20 (ii-a) stage 10, complete censuses without hit: F_37^2, F_41^2, F_43^2 (1806 points), F_47^2 (2162). deg9
  generic (338) share: 37: 32/52, 41: 0/64 (bad prime), 43: ~2/3, 47: 61/86. (i) F_31^3: h0 = 0 plane (900 points)
  done without hit at stage 10; rest running (deg9 536 at 5/13 sampled points: p = 31 is a weak prime for (i)).
  Stage-9 census of (i) on h0 = 0 at 31 stopped (25 s per point locally; not needed).
- 00:44 CEN1 OUT (ORCH; summary `rounds/R8/cluster_out/M41_CEN1_summary.txt`): all 195 tasks complete, full coverage.
  (ii-a) stage 10 over F_P^2 at the 19 primes 67-157: HITS 0, NOANS 0, errors 0 (1.3 s per point). (i) stage 10 over
  F_P^3 at the 7 primes 37-61 (850244 points): HITS 0, NOANS 0, errors 0 (0.24 s per point). deg9: (ii-a) 338 at
  ~80 % of sampled points at P >= 67; (i) 536 at 60-75 % (P = 41: never 536, a bad prime for (i) too); a few
  sampled points with stage-9 degree 1 ((ii-a) 79; (i) 53, 59, 61).
- 01:20 tried to read the stage-9 hits on h0 = 0 mod 101 as rational / Gaussian values (25 = -1/4, 30 = 3 sqrt(-1)
  mod 101): wrong. g0 = +-1/4 is unit at stage 9 mod 103 and 107, g0 = +-3 sqrt(-1) unit mod 109
  (`runs/iia/h0_special_p*_L*.txt`). The hits are F_101-points of larger Galois orbits. (Lesson: small rational
  reconstructions mod 101 are cheap coincidences.)
- CEN5 submitted (29613846-48, sentinel 29613849). Waiting for CEN2-5.
- 01:50 SIGN SYMMETRY (exact, monomial supports of M31's exports over Q; `sign_symmetry.py`): for (ii-a), (i) and
  (ii-b) the substitution (h0, g0, s0) -> -(h0, g0, s0), a_n -> -a_n, s_j -> -s_j, ni_n -> -ni_n, nr_n -> nr_n maps
  every condition to +-itself (unique sign pattern). Hence every exceptional set E_L of these parts is invariant under
  parameters -> -parameters: hits come in +- pairs (control lines; h0 = 0: +-25, +-30 mod 101), censuses could visit
  half the points, and on h0 = 0 the eliminant in g0 is even (a u = g0^2 chart could halve CEN3; not tried).
- 01:40 CEN3peek (ORCH): all four CEN3 jobs still in step 1 (stage-9 RUR on h0 = 0) after ~2 h, 8 cores, 64G.
- 02:00 `even_line.py`: the (ii-a) line h0 = 0 in the chart of the sign symmetry (t = g0, odd unknowns = t*y, u = t^2,
  pivots in u as guards): stage 9 becomes 27 conditions in 13 unknowns + u (as the sub-core, but the eliminant in u
  has half the degree). Running locally at p = 101 (msolve -P 1).
- (ii-a) F_53^2 complete (2756 points): no hit. 59 running; (i) F_31^3 at ~2/3.
- 02:35 even chart, stage 9, h0 = 0, p = 101, target nr2, msolve -P 1: NO ANSWER in 1500 s, but memory flat at
  1.25-1.28 GB from minute 17 on (the t-chart died at 2.8 GB after 7.6 min): rerun with an 11000 s timeout (running,
  `runs/iia/even_h0.json` gets the record).
- 03:05 CEN5 OUT: (i) stage 10 over all of F_P^3 at 67, 71, 73 (1 018 184 points): no hit, no NOANS. Local (i) F_31^3
  (27900 points): no hit (file gzipped). (i) now clean at 11 primes, (ii-a) at 24 (with 53).
- 03:07 CEN2 OUT: (ii-a) stage 10 on h0 = 0, 16h0+g0 = 0, g0 = h0, g0 = 3h0 at all 32 primes 211-397, every point:
  no hit, no NOANS (summary rounds/R8/cluster_out/M41_CEN2_summary.txt).
- 03:40 even chart at p = 101 (11000 s timeout): SIGSEGV at 2.7 GB after 71 min (memory flat at 2.4 GB from minute
  46): locally not feasible either. (ii-a) F_59^2 complete (3422 points): no hit. The F_61^2 run was stopped at its
  start (files removed). result.md written; lane stops. Pending: CEN3, CEN4 (reading in result.md Sec. 6).
