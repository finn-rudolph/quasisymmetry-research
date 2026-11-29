Last updated 2026-11-28 23:43 by M120's brief writer (Claude Opus 5.5)

# M120: brief writer's notes

**Closest earlier work.**
- M112 (the astra-AX experiment, refereed): the (ii-a) first target at stage 15, exact, on a Zariski-open set of
  (h0, g0) with an implicit exceptional set Z', and at (-1, 2), (1, -2) and the membership list. It is ACCEPTED, but
  relative to one exporter, the experiment's `verify.py`. The experiment's own attempt at h0 = 0 stopped: its
  elimination order has no constant pivots at b = 0 (`~/Code/astra-AX/.pointzero.log`). Files: `swarm/M112/astra/`,
  `swarm/M112/review/`, `swarm/M112/REVIEW.md` (with the addendum).
- M119 (astra-ultra-AX, refereed): the same kind of certificate for (i) at stage 10, with an explicit containing
  hypersurface, and the one-parameter template on h0 = 0 (`ZERO_H_SAMPLE.md`). Nothing on (ii-a).
- Stage 10: M41/M52 censuses and plane runs, mod p only ([f55883cb], [dc3541db]). M57 closed the second target of
  (ii-a) on the whole plane over Q with three explicit denominators ([8906f171], `swarm/M57/theorem.md`).

**What is new.** Nothing in the graph is exact for the first target at h0 = 0, at any stage. No exceptional set of a
(ii-a) first-target certificate has been made explicit, and the stage-15 equations have only one exporter. All three
parts of the problem are open.

**First test** (`swarm/M120/brief/`, about 35 min on cores 0-7; msolve master, mod 65521 and 65519, so CLAIM level).
The question was where M112's 17-polynomial subsystem itself fails, as opposed to where its Macaulay certificate
fails (Z'). Method: parameters as unknowns, guards for the divisions, Rabinowitsch targets r2 and t2,1.
- **Lines gamma = c (rho unknown).** All ten values give `[1]`, both primes, both targets, in 3-5 s and 0.3 GB:
  c = 5/7, 4, 8, -2, -1/2, -3/2, 1, -1, 2, -4. This includes 8h0 + g0 = 0, 16h0 + g0 = 0 and g0 = 4h0, the boundary of
  D_ell,0 (`out_t1_g5o7.txt`, `out_t1_glines.txt`).
- **Line rho = 1 (gamma unknown).** `[1]` in 60 s and 1.9 GB (`out_t1_p1.txt`).
- **h0 = 0.** `[1]` for every g0 != 0, both primes, both targets, in 3-4 s (`out_t1_h0zero_scaled.txt`;
  `t1b_h0zero.py --scaled`).
  - The chart: the odd unknowns are multiplied by g, and sigma = g^2.
  - A greedy linear elimination with pivots in c sigma^k removes i2..i6.
  - At the point g = 1, that is (h0, g0) = (0, 2), unscaled: `[1]` in 0.2 s (`out_t1_h0zero_g1.txt`).
- **Not results.** Each of these was killed by its memory cap:
  - both parameters unknown in the chart (rho, gamma) (`out_t1_A.txt`). It was killed at 23:11 together with the
    strategy agent's run, when swarm.slice reached its 9 GB.
  - both unknown in the chart (sigma, beta = b/g), 3 GB (`out_t1_whole_scaled.txt`);
  - h0 = 0 unscaled with g unknown, 3 GB (`out_t1_B.txt`, `out_t1_h0zero.txt`).
- **Reading.**
  - On every line tried, the subsystem has no exceptional point mod p. Its true failure set is probably empty, and Z'
    is an artifact of M112's multiplier set.
  - h0 = 0 is cheap in the scaled chart. An exact certificate there, the ZERO_H_SAMPLE pattern over Q(sigma), or one
    identity with sigma as an unknown, looks within reach.
  - The two-parameter identity was not priced: it needs more than 3 GB or the cluster.

**Likely failure point.** The exact two-parameter step (b).
- Entries have degree up to 21 in (rho, gamma), so any minor of M112's matrix has degree in the thousands. Z' as a
  determinantal locus is the route X47 and M108 failed on.
- The three cheaper ways have unknown size:
  - the strategy agent's recorded elimination of the full A. Its pivots on A_O have degree <= 34, but on the full A it
    did not fit in 3.5 GB in a dense layout.
  - a certificate over Q(gamma) with rho as an unknown, cheap mod p on lines;
  - one identity with both parameters as unknowns, with no price yet.
- If the recorded factors or the denominators in gamma have degree in the hundreds or more, the lane will need another
  presentation or M57's shape. 10 h probably covers h0 = 0, the curve list, and the first curves, not every leftover
  point.
- Step (a) should succeed.
- Step (c), a direct T/D engine at stage 15, may be slow: chi of degree 15, T and D through degree 11. A weighted
  truncation as in M112 should help.

**Recommendation: launch.** Changes against the problem as given, and why:
1. "Make the exceptional set explicit" now means **the exceptional set of the certificates the lane builds**. That may
   be M112's Z', through a recorded elimination, but never through its minors: they have degree in the thousands (the
   X47/M108 precedent). The first test says the subsystem itself probably has no exceptional set, and one parameter at
   a time is cheap.
2. The scope is all real (h0, g0) with g0 != 0, with Theorem 1's minimum (D_ell,0, which contains all of h0 = 0)
   stated. Real jets suffice.
3. The second exporter is part (c), last, and skipped if the orchestrator gives it to an independent lane.
   - M120 writing it would be independent of the experiment's code. It would still be an internal check of M120's own
     certificates if those rest on the new exporter (`rules/COMMON.md`).
   - The cleaner split: certificates on the experiment's exporter, plus a separately written exporter compared with it
     at the decisive points.
4. The brief fixes no order. By cost, (a) is the cheapest decisive step.

**The strategy agent's `rounds/R13/STRATEGY.md`** (the version headed 29 Nov 00:10, read at 23:40 by this machine's
clock). It recommends the same lane, changed:
- (a) an explicit curve list containing Z', from the pivots and contents of a recorded fraction-free elimination of
  M112's full matrix over Z[rho, gamma]. Its T4 measured pivots of total degree <= 34 on A_O. Its T5 elimination of
  the full A ran out of 3.5 GB: unfinished.
- (b) h0 = 0;
- (c) curves, (d) leftover points;
- never minors;
- the second exporter in an independent lane, X59.

This does not change my recommendation. It adds a good tool, which I put into the brief as known item 5 and into the
angle. The brief gives no fixed order. Two corrections to it:
- Its Sec. 2.1 point 2 says h0 = 0 "needs a better elimination order". That is superseded by my scaled run: `[1]` for
  g0 free in 3-4 s (`out_t1_h0zero_scaled.txt`). The chart is enough; h0 = 0 is the cheapest decisive step.
- Its table omits the gamma-lines -1, 1, 2 (all `[1]`, `out_t1_glines.txt`). Its h0 = 0 point "g0 = 1" is
  g = g0/2 = 1, that is g0 = 2.

I kept (c) in the brief, conditional on `INBOX.md`, because the orchestrator asked for it. If X59 is launched, tell
M120 to skip (c).

**Rules.** swarm.slice has one 9 GB limit for every agent's runs. Two agents' 3 GB runs were killed together at 23:11.
`rules/COMMON.md` says "check `free -g`", but concurrent agents cannot see each other's plans. A per-agent memory
share, written next to the cores in `swarm/.state/<ID>.cores`, would prevent this. The strategy agent reports the same
in its Sec. 4.
