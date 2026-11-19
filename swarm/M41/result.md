Last updated 2026-11-19 03:50 by M41 (Claude Opus 5.5)

# M41 result: where can (AX)(i) and (ii-a) fail at stage 10? A census over F_p with positive controls

Brief: `MISSION.md`. Log: `NOTES.md`. Cluster requests and commands: `cluster/README.md`. Evidence words as in
`rules/COMMON.md`. Everything below holds modulo the primes named, at the points named. A census without hit is a CLAIM,
never a proof: it sees only F_p-rational parameter points.

## 1. Summary

- E_10 = parameters (g0 != 0, and s0 != 0 for (i)) over which a stage-10 jet exists with nr2 or ni2 not in the radical
  ((ii-a)), resp. any stage-10 jet ((i)). **E_10 has no F_p-rational point at any prime tested** (CLAIM):
  - (ii-a) over ALL of F_p^2 at the 25 primes 37, 41, 43, 47, 53, 59 (local) and 67-157 (19 primes, cluster CEN1):
    254 294 points;
  - (ii-a) on the special lines h0 = 0, 16 h0 + g0 = 0, g0 = h0, g0 = 3 h0, every point, at the 32 primes 211-397
    (CEN2);
  - (i) over ALL of F_p^3 at the 11 primes 31 (local), 37-61 (CEN1), 67, 71, 73 (CEN5): 1 896 328 points.
  No failed run (NOANS 0, errors 0) anywhere.
- **The census finds finite exceptional sets of the K7 kind where they have F_p-points** (positive controls, K24):
  on the (ii-b) line g0 = -16 h0 at stage 9 it hit exactly the F_p-roots of the known degree-248 eliminant, at 39 %
  of all 143 primes 101-997 (mean 0.98 hits per prime: one Galois orbit); over ALL of F_113^2 it hit exactly the two
  points of that set and nothing else.
- **Inside (ii-a)**: on the guard line h0 = 0 stage 9 already has a finite exceptional set (mod 101 exactly g0 = +-25,
  +-30, one jet each; Singular agrees at (0, 25)), and all four points are unit at stage 10: the K7 pattern inside the
  system under test, seen by the census.
- **Sign symmetry** (exact, `sign_symmetry.py`): the conditions of (ii-a), (i), (ii-b) are invariant up to sign under
  (h0, g0, s0) -> -(h0, g0, s0) with a_n, s_j, ni_n -> minus themselves (nr_n fixed). Every exceptional set E_L is
  symmetric under P -> -P (hits come in pairs; a census needs only half the points).
- Reading: E_10 has no component of positive dimension (a curve of E_10(ii-a), a curve or surface of E_10(i) would
  give about p (p^2) F_p-points per prime), and no finite part with a typical Galois action: a single orbit behaving
  like the control (F_p-points at ~40 % of primes) escapes all 25 primes of (ii-a) with probability ~0.6^25 = 3e-6,
  all 11 of (i) with ~0.6^11 = 0.4 %. NOT excluded: orbits whose Galois group rarely fixes a point (e.g. a regular
  action on n points: detection 1/n per prime), and E_10 on the four special lines beyond their F_p-points.
  Over F_p-bar on h0 = 0: CEN3 pending (§6).

## 2. Tool

