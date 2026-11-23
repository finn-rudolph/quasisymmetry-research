Last updated 2026-11-23 09:10 by M76 (Claude Opus 5.5)

# M76 notes

Status (09:07): Part A DONE: all five lines exact relative to qexp's J alone (theorem.md; X41's line reductions
replayed exactly by own code, runs/replay.txt; Singular mod p agrees). Internally checked, not refereed. Now: Part B.

## Route taken (and why)

Brief's option (a) (exact pairwise resultants of bivariate content factors) is avoided. A2 is linearised too: the
Macaulay rows A2^k * row_i (k = 0..K) of N(tau, A2) are vectors over Q[tau] indexed by (A2-power, Y-key). K77's
Lemma then works over Q[tau] (one parameter): a fraction-free elimination over Z[tau] ending in e_(0,u_m) gives
c(tau) e_um in the Q[tau, A2]-row module of N, c = product of univariate content factors. Two irreducible
polynomials over Q with a common root are associates, so the common exceptional tau of several eliminations are the
roots of the factors common to all of them (exact set intersection of FLINT-normalised factors; no resultants).
Several K may be combined (each elimination is a valid certificate).
- `m76lib.py` (loaders: X41's line reduction; qexp's raw J on a line), `mac_test.py` (mod p: smallest K),
  `minors_p.py` (mod p: gcd of maximal minors' dets), `uelim.py` (exact univariate elimination, one target),
  `uelim2.py` (several targets, staged zero normals; for the raw J), `rootcheck.py` (exact: Macaulay membership over
  Q(tau0) via the regular representation of Q[tau]/(f), flint fmpq_mat ranks).

## Done (exact, relative to X41's line reductions `swarm/X41/runs/guard11_<line>.json.gz`)

K needed (mod p, random tau0): 2 on g/h = -16, -8, 2, 8; 1 on h0 = 0. Eliminations: seeds 0-3 (and 101, 102 on
g_m16), each 1-3 s (random-among-all pivots: 30-60 s, more factors). Logs: `scratch/uelim_lines.log` and the
g_m16 run (regenerable; see `runs/` once copied).
| line | K | common factors over all eliminations (all u) | root check (rootcheck.py, exact) |
| g=-16h | 2 | 19 tau^2 + 3 | rank 95 = generic, all e_u in row space |
| g=-8h | 2 | 80 tau^2 - 1, 1408 tau^2 - 1, 11 tau^2 + 3 | all pass (rank 96) |
| g=2h | 2 | 28t^2-1, 2t^2+3, 18t^2+1, t^2+3, 2t^2+1, 10t^2-1 (s2v: five of them) | all pass (rank 108) |
| g=8h | 2 | 928 tau^2 - 1 | pass (rank 95) |
| h=0 | 1, 2 | K=1: one factor of degree 60; K=2: 3t-1, 3t+1, 5t^2-3; none common to both K | K=2 roots pass (rank 91) |
So on each of the five punctured lines, at every tau0 != 0 and every A2, every u_m is in the row space of N:
Prop. 1 (M75) gives no kernel with v_s0 = 0 at any background (on h0 = 0: kernel = span of the tail).
mod p cross-check (internal, different method): g_m16, gcd of three 95x95 minors' dets trivial off tau = 0.

## Part B results so far (09:10)

- M75's two common cylinders, EXACT (relative to qexp's J and X41's chart reduction, ACCEPTED): line r = -4 (z the
  parameter; `m76lib.load_chart_line`) and curve z = 18 r^2 - 30 r + 16 (r the parameter; `load_chart_curve`), each
  with A2-Macaulay K = 2, seeds 0-3 (`runs/uelim_cylinders.txt`). Common non-unit factors: line: z - 424; curve:
  r + 4 (the point (-4, 424) again), 25r - 28, r - 1, r - 4, 5r - 4, 90r^4 - 1691r^3 + 3144r^2 - 1216r - 768. All
  decided by rootcheck.py (`runs/rootcheck_cylinders.txt`): every e_U in the row space (rank 96; 95 at r = 4).
  So at every chart point of the two cylinders and every background: no kernel with v_s0 = 0.

## Footing (done 09:07)

`replay.py`: X41's five line reductions replayed from qexp's raw J with own code (pivot sequence from X41's files):
every pivot a unit c tau^k, every pivot row and the residual row sets equal X41's (`runs/replay.txt`, 2 s/line).
The raw-J K77 runs (`uelim2.py raw:<line>`, `raw_all.sh`) are a third derivation left UNFINISHED: stage 2 clean,
stage 1 keeps a structural degree-130 common factor for some targets (K = 5, 6); not needed after the replay.

## Dead ends

(none)

## Running / partial (2026-11-23 08:59)

- Second engine (Singular, `sing_quot.py`): quotient(Mac_K, gen(target)) mod 65521 and 65519 is a pure power of tau
  on all five lines at K = 2, every target (`runs/sing_quot_modp.txt`, 0.2-0.5 s); h0 = 0 at K = 1: degree 66 with
  non-tau factors (matches the K = 1 degree-60 factor). CLAIM-level. Over Q the same run stopped at 600 s (1 GB):
  unfinished.
- Footing on qexp's raw J (`raw_all.sh`, `uelim2.py`, `combine.py`): stage 1 at the mod-p minimal K (5; 9 on g = 2h;
  4 on h0 = 0) leaves, on g/h = -16 and -8, a few quadratics/quartics and ONE factor of degree 130 common to seeds
  0-3. Singular mod p shows why: at K = 5 the intrinsic quotient generator has degree 138-139 (structural for K = 5),
  at K = 6 it is t^8-t^9. So stage 1 is rerun at K + 1 and combined with K (as on h0 = 0 in the reduced system).
  Stage 2 (6 high normals, K = 1, stage-1 columns deleted): instant, every target e_u, NO common factor on -16, -8.
  Seed 101 (random among all rows) on raw stage 1 stopped by me after 6 CPU-min (too slow; not needed).
- Part B (chart): `chart_elim.py 6 3 0` running (1428 Macaulay rows over Z[r]; > 4 CPU-min in phase 1, 0.6 GB).
  `m76lib.load_chart_line(r0)` + the line tools decide any rational exceptional r0 (K = 2 suffices on r = 3 mod p).

## Next steps

Finish footing (all lines, both stages, root checks of small common factors); Part B: chart_elim.py 6 3 0, then the
exceptional r0 by the line method (z as parameter).
