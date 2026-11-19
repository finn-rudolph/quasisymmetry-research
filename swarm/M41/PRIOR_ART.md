Last updated 2026-11-18 21:48 by the prior-art checker of M41 (Claude Opus 5.5)

# M41 prior-art check: the exceptional set of (AX)(i) and (ii-a)

Checks run (cores 16-19 shared with three checkers; scratch scripts, not kept; nothing in the repository but this file):
a census driver of about 60 lines on M31's stored symbolic exports (load `swarm/M31/runs/{iia,i3}_L10.json` once, reduce
mod p, specialise, numeric-pivot elimination with `qslib.engines.axis.lin_elim`, `qslib.msolve` per target); `python -m
qslib.engines.axis` at p = 11, 13; a positive control on the known stage-9 exceptional set of (ii-b) on 16 h0 + g0 = 0.

## Closest earlier attempts

- **The census method itself: M22** (round 5; `swarm/M22/NOTES.md` "Round 5", `result.md` Sec. 2), on B(9), R(9):
  r-lines over the closure for every h in F_p (`scan_wlines.py`), all of F_1009 on two lines (`scan_line.py`, 1.4-2.5
  s/point), a scan of F_101^2 (`scan_wplane.py`) whose two deviations were the complex-only locus 4h^2 + 1 = 0 (h = 5,
  96 mod 101; none at 103, 107), later confirmed by a cluster elimination ((h^2 + 1/4)^2). M26 (S0) (`result.md` Sec.
  2): unguarded (h, r)-eliminations at 17 values of a, finitely many complex-only exceptions.
- **Finite exceptional sets at the first deciding stage (K7)** were all found by ONE-parameter symbolic eliminations,
  none by sampling: (ii-b) on 16 h0 + g0 = 0, stage 9, even eliminant of degree 248 (referee M31; reproduced here: 2.5-6
  min, 0.65 GB at p = 101, 107, 109, 32009, 65521); M34 AX0P2 (h symbolic, stage 9): degree 1554, two roots in F_32003
  (5.5 h, cluster); M35's p0-line: degree 16 = 1 + 1 + 14 mod 65521 (2-121 s, 0.86 GB). Each vanished at stage 10.
