Last updated 2026-11-26 16:44 by lane M104 (Claude Opus 5.5)

# M104 notes

**Status (16:44):** deliverables 1-4 done; `result.md` written (K70 rewrite in Sec. 2). Answered: P1, P2, P3 g4
(20x / 15x on (ii-a)'s plane), ETL. Running at hand-back: P3's g8 twin (30625352) and Q2L (30628081, deliverable 5).
If resumed: read their OUT rows (`swarm/sw jobs M104`); g8 only changes K70's scope line and Sec. 1.1; for Q2L see
`result.md` Sec. 1.5 (a closing weighted variant on the generic line -> write a weighted Q2PLANE request at the pick
with `cal104.py --write k,g` on Q2PLANE's input, flags as Q2PLANE's, both primes).

## Done

- Prior-art check (before the lane): `PRIOR_ART.md`, `runs/results104.jsonl`.
- P1 inputs ((i)'s plane h0 = 3, x1 g4, x2, x2 g2, x2 g4, both primes) made with `prof104.py --rekummer` from M88's
  plane inputs, linted (M60's duplicate rows only), hashes in `cluster/p1_gen.sh`; the generator tested end to end at
  65521 (rc 0, all hashes OK; `scratch/p1test/gen.txt`).
- P2 input (Z_0 plane x2 g2, 366b7bb9...) rebuilt by `cluster/p2_gen.sh` from M97's source: rc 0, hashes OK.
- (ii-a) chart AN inputs regenerated with M61's `cluster/gen.sh 65521 scratch/iia a2v=2,a3v=4,nr3=2`: the l1 line at
  x1 = (2,4,1,1,2) is byte-identical to M61's (2f975d23...); plane AN at x1: d2b7b554....

- **(ii-a) chart AN, l1 = (1234 + 567t, 891 + 2345t), 65521, master, 4 threads, -g 1 -l 44 -m 300** (`cal104.py`,
  `scratch/cal/iia_l1/`): lambda* = 2 at x1 = (2,4,1,1,2) (one row, eq. 4; the others 1.25-1.33); the plane AN input
  has the same row profile (lambda* = 2). x1 `[1]` 271 s / 872 CPU s / 5.36 GB (deg 23, 32.9k zero red., the same F4
  as M61's 0.11.0 run); x2 `[1]` 124 s / 390 CPU s / 2.46 GB (deg 31, 18.9k): lambda* predicts x2, 2.2x in CPU and
  memory. CLAIM `[1]` (one prime), costs measured once each.
- Tool `cal104.py` (deliverable 3): lambda*, guard rows, plane -> line restriction, Kummer variants (scale k x guard g),
  two-stage runs (or `--grid`), table, pick, `--write` of the plane, `--noguard` diagnostic (guard rows dropped).
  Checked: its variants of M61's l1 input reproduce M61's x1, x2 inputs byte for byte (2f975d23, da614562).

- (ii-a) chart AN on l2 (the x1 plane input restricted by the tool to (31415 + 9265t, 35897 + 9323t), x2): the same F4
  profiles as l1 (generic lines give identical profiles, M61); g1 393 / g2 544 / g4 304 / **g8 246 CPU s**, memory
  2.46 / 1.46 / 0.86 / **0.42 GB**; guard rows dropped (g = inf): unfinished at 288 s, degree 59, 4.15 GB (the guard is
  needed). `runs/cal_iial2.txt`. So on (ii-a) the best guard weight is >= 8 (twice the median unknown weight), and the
  curve is not convex (g2 worse than g1 and g4).
- Tool tests with the first defaults (guards 1,2,4,M): (i) h0 = 3 line (b46b6227, -m 300): k = 1 and 2 tie at g1 (23
  CPU s); g2 13, **g4 12**; no guard: non-unit in 9 CPU s (`runs/cal_i.txt`). W11ALL's core line (W3, -m 300):
  lambda* = 1, k = 1 10 CPU s against k = 2 19 (W3 kept, as M88 found); g2 7, **g4 5**, g8 8; no guard: non-unit, 15 s
  (`runs/cal_w3.txt`).
- Tool changed (15:3x): guards default 1,2,4,8 and doubled while the heaviest is best (at most 64); the guard stage
  runs at every scale within 15 % of the best scale (ties, as on (i)). 'i' to be rerun with the final version.

- **P1 answered (JOBS OUT 11-26 15:47; profiles `rounds/R11/cluster_out/M104_P1/`)**: (i)'s plane h0 = 3, all five
  `[1]` at both primes, one node per prime, 16 threads, -G g2 -l 44 -m 300. Wall s / CPU s / GB at 65521 (65519):
  x1 242 / 1611 / 4.4 (203 / 1385); x1 g4 136 / 904 / 3.1 (117 / 775); x2 882 / 6464 / 12.9 (729 / 5443); x2 g2 309 /
  2003 / 5.5 (292 / 1906); **x2 g4 144 / 806 / 2.7 (139 / 788)**. Reading: the guard weight carries to the plane
  (x2: 8x CPU, 4.8x memory; x1: 1.8x, 1.4x); at g1 the scale lambda* = 2 is badly wrong on the plane (x2 4x slower
  than x1, 2.9x memory; the line had them tied), at g4 the two scales are close (x2 g4 best by 2-12 % CPU, 13 %
  memory). One reading that fits every system but ET0: what matters is the guard weight relative to the median
  unknown weight, r = g / median(w): r = 0.25 (x2 g1) 6464, r = 0.5 1611 (x1 g1) / 2003 (x2 g2), r = 1 806 (x2 g4),
  r = 2 904 (x1 g4).
- P3 written ((ii-a)'s plane at x2 with zt weight 4 and 8, 65521, against MPLANE's 7 h 22 / 183 GB); generator
  `cluster/p3_gen.sh` tested (`runs/p3_gen_test_65521.txt`).

- **P2 answered (JOBS OUT 11-26 15:58)**: Z_0's plane at 65521, x2 g2 (366b7bb9): `[1]` in 2198 s wall / 35225 CPU s /
  47.0 GiB (node4702, EPYC 9475F, master-znver4, 32 threads, -g 1 -l 44 -m 2000) against Z0W's x2 g1 6932 s / 84253 /
  122.5 GiB (node5900-c1, master-spr): 3.2x wall, 2.4x CPU, 2.6x memory (beyond the 1.6x node spread; other node
  types, so the CPU factor is approximate, the memory factor is not). The line (h = 3) said 2.9x CPU, 2x memory.
  No F4 profile copied (asked on the bulletin).
- P3's inputs OK on the cluster (hashes match); the planes 30625352 (g8), 30625353 (g4) released at 192G.
- ET0 s = 2 with the tool: WL g1 563, x2 g1 505 (tie), WL g2 650, g4 819 (g8, x2's guards, no guard running).

- **ETL answered (JOBS OUT 11-26 16:19; `rounds/R11/cluster_out/M104_ETL/`)**: ET0's generic line, 16 threads, -G g2
  -m 300, CPU s / GB: WP g1 1569 / 3.21 (best), g2 1719, g4 2625 / 4.10; x2 g1 1964, g2 2766, g4 2860 / 2.46, g8 unf.
  The guard weight hurts on ET0 on both lines; lambda* = 2 missed by 1.25x on this line (s = 2: tie).
- ET0 s = 2 (tool, local): WL g8 732; x2 g2 unf. at 504 s, x2 g4 674 / 1.00.
- result.md drafted (Sec. 0-6, K70 rewrite in Sec. 2); P3 pending.

- **P3 g4 answered (JOBS OUT 11-26 16:35)**: (ii-a)'s chart-AN plane at 65521, x2 g4 (795a9829): `[1]` in 1272 s wall /
  8522 CPU s / 11.8 GiB (12.4 GB RSS), the completing segment on node4004 (EPYC 9135, master-znver4; the first segment
  on node5204 was preempted after about 9 min and restarted from scratch), 16 threads, -g 2 -l 44 -m 300; against
  MPLANE x2 g1 7 h 25 (26511 s F4) / 174419 CPU s / 184 GB (node5203): about 20x in time and CPU, 15x in memory.
  Largest matrix 81k x 205k at degree 34 against 542k x 594k at 32 (the g4 profile's totals include the partial first
  segment). The line said 1.3x CPU, 2.9x memory. g8 (30625352) still running.
- Tool tests `ip` ((i)'s plane restricted to two random lines): x1 g1 = x2 g1 (23 CPU s each line), then x2 g8 and
  g16 10 (pick x2 g8, 4.6x), x1 g8 14. `z0p`: as Z_0's generic line (pick x2 g2 = P2's). `i` rerun with the final defaults: pick x2 g8
  (4.2x; `runs/cal_i.txt`; the first-defaults run is superseded).

## Dead ends

- lambda* as a plane scale rule at guard weight 1: x2 g1 4x slower than x1 g1 on (i)'s plane (P1); on ET0's generic
  line lambda* missed by 1.25x. Scope: the scale must be chosen with the guard weight, on lines.
- "Guard weight = median unknown weight": right on Z_0, close on (i)/W3, half the best on (ii-a), wrong on ET0.
- Dropping the guard rows (g = inf): worse than every weighted guard, on every system tried.
- A covering vector for Q2PLANE's input: none in 1..6 (32 of 48 unknowns uncovered at best).

## Next steps

See `result.md` Sec. 6 (P3 g8 and Q2L running; weighted-guard twins of the 'wall' runs proposed).
