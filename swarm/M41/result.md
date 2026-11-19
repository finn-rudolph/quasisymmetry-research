Last updated 2026-11-19 03:15 by M41 (Claude Opus 5.5)

# M41 result: where can (AX)(i) and (ii-a) fail at stage 10? A census over F_p with positive controls

Brief: `MISSION.md`. Log: `NOTES.md`. Cluster requests and commands: `cluster/README.md`. Evidence words as in
`rules/COMMON.md`. Everything below holds modulo the primes named, at the points named. A census without hit is a CLAIM,
never a proof: it sees only F_p-rational parameter points.

## 1. Summary

- E_10 (parameters off g0 = 0, and s0 = 0 for (i), over which a stage-10 jet with nr2 or ni2 not in the radical
  ((ii-a)), resp. any stage-10 jet ((i)), exists) has NO F_p-rational point at any prime tested:
  (ii-a) over all of F_p^2 at the 24 primes 37, 41, 43, 47, 53, 67-157 (250 872 points; 59, 61 running locally);
  (i) over all of F_p^3 at the 11 primes 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73 (1 896 328 points). CLAIM.
- The census finds finite exceptional sets of the K7 kind where they have F_p-points: on the (ii-b) control it hit
  exactly the F_p-roots of the known degree-248 eliminant, at 39 % of 143 primes (mean 0.98 hits per prime: one
  Galois orbit); over all of F_113^2 it hit exactly the two points of that set and nothing else.
- Inside (ii-a) itself, on the guard line h0 = 0, stage 9 has a finite exceptional set (mod 101: g0 = +-25, +-30, one
  jet each, confirmed by Singular), and all four points are unit at stage 10: the K7 pattern, seen by the census.
- Reading: E_10 has no component of positive dimension (a curve of E_10(ii-a) or a surface / curve of E_10(i) would
  give about p (p^2) hits per prime), and no finite part with a "typical" Galois action: a single orbit that behaves
  like the control is missed at all 24 primes of (ii-a) with probability about 0.6^24 = 5e-6, at the 11 primes of
  (i) with about 0.6^11 = 0.4 %. Not excluded: orbits whose Galois group has few elements with a fixed point (e.g. a
  regular action on n points: detection 1/n per prime), and points defined only over extensions at all tested primes.
  On the four special lines of (ii-a) (h0 = 0, 16 h0 + g0 = 0, g0 = h0, g0 = 3 h0) no F_p-point at 32 further
  primes 211-397. The guard line h0 = 0 of (ii-a) is being decided over F_p-bar (CEN3, pending).

## 2. Tool (`census.py`; `summarize.py`, `table.py`)