- **Symbolic lines of (ii-a) and (i) at stage 10** (the brief's steps 1-3): AXP2b (8 h0 + g0 = 0) `[1]` for nr2, nr3
  after 6-10 h at 172-200 GB per target (`rounds/R1-R7/JOBS.md`, 18 Nov 07:20); AXP2h (h0 = 0): no answer in 7.8 h per
  target, OOM at 64 GB before; M31 H9 (h0 = 0, stage 9): timeout / OOM at 128 GB; locally the (ii-a) line g0 = 6 exceeds
  3.1 GB after 244 s (`swarm/M27/NOTES.md` 14:55). For (i), M25's s-line (3, 5, s) is `[1]` at stage 10 with guards
  s and s + 2h (191 s, 650 MB, 65521 only; `swarm/M25/NOTES.md` 03:50): no component of E_10(i) dominating the
  (h0, g0)-plane meets it. In M27/M31 variables the same line exceeds 2.9-3.1 GB. X37 (this round) benchmarks exactly
  these two lines.
- Slices: 150 (i) and 79 (ii-a) random rationals (M31 `result.md` Sec. 2), all `[1]` / linear ideal at stage 10.

## What is new

An exhaustive census of parameter points of (AX)(i) / (ii-a), and multi-prime hit statistics, were never run; no
elimination to a parameter of (i) / (ii-a) ever returned a non-unit answer. The census is new for (AX) (M22's method);
the line part is not (AXP2b, AXP2h, H9, M25's s-line, X37).

## Measured here

1. **Cost per census point** (stage 10, one core, alone; 1.5-2x more with four checkers on four cores): (ii-a) from
   `iia_L10.json`: 2.0-2.9 s at h0 != 0 (8 unknowns left, msolve 0.4-1.1 s per target); 13-67 s at h0 = 0 (the export's
   numeric pivots vanish there: 15-16 unknowns). (i) from `i3_L10.json`: 4.6-5.6 s (4 s Python elimination, msolve
   0.2 s). `qslib.engines.axis` regenerates per point: 47 s + 1.3-3.1 s per msolve run (p = 13, (3, 5)). On h0 = 0 at
   65521, stage 9: 20 s per point (13 unknowns).
2. **Calibration fails at small p.** Stage-9 degree of the part nr2 != 0 of (ii-a) at five fixed points: p = 13: 335-337
   (4 of 4 below 338); 17: 3/5 below; 19: 5/5; 23: 4/5; 101: 1/5; 1009 and 65521: 0/5. (i) at p = 13: 531-533 (536
   generic); at 101: 535, 536, 536. At p <= 23 most F_p-points lie on the degree-drop locus (or the prime is bad).
3. **F_13^2 census of (ii-a), stage 10: done.** All 156 points with g0 != 0: nr2 and ni2 in the radical everywhere, no
   hit (17 core-minutes; h0 = 0 included). Evidence: CLAIM at one bad-looking prime.
4. **Positive control (K24).** (ii-b), stage 9, line g0 = -16 h0, target s1 (`iib_L9.json`): eliminant of degree 248 at
   every prime where it finished; F_p-roots: none at 101 (factor degrees 2, 16, 45, 45, 140), 107 (4, 4, 54, 58, 64,
   64), 109 (2, 2, 2, 4, 4, 10, 48, 176); one pair +-a at 32009 (1540, 30469) and 65521 (18487, 47034). The census of
   the line (0.07 s/point; at 32009 and 65521 the roots plus 20 random points) hit exactly these points, nothing else.
   At 103 the census hit the pair 20, 83, but the eliminant did not finish in 500 s (twice; 160-170 s elsewhere):
   unconfirmed, possibly a bad prime. So the driver finds a K7-type set where it has F_p-points, at about half of the
   primes.

## Expected failure mode

The K7 case itself: E_10 finite, with eliminants of degree 10^2-10^3. A finite E has about one F_p-point per Galois
orbit and often none (control: points at 2 of 5 primes, plus 103 unconfirmed), a general line misses a finite E of
(ii-a) entirely, and the symbolic line through a hit costs 6-10 h and 200 GB per target (AXP2b) or does not finish
(AXP2h, H9). So the likely end is "no hit at k primes" (CLAIM; strong against curve components of E(ii-a) and surface
components of E(i), which give about p resp. p^2 hits per prime; against finite E only as strong as k primes at about
1/2 detection each), or a few hits that cannot be lifted to Q because the line through them is too heavy. Second:
small-prime artefacts (degree drops, bad reduction: a whole plane or curve of hits at one prime only; a curve of genus g
can have no F_p-point when 2g sqrt(p) > p + 1).

## Cheapest decisive first test (about 1 h, local)

(a) Extend the positive control to ten primes in 100-250 (3-6 min eliminant + p x 0.08 s census each): the fraction of
primes with hits fixes how many census primes a "no hit" needs (at 1/2 per prime: seven primes for a 1 % miss per
orbit). (b) The (ii-a) stage-10 census of F_p^2 at two primes near 50-60, one of each class mod 4 (about 2.5 core-h
each, 40 min on cores 4-7), with the stage-9 degree at every point. A hit there (or a line of hits) puts the lane on its
main track at once; no hit sends the census to the cluster at six to eight primes near 100-250 (about 8-30 core-h each).

## Recommendation

Launch with the changes listed below. The census is cheap (10^1-10^3 core-hours in all, not 10^3-10^4), new for (AX),
and validated here on a known finite exceptional set; its weakness is the K7 scenario the brief expects (about one
F_p-point per orbit, at about half of the primes), so it needs the control and many primes, and the line part should
move to the formulations X37 finds or to Opus approach 4.

## Corrections to the brief

1. Tool: the census reads M31's stored exports (above), 2-5 s per point; not `slices.py` (regenerates over Q per point
   and writes into `swarm/M31/runs`) nor `qslib.engines.axis` (47 s per point). Every hit is re-run with
   `qslib.engines.axis` at the same point (independent of `qexp.py`) and once off `qslib` (Singular; K40).
2. Primes: 13 and 17 are no calibration primes (stage-9 degree below 338 at most points for p <= 23); F_13^2 is done.
   Use several primes in 50-250 of both classes mod 4 (complex-only loci appear at p = 1 mod 4 only, M22).
3. Add the positive control (degree-248 set of (ii-b), stage 9, `swarm/M31/runs/iib_L9.json`, g0 = -16 h0) before
   reading any "no hit".
4. Step 1's local (ii-a) line and step 3's (ii-a) lines: their cost is known (> 3 GB in 4 min locally; 6-10 h and 200 GB
   per target or no answer on the cluster) and X37 benchmarks them; for (ii-a) a census at one prime dominates lines (a
   curve of E has about p points in F_p^2). For (i) use M25's s-line formulation (`swarm/M25/par_pt.py --a0 0`, 191 s
   per line), one s-line per (h0, g0) in F_p^2 for p near 31-53 (50-150 core-h); it sees s0 over the closure.
5. Step 2: on h0 = 0 a point costs 20 s (stage 9) to 40 s (stage 10), so all of F_65521 is 360-730 core-h, not about 20,
   and it finds only F_p-rational exceptional g0. Prefer several primes near 1000 (about 6 core-h each at stage 9).
6. Step 4: a point of a finite E is algebraic of degree D; its reductions at two primes are unrelated points, so a hit
   cannot be "confirmed at a second prime", lifted by CRT, or tested on a slice over Q (unless D = 1). CRT applies to
   eliminant coefficients (line through the hit, or approach 4) or to the equation of a curve fitted to its hits. msolve
   works over prime fields only: F_{p^2} means an extra variable w with w^2 = a non-residue (or Singular GF(p^2)).
7. Small-prime hygiene: `qslib.engines.axis` cannot run at p <= 11 at stage 10 (integer inverses; at 11 it stops with
   ValueError); M31's exports are integral and primitive, and the c-jet pivots of `qexp.py` involve only the primes 2,
   3, 5, 7 (checked), so the exports are usable from p = 11; a once-for-all elimination over Q (to save the 4 s per
   point of (i)) is valid only at primes not dividing its pivots; guard loci (g0 = 0 for the export; h0, 8 h0 + g0, ...
   with `--pelim`) hold about k/p of F_p^2 and must be visited separately; never `-l 42/44` at small p; msolve `-P`
   (needed for approach 4) can fail to find a separating form at small p; M25's engine was run at 32009 and 65521 only.
8. E for (ii-a) is defined by the targets nr2, ni2 (mode `iia`), not by "non-symmetric" (jets with n_2 = 0, s_1 != 0
   belong to (ii-b)). Budget per prime: (ii-a) about 8 core-h at p = 101, 33 at 211, 700 at 1009; (i) 40 at F_31^3, 300
   at F_61^3. Jobs: one slab of points per job (< 1 h), one output line per point, skip done points on restart.