`census.py`: decides (ii-a) (Rabinowitsch targets nr2, ni2), (i) (unit ideal) and the control (ii-b) (target s1) at
every point of a parameter set over F_p, from M31's exports of the raw conditions over Q (`mkexport.py` regenerates
`swarm/M31/runs/{iia_L10, i3_L10, iib_L9}.json` byte-identically; sha256 in `NOTES.md`). New against the prototype
of the prior-art check: a symbolic pre-elimination MOD p with parameter pivots (`qslib.engines.axis.lin_elim`; 2 s
for (ii-a), 11-20 s for (i); guards: (ii-a) h0, g0, 16 h0 + g0 and prime-dependent lines, (i) s0, h0, g0) plus a
sub-core on h0 = 0; per point: substitute, numeric-pivot elimination, msolve `-g 1` via `qslib.msolve`. Points on a
guard locus use the raw conditions. Cost per point (cluster): (ii-a) 1.3 s, (i) 0.22-0.25 s; h0 = 0: 8-25 s. Hits are
re-run through the raw conditions automatically; `confirm.py` adds qslib.engines.axis (M35's engine) and Singular `std`
from python-flint's printer (K40). Every 25th-50th point also gets its stage-9 degree (338 / 536 generic).
Other scripts: `run_local.py`, `local_seq.py` (local slabs), `cluster/census_job.sh`, `census_batch.sh`,
`submit_census.sh`, `submit_lines.sh` (cluster), `summarize.py`, `table.py` (summaries), `ctrl_lines.py`,
`ctrl_stats.py` (control), `line_elim.py` (line eliminants: msolve -e or -P 1, lower-stage eliminant appended),
`axis_line_test.py` (the same with qslib.engines.axis), `even_line.py` (h0 = 0 in the chart of the sign symmetry),
`sign_symmetry.py`.
Checks: core and raw routes agree at all tested points and at every hit; three legs agree at the control hit
(27, 20) mod 113 (NOT, vdim 1) and its neighbour (unit); M40's (R)-failure point (1, 3, 39) mod 53 of (i) is unit here
as in M40's own stage-10 test.

## 3. Positive controls

| Control | Result | Files |
|---|---|---|
| (ii-b), stage 9, line g0 = -16 h0, all h0 in F_p^*, all 143 primes 101-997 | hits at 56 primes (39 %; 41 % at p = 1 mod 4, 38 % at p = 3 mod 4), mean 0.98 per prime, always +-h0 pairs; eliminant at 107 recomputed (`line_elim.py`, guard t != 0: degree 248, factors 4, 4, 54, 58, 64, 64, no root; 415 s) = no hit; the checker's 101, 109, 32009, 65521 agree | `runs/ctrl/iib_line_p*.txt`, `ctrl_stats.py`, `runs/ctrl/line_elim.json` |
| (ii-b), stage 9, ALL of F_113^2 (12 656 points) | exactly (27, 20), (86, 93): the F_113-points of the finite set on 16 h0 + g0 = 0; no other hit (guard lines, h0 = 0 included) | `runs/ctrl/iib_plane_p113_L9.txt` |
| (ii-a), stage 9, line h0 = 0, all g0 in F_101^* | exactly g0 = 25, 30, 71, 76 (+-25, +-30), one jet each; (0, 25) confirmed by Singular (14-element basis); all four unit at stage 10. Not rational / Gaussian values: g0 = +-1/4 unit at stage 9 mod 103, 107; +-3 sqrt(-1) mod 109 | `runs/iia/iia_h0_p101_L9.txt`, `runs/iia/h0_special_*` |

Calibration: a K7-type finite set shows F_p-points at about 40 % of primes, so "no hit at k primes" misses one such
orbit with probability about 0.6^k. Small primes are partly degenerate for the stage-9 covers: at p = 41 no sampled
point has the generic degree (338 for (ii-a), 536 for (i)); 31, 37, 43 at 40-70 %; at p >= 67 about 80 % ((ii-a))
and 75 % ((i)). A degree drop at a random point hides a fixed algebraic point of E only at finitely many primes.

## 4. Results (stage 10; all 0 hits, 0 NOANS, 0 errors, complete coverage)

| Part, set | Primes | Points | Source |
|---|---|---|---|
| (ii-a), all of F_p^2 | 37, 41, 43, 47, 53, 59 | 13 118 | `runs/iia/iia_p*_L10.*.txt` (local) |
| (ii-a), all of F_p^2 | 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 151, 157 | 241 176 | CEN1, `rounds/R8/cluster_out/M41_CEN1_summary.txt` |
| (ii-a), lines h0 = 0, 16 h0 + g0 = 0, g0 = h0, g0 = 3 h0 (p - 1 points each) | the 32 primes 211-397 | 4 x 9 628 | CEN2, `rounds/R8/cluster_out/M41_CEN2_summary.txt` |
| (i), all of F_p^3 | 31 | 27 900 | `runs/i/i_p31_L10.0-of-1.txt.gz` (local) |
| (i), all of F_p^3 | 37, 41, 43, 47, 53, 59, 61 | 850 244 | CEN1 |
| (i), all of F_p^3 | 67, 71, 73 | 1 018 184 | CEN5, `rounds/R8/cluster_out/M41_CEN5_summary.txt` |

E_11 was not computed (no E_10 point was found to test one stage higher).

## 5. What failed (DEAD, with scope)

- Line eliminants in M31's variables do not fit in 3 GB locally: (ii-a) stage 9 on h0 = 0 with g0 symbolic (msolve
  `-e`: SIGSEGV at 2.8 GB after 434 s; `-P 1`: SIGSEGV at 2.8 GB after 458 s; in the sign-symmetry chart u = g0^2:
  SIGSEGV at 2.7 GB after 71 min; all p = 101); (i) s-line (3, 5, s0) at stage 10 from the symbolic core (SIGSEGV
  at 2.85 GB); (i) stage 9 on h0 = 0 along g0 = 5 (no answer in 800 s, 2.2 GB). Scope: 3 GB local; cluster: CEN3.