For each prime: M31's export of the raw conditions over Q (`mkexport.py` regenerates `swarm/M31/runs/{iia_L10,
i3_L10,iib_L9}.json` byte-identically, sha256 in `NOTES.md`), reduced mod p; a symbolic pre-elimination mod p with
parameter pivots (`qslib.engines.axis.lin_elim`; 2 s for (ii-a), 11-20 s for (i); guards (ii-a): h0, g0, 16 h0 + g0
and prime-dependent lines; (i): s0, h0, g0 only) and a sub-core on h0 = 0. Per point: substitute, numeric-pivot
elimination, msolve `-g 1` through `qslib.msolve` with Rabinowitsch targets nr2, ni2 ((ii-a)), s1 ((ii-b)) or the
unit test ((i)). Points on a guard locus use the raw conditions. Cost per point: (ii-a) 1.3 s, (i) 0.24 s (cluster);
on h0 = 0 5-25 s. A hit is re-run through the raw conditions automatically; `confirm.py` adds qslib.engines.axis (M35's
engine, independent of M31's exporter) and Singular `std` from python-flint's printer (K40). Every 25th-50th point
also gets its stage-9 degree (calibration: 338 for (ii-a), 536 for (i) at generic points).
Checks of the tool: core and raw routes agree on all tested points and at every hit; three legs agree at the control
hit (27, 20) mod 113 (NOT, vdim 1) and its neighbour (unit); M40's (R)-failure point (1, 3, 39) mod 53 of (i) is unit
here as in M40's own stage-10 test.

## 3. Positive controls

| Control | Result | Files |
|---|---|---|
| (ii-b), stage 9, line g0 = -16 h0, all h0 in F_p^*, all 143 primes 101-997 | hits at 56 primes (39 %; 41 % for p = 1 mod 4, 38 % for p = 3 mod 4), mean 0.98 per prime, always +-h0 pairs; at 107 the eliminant (recomputed, `line_elim.py`: degree 248, factors 4, 4, 54, 58, 64, 64) has no root and the census no hit; the checker's 101, 109, 32009, 65521 agree | `runs/ctrl/iib_line_p*.txt`, `ctrl_stats.py`, `runs/ctrl/line_elim.json` |
| (ii-b), stage 9, ALL of F_113^2 (12 656 points) | exactly (27, 20), (86, 93) = the two F_113-points of the finite set on 16 h0 + g0 = 0; nothing else (guard lines, h0 = 0 included) | `runs/ctrl/iib_plane_p113_L9.txt` |
| (ii-a), stage 9, line h0 = 0, all g0 in F_101^* | exactly 4 hits g0 = 25, 30, 71, 76 (+-25, +-30), one jet each; (0, 25) confirmed by Singular (14-element basis, as msolve); all four unit at stage 10 | `runs/iia/iia_h0_p101_L9.txt` |

Calibration (K24): a K7-type finite set shows F_p-points at about 40 % of the primes, so "no hit at k primes" misses
one such orbit with probability about 0.6^k. Small primes are partly degenerate for the stage-9 covers: p = 41 never
gives the generic degree (338 resp. 536) at the sampled points; 37 and 43 at 60-70 %; p >= 67 at about 80 % for (ii-a).

## 4. Results (stage 10)

(ii-a), all of F_p^2 (p (p - 1) points; 0 hits, 0 NOANS, 0 errors at every prime): local 37, 41, 43, 47, 53
(`runs/iia/iia_p*_L10.*.txt`); cluster CEN1 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139,
149, 151, 157 (`rounds/R8/cluster_out/M41_CEN1_summary.txt`). Running locally: 59, 61.
(ii-a) on the special lines h0 = 0 (guard; stage-9 cover empty at generic g0), 16 h0 + g0 = 0 (guard), g0 = h0 and
g0 = 3 h0 (degree drops of the stage-9 cover), all P - 1 points, at each of the 32 primes 211-397 (CEN2,
`rounds/R8/cluster_out/M41_CEN2_summary.txt`): 0 hits, 0 NOANS, 0 errors (128 line-prime pairs).
(i), all of F_p^3 (p (p - 1)^2 points; 0 hits, 0 NOANS, 0 errors): local 31 (`runs/i/i_p31_L10.0-of-1.txt.gz`);
cluster CEN1 37, 41, 43, 47, 53, 59, 61 and CEN5 67, 71, 73 (`rounds/R8/cluster_out/M41_CEN{1,5}_summary.txt`).

## 5. What failed (DEAD, with scope)

- Line eliminants in M31's variables do not fit in 3 GB locally: (ii-a) stage 9 on h0 = 0 with g0 symbolic (msolve
  `-e`: SIGSEGV at 2.8 GB after 434 s; `-P 1`: SIGSEGV at 2.8 GB after 458 s; p = 101); (i) s-line (3, 5, s0) at stage
  10 from the symbolic core (SIGSEGV at 2.85 GB); (i) stage 9 on h0 = 0 along g0 = 5 (no answer in 800 s, 2.2 GB).
  Without the guard t != 0 the control eliminant at 107 also exceeded 2.6 GB (with it: 415 s, 1.4 GB). Scope: local
  3 GB only; the cluster versions are CEN3.
- qslib.engines.axis at h0 = 0 (stage 9, slice (0, 25) mod 101): msolve over 12 min and 1.7 GB per target, where the
  census formulation takes 7 s: a second engine on h0 = 0 is expensive.

## 6. Pending cluster requests (`cluster/README.md`)

- CEN3: (ii-a) on h0 = 0 over F_p-bar at 65521 and 32003: stage-9 eliminant in g0 (msolve -P 1), then stage 10 with it
  appended (unit = E_10 does not meet h0 = 0), second engine `axis_line_test.py`.
- CEN4: (ii-a) stage-9 census on h0 = 0 at the 16 primes 211-283 (in-system control; compare with CEN2).

## 7. Open ends

- A finite E_10 with a Galois action that rarely fixes a point, or defined over extensions at all tested primes, is
  not excluded; lines through suspected points over F_p-bar (CEN3 for h0 = 0) or Opus' approach 4 (norms over the
  stage-9 covers) would be the next step; in M31's variables lines need the cluster.
- The stage-9 exceptional set of (ii-a) on h0 = 0 (degree unknown until CEN3) is a new K7 instance.