- qslib.engines.axis on h0 = 0 (stage 9, (0, 25) mod 101): over 12 min and 1.7 GB per target where the census
  formulation takes 7 s: a second engine on h0 = 0 is expensive in those variables.
- Reading the h0 = 0 hits mod 101 as small rationals (25 = -1/4, 30 = 3 sqrt(-1)): wrong (unit at other primes).

## 6. Pending cluster requests (`cluster/README.md`)

- CEN3 (29605707-10, sentinel 29605711; outputs out/M41/cen3/): (ii-a) on h0 = 0 over F_p-bar at 65521 and 32003,
  targets nr2, ni2: step 1 the stage-9 eliminant in g0 (msolve -P 1), step 2 stage 10 with it appended (`--unit 1`),
  step 3 the same with qslib.engines.axis. At 01:40 all four jobs were still in step 1 (~2 h, 8 cores, 64G).
  Reading: steps 2 and 3 `unit` at both primes = E_10(ii-a) does not meet h0 = 0 over F_p-bar (the line AXP2h left
  open), CLAIM at two primes with two engines. NOT unit: the surviving g0 are a factor of the step-1 eliminant: test
  them at stage 11. If step 1 does not finish in 12 h: rerun it in the chart u = g0^2 (`even_line.py`; README note).
  X37 showed that nr2 = 0 forces ni2 = 0 everywhere, so the nr2 jobs are the ones that matter.
- CEN4 (29605712-15, sentinel 29605716; outputs out/M41/cen4/): stage-9 census of (ii-a) on h0 = 0 at the 16 primes
  211-283. Expected: a few hits (+- pairs, one jet each) at about half of the primes; compare with CEN2, where the same
  line at the same primes has no hit at stage 10. That is the in-system control at 16 more primes.

## 7. Open ends

- A finite E_10 with a Galois action that rarely fixes a point, or with points only over extensions at all tested
  primes, is not excluded. Next steps for that: lines over F_p-bar through suspected loci (CEN3 does h0 = 0), or
  Opus' approach 4 (norms over the stage-9 covers, interpolated along a line); in M31's variables lines need the
  cluster. The sign symmetry halves every census and every eliminant on a symmetric line.
- The stage-9 exceptional set of (ii-a) on h0 = 0 (a new K7 instance) has unknown degree until CEN3 step 1 finishes.
- The census files of CEN1, CEN2, CEN5 stay on the cluster (out/M41/cen1, cen2); only summaries are in the repository.
